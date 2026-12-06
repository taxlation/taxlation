#import dataclasses module
from dataclasses import dataclass

#import datetime module
from datetime import date, timedelta

from taxlation.core.outcome import Legislation

@dataclass
class Artikel7_10:
  """
  Dataclass voor artikel 7:10 Awb
  """

  @dataclass
  class Lid1:
    """
    Dataclass voor artikel 7:10 lid 1 Awb
    """
    einddatum_indieningstermijn_bezwaar: date # datum waarop de indieningstermijn van het bezwaar is verstreken 
    commissie_ingesteld: bool # commissie ingesteld als bedoeld in artikel 7:13

    @property
    def beslistermijn(self):
      """
      Bepaalt aan de hand van of een adviescommissie is ingesteld of de beslistermijn van zes werken of twaalf weken van toepassing is.
      
      Geeft terug:
        timedelta: De termijn van een beslissing op een bezwaar.
      """
      if (self.commissie_ingesteld):
        beslistermijn = timedelta(weeks=12)
      else:
        beslistermijn = timedelta(weeks=6)

      return Legislation(
        origin = "Artikel 7:10 lid 1 Awb", 
        result = beslistermijn,
        explanation = "Termijn beslissing op bezwaar",)

    def einddatum_beslistermijn(self):
      """
      Bepaalt de einddatum an de beslistermijn volgens artikel 7:10 lid 1 Awb.

      Geeft terug:
        date: De einddatum van een beslissing op een bezwaar.
      """

      einddatum_beslistermijn = self.einddatum_indieningstermijn_bezwaar + timedelta(days=1) + self.beslistermijn.result

      return Legislation(
        origin = "Artikel 7:10 lid 1 Awb",
        result = einddatum_beslistermijn,
        explanation = "Einddatum beslissing op bezwaar",
        trail = self.beslistermijn,
        )

  @dataclass
  class Lid2:
    """
    Dataclass voor artikel 7:10 lid 2 Awb
    """ 
    einddatum_indieningstermijn: date # datum waarop de bezwaartermijn is verstreken  
    datum_verzoek_verzuim: date = None # de dag waarop de indiener is verzocht een verzuim als bedoeld in artikel 6:6 te herstellen
    termijn_verzoek_verzuim: timedelta = timedelta(days=0) # de voor het herstel van het verzuim gestelde termijn
    datum_herstel_verzuim: date = None # de dag waarop het verzuim is hersteld

    @property
    def beslistermijn_opgeschort(self):
      """
      Schort de beslistermijn op in geval de indiener van het bezwaarschrift wordt verzocht een verzuim als bedoeld in artikel 6:6 te herstellen en hiervoor een termijn wordt meegegeven.

      Opschorting kan niet eerder plaatsvinden dan de einddatum van de bezwaartermijn (ECLI:NL:CRVB:2016:4204). 
      
      De termijn wordt opgeschort tot de eerstvolgende dag waarop het verzuim is hersteld of de daarvoor gestelde termijn ongebruikt is verstreken.

      Geeft terug:
        timedelta: De termijn van het opschorten van de beslistermijn.
      """
      beslistermijn_opgeschort = timedelta(days=0)

      if (self.datum_verzoek_verzuim and self.termijn_verzoek_verzuim > timedelta(days=0)):
        
        einddatum_verzoek_verzuim = self.datum_verzoek_verzuim + self.termijn_verzoek_verzuim
        startdatum_opschorten = max(self.datum_verzoek_verzuim, self.einddatum_indieningstermijn)

        if (self.datum_herstel_verzuim == None):
          beslistermijn_opgeschort = einddatum_verzoek_verzuim - startdatum_opschorten
        else:
          beslistermijn_opgeschort = min(self.datum_herstel_verzuim, einddatum_verzoek_verzuim) - startdatum_opschorten

      return Legislation(
        origin = "Artikel 7:10 lid 2 Awb", 
        result = beslistermijn_opgeschort, 
        explanation = "Termijn opschorting",
        ) 
    
  @dataclass
  class Lid3:
    """
    Dataclass voor artikel 7:10 lid 3 Awb
    """
    beslistermijn_verdagen: timedelta = timedelta(days=0) # de termijn voor het verdagen

    @property
    def beslistermijn_verdaagd(self):
      """
      Verdaagt de beslistermijn met ten hoogste zes weken.
      
      Geeft terug:
        timedelta: De termijn van het verdagen van de beslistermijn.
      """
      beslistermijn_verdaagd = min(self.beslistermijn_verdagen, timedelta(weeks=6))
      return Legislation(
        origin = "Artikel 7:10 lid 3 Awb", 
        result = beslistermijn_verdaagd,
        explanation = "Termijn verdaging",
      )

  @dataclass
  class Lid4:
    """
    Dataclass voor artikel 7:10 lid 4 Awb
    """

    @dataclass
    class OnderdeelA:
      """
      Dataclass voor artikel 7:10 lid 4 onderdeel a Awb
      """
      instemming_alle_belanghebbenden: bool = None # alle belanghebbende stemmen in met verder uitstel

    @dataclass
    class OnderdeelB:
      """
      Dataclass voor artikel 7:10 lid 4 onderdeel b Awb
      """   
      instemming_indiener: bool = None # de indiener van het bezwaarschrift stemt in met verder uitstel
      andere_belanghebbende_niet_geschaad: bool = None # andere belanghebbende worden door verder uitstel niet in hun belangen geschaad

    @dataclass
    class OnderdeelC:  
      """
      Dataclass voor artikel 7:10 lid 4 onderdeel c Awb
      """    
      naleving_wettelijke_procedurevoorschriften: bool = None # verder uitstel is nodig in verband met de nalevign van wettelijke procedurevoorschriften

    onderdeel_a: OnderdeelA
    onderdeel_b: OnderdeelB
    onderdeel_c: OnderdeelC
    termijn_verder_uitstel: timedelta = timedelta(days=0)

    @property
    def beslistermijn_verder_uitgesteld(self):
      """
      Stelt de beslistermijn uit zodra aan de voorwaarden van onderdeel a, b of c wordt voldaan.
      
      Geeft terug:
        timedelta: Het verdere uitstel van de beslistermijn.
      """
      if (self.onderdeel_a.instemming_alle_belanghebbenden or (self.onderdeel_b.instemming_indiener and self.onderdeel_b.andere_belanghebbende_niet_geschaad) or self.onderdeel_c.naleving_wettelijke_procedurevoorschriften):
        beslistermijn_verder_uitgesteld = self.termijn_verder_uitstel
      elif (self.onderdeel_a.instemming_alle_belanghebbenden is False and  (self.onderdeel_b.instemming_indiener and self.onderdeel_b.andere_belanghebbende_niet_geschaad) is False and  self.onderdeel_c.naleving_wettelijke_procedurevoorschriften is False):
        beslistermijn_verder_uitgesteld = timedelta(days=0)
      
      return Legislation(
        origin = "Artikel 7:10 lid 4 Awb",
        result = beslistermijn_verder_uitgesteld, 
        explanation = "Termijn verder uitstel",)

  lid_1: Lid1 = None
  lid_2: Lid2 = None
  lid_3: Lid3 = None
  lid_4: Lid4 = None
