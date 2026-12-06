#import datackasses module
from dataclasses import dataclass
from taxlation.core.outcome import Legislation

#import datetime module
from datetime import timedelta

@dataclass
class Artikel6_7:  
  """
  Dataclass voor Art. 6:7 Algemene wet bestuursrecht
  """

  @property
  def indieningstermijn_bezwaar_beroep(self):
    return Legislation(
      origin = "Artikel 6:7 Awb",
      result = timedelta(weeks=6), 
      explanation = "Indieningstermijn bezwaar of beroep"
      )