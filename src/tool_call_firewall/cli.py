import argparse,json
from pathlib import Path
from .core import evaluate

def main():
 p=argparse.ArgumentParser(); p.add_argument('call',type=Path); p.add_argument('policy',type=Path); a=p.parse_args()
 load=lambda x: json.loads(x.read_text(encoding='utf-8'))
 print(json.dumps(evaluate(load(a.call),load(a.policy)),indent=2))
if __name__=='__main__': main()
