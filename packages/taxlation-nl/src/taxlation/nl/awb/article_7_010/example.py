# import date module 
from datetime import date, timedelta

# import atw package
from taxlation.nl import awb

awb_art_7_voorbeeld = awb.Artikel7_10(
  lid_1 = (lid_1 := awb.Artikel7_10().Lid1(
    einddatum_indieningstermijn = date(2021,8,13),
    commissie_ingesteld= False)),
  lid_2 = awb.Artikel7_10().Lid2(
    einddatum_indieningstermijn = lid_1.einddatum_indieningstermijn,
    datum_verzoek_verzuim = date(2021,9,1),
    termijn_verzoek_verzuim = timedelta(days=2),
    datum_herstel_verzuim = date(2021,9,2)),
  lid_3 = awb.Artikel7_10().Lid3(
    beslistermijn_verdagen=timedelta(days=2)),
  lid_4 = awb.Artikel7_10().Lid4(
    onderdeel_a = awb.Artikel7_10().Lid4.OnderdeelA(
      instemming_alle_belanghebbenden = False),
    onderdeel_b = awb.Artikel7_10().Lid4.OnderdeelB(
      instemming_indiener= False,
      andere_belanghebbende_niet_geschaad = True),
    onderdeel_c = awb.Artikel7_10().Lid4.OnderdeelC(
      naleving_wettelijke_procedurevoorschriften = False
    ),
    termijn_verder_uitstel = timedelta(days=1),
  )
)

print("Beslistermijn", awb_art_7_voorbeeld.lid_1.beslistermijn)
print("Opschorting beslistermijn", awb_art_7_voorbeeld.lid_2.beslistermijn_opgeschort)
print("Verdaging beslistermijn", awb_art_7_voorbeeld.lid_3.beslistermijn_verdaagd)
print("Verder uitstel beslistermijn", awb_art_7_voorbeeld.lid_4.beslistermijn_verder_uitgesteld)