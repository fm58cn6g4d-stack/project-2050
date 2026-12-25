"""PJM's own test of whether it has enough power plants. PJM counts each kind of plant at the share of its size that helps in its riskiest hours (mostly winter storms),
and requires that total to cover its forecast peak times a published factor. Ratings: data/pjm_accreditation.csv (PJM, 2026, by class and delivery year);
requirement: data/pjm_requirement.csv (PJM 2026 ELCC/RRS study, table 5; October 30, 2026). A model year stands for the delivery year that starts in it."""
import functools, numpy as np, pandas as pd
from .base import *
from . import world as w, policy as PO
PJ = np.array(Z.transreg) == 'PJM'; _e = pd.read_csv(DATA+'/pjm_accreditation.csv').set_index('key').drop(columns='pjm_class'); _e.columns = _e.columns.astype(int); _q = pd.read_csv(DATA+'/pjm_requirement.csv').set_index('delivery_year_start')
PEAK29 = 171916.              # PJM's forecast peak for the 2029/30 auction, MW
DR = 8711.                    # demand response in PJM's 2029/30 study, MW before rating
OTHER = 973.6                 # landfill gas, waste and similar, committed in the 2029/30 auction, already rated
WATER = 5943.8/(3900+5100)    # hydro and pumped storage: cleared 5,944 MW rated, against about 9,000 MW in these zones
DUAL = 14205/(14205+11378)    # share of gas turbines that can also burn oil


def rating(y):
    r = _e[min(max(y, 2028), 2042)].to_dict(); r['gasct'] = DUAL*r['gasct2']+(1-DUAL)*r['gasct1']; r['coalccs'] = r['coal']; r['gasccs'] = r['gascc']; r['ldes'] = .90; return r      # 100-hour storage has no PJM class: 90% is an assumption


def factor(y): return float(_q.fpr[min(max(y, 2027), 2036)])


def pjm_peak(y):
    """PJM's own forecast peak, MW: its yearly table to 2036, then a straight line to its 2046 figure."""
    return float(np.interp(y, list(_q.index)+[2046, 2050], list(_q.pjm_forecast_peak_mw)+[253077., 253077*1.018**4]))


@functools.lru_cache(None)
def scale():
    """PJM's borders differ a little from these zones: model peaks are scaled so today's-law 2029 matches PJM's forecast for 2029/30."""
    return PEAK29/w.demand(2029, PO.CURRENT)[0][PJ].sum(0).max()


def storage_room(y):
    """Batteries PJM's ratings already assume, MW: beyond this each extra one helps less, so the model counts it at half."""
    s = np.interp(y, [2028, 2030, 2032, 2034, 2036, 2038, 2040, 2042], [.035, .042, .052, .064, .072, .079, .091, .106]); return max(s*np.interp(y, [2028, 2029, 2032, 2036, 2042], [196871, 203004, 221291, 235823, 257000])-5100, 2000.)


