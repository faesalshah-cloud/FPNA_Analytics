from pathlib import Path
import importlib
import pandas as pd
ROOT=Path(__file__).resolve().parent
def run():
    results={}
    for path in sorted((ROOT/'data').glob('*.csv')):
        module=importlib.import_module('projects.'+path.stem)
        result=module.analyse(pd.read_csv(path))
        results[path.stem]=result
        out=ROOT/'outputs'
        out.mkdir(exist_ok=True)
        result.to_csv(out/path.name,index=False)
    return results
if __name__=='__main__':
    run()
