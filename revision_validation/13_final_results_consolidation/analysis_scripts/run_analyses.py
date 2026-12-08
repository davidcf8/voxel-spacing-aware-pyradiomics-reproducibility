from common import *
import target_spacing,glszm_volume,stratification
log('COMMAND: '+' '.join(sys.argv));d=ingest()
for module in [target_spacing,glszm_volume,stratification]:
 log('Starting '+module.__name__);module.run(d);log('Completed '+module.__name__)
