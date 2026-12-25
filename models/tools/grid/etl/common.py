"""Shared paths and helpers for the grid simulator's data pipeline.
Raw downloads live outside the repository (GRID_RAW); only small processed files are committed (data/)."""
import os, csv
RAW = os.environ.get('GRID_RAW', '/tmp/claude-0/s/134521674073/scratchpad/raw')
REEDS = os.environ.get('GRID_REEDS', '/home/user/reeds-model/reeds/inputs')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, 'data')
EIA = os.path.join(RAW, 'eia')

# CO2 per MMBtu of fuel, metric tons (EIA, Carbon Dioxide Emissions Coefficients; electric power).
CO2 = dict(BIT=.09317, SUB=.09713, LIG=.09772, RC=.09317, WC=.10351, SGC=.09317, NG=.05291, DFO=.07414, RFO=.07509,
           JF=.07223, KER=.07319, PC=.10212, PG=.06288, OG=.05900, WO=.09525, SGP=.05891, BFG=.27432, TDF=.08597,
           MSN=.09070)
STATES48 = ('AL AZ AR CA CO CT DE DC FL GA ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK '
            'OR PA RI SC SD TN TX UT VT VA WA WV WI WY').split()


def zones_table():
    with open(os.path.join(DATA, 'zones.csv'), newline='') as f:
        return list(csv.DictReader(f))
