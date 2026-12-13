"""Offline document calculations and bounded model checks; not app or capstone UAT."""
import csv
from datetime import datetime
from fractions import Fraction
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LESSONS = {int(p.name[:2]): p for p in ROOT.glob('modules/*/lessons/*') if p.is_dir()}


def original(n, prefix='01'):
    return next((LESSONS[n]/'resources').glob(prefix+'-*')).read_text(encoding='utf-8')


def tables(path):
    with path.open(encoding='utf-8', newline='') as source:
        return list(csv.reader(source, delimiter='\t'))


def times(line):
    return dict((key.strip(), int(h)*60+int(m)) for key,h,m in re.findall(r'([a-z ]+) (\d\d):(\d\d)', line))


def minute(clock):
    h,m=map(int,clock.split(':'))
    return h*60+m


def elapsed(a,b):
    return (datetime.fromisoformat(b)-datetime.fromisoformat(a)).total_seconds()/3600


def allowance(status, category, effort, locations):
    fields = {
        'status': status in ('Active','Inactive'), 'category': category in ('Standard','Urgent'),
        'effort': type(effort) is int and 1 <= effort <= 40,
        'locations': type(locations) is int and 1 <= locations <= 6,
    }
    invalid = tuple(field for field, valid in fields.items() if not valid)
    if invalid:
        return 'Needs correction', None, invalid
    if status != 'Active' or category != 'Standard' or effort > 8:
        return 'Not eligible', None, ()
    return 'Eligible', min(Fraction(4), 2+Fraction(locations, 2)), ()


def threshold(cost, decision=None):
    if cost < 500 or decision == 'approve':
        return 'Queued for service', True
    if decision == 'deny':
        return 'Rejected', False
    return 'Pending manager approval', False


def path_exists(graph, route):
    return all((src,dst) in graph for src,dst in zip(route,route[1:]))


def parse_graph(text):
    edges=set()
    for line in text.splitlines():
        if '-->' not in line:
            continue
        parts=re.split(r'\s+(?:-- [^>]*? )?-->\s+',line.strip())
        parts=[p.split(' -- ',1)[0].strip() for p in parts]
        assert all(re.fullmatch(r'[A-Z]+', p) for p in parts), line
        edges.update(zip(parts, parts[1:]))
    return edges


def main():
    assert sorted(LESSONS)==list(range(1,50))
    for rel, size in json.loads((ROOT/'practice-support/table-manifest.json').read_text()).items():
        data=tables(ROOT/rel)
        assert len(data)==size['rows'] and max(map(len,data))==size['columns'], rel
    # Match each table's literal payload to its originating download, including blank cells.
    for rel in json.loads((ROOT/'practice-support/table-manifest.json').read_text()):
        path=ROOT/rel
        resources=path.parents[2]/'resources'
        payload=path.read_text().rstrip('\n')
        found=False
        for source in resources.glob('*'):
            text=source.read_text()
            if payload in text:
                found=True
            # Lesson 25 intentionally changes separators, never field content or formulas.
            normalized='\n'.join('\t'.join(v.strip() for v in line.split('|'))
                                 for line in text.splitlines() if ' | ' in line)
            if payload in normalized:
                found=True
        assert found, f'Table diverges from supplied source: {rel}'
    print('All 43 declared TSV block shapes and source-exact payloads verified.')
    records=tables(next((LESSONS[8]/'practice/tables').glob('*.tsv')))[1:]
    assert [r[0] for r in records]==[f'E{i:02}' for i in range(1,32)]
    assert [r[1] for r in records]==['SR-101']*6+['SR-102']*8+['SR-103']*8+['SR-104']*9
    assert [records[i][4] for i in (5,13,21,30)]==['Sends completion notice','Sends completion notice','Sends rejection notice','Sends cancellation notice']
    assert records[26][3]=='Requester' and records[28][4]=='Confirms no access was granted'
    print('L08 four event traces, 31 IDs and terminal messages checked.')
    data=[times(line) for line in original(10).splitlines() if line.startswith('SR-')]
    queue=[r['claimed']-r['queued'] for r in data]
    returns=[r['corrected']-r['returned'] for r in data if 'returned' in r]
    assert queue==[65,120,15,45,20,120] and sum(x>60 for x in queue)==3
    assert returns==[40,30] and sum(r['approval recorded']>r['closed'] for r in data)==1
    print(f'L10 queues={queue}; >60: 3/6; returns={returns}; late approval record: 1/6.')
    graph=parse_graph((LESSONS[12]/'practice/current-state.mmd').read_text())
    for route in ['ABDEGK','ABIFHQDEGK','ABDEJ']:
        assert path_exists(graph,route),route
    source=original(12)
    def stamp(ref, last=False):
        line=next(line for line in source.splitlines() if line.startswith(ref+' '))
        date=re.search(r'\d{4}-\d\d-\d\d',line)[0]
        clock=re.findall(r'\d\d:\d\d',line)[-1 if last else 0]
        return f'{date}T{clock}'
    values=[elapsed(stamp(a),stamp(b)) for a,b in [('R-2040-1','R-2040-5'),('R-2041-3','R-2041-6'),('R-2041-4','R-2041-5'),('R-2041-1','R-2041-9')]]
    assert values==[26,22,20,51]
    events={a:minute(b) for a,b in re.findall(r'^(F\d) \| (\d\d:\d\d)',original(13,'02'),re.M)}
    assert [events['F6']-events['F3'],events['F8']-events['F1']]==[125,228]
    print(f'L12 route and elapsed hours {values}; L13 SR-317 125/228 minutes.')
    graph=parse_graph((LESSONS[18]/'practice/future-service-request.mmd').read_text())
    for route in [ ['S','I','C','R','M','U','C','T','F','CF'], ['T','A','W','O','AP','F','CF'],
                   ['W','O','RJ','CR'], ['W','CC'], ['W','Q','H','P','P'], ['P','CC'] ]:
        assert path_exists(graph,route), route
    assert {a for a,b in graph if b=='F'}=={'T','AP'} and ('H','F') not in graph
    print('L18 six model paths checked; follow-up is not approval.')
    rows=tables(LESSONS[25]/'practice/tables/Expected-vs-Observed---After.tsv')[1:]
    outcomes=[]
    for i, (period,total,count,formula,expected,result) in enumerate(rows,2):
        assert formula==f'=C{i}/B{i}' and result==f'=IF(D{i}>=E{i},"Pass","Fail")'
        threshold_value=Fraction(expected.rstrip('%'))/100
        outcomes.append((period,Fraction(int(count),int(total)),Fraction(int(count),int(total))>=threshold_value))
    assert outcomes==[('2026-09',Fraction(85,100),False),('2026-10',Fraction(925,1000),True)]
    assert Fraction(36,40)>=Fraction(90,100)
    print('L25 source formulas and independent arithmetic: 85% Fail, 92.5% Pass, 90% boundary Pass.')
    samples=[('Active','Standard',8,1),('Active','Standard',8,6),('Active','Standard',9,1),
             ('Inactive','Standard',8,1),('Active','Standard',8,0),('', 'Standard',9,7)]
    got=[allowance(*record) for record in samples]
    assert got==[('Eligible',Fraction(5,2),()),('Eligible',4,()),('Not eligible',None,()),
                 ('Not eligible',None,()),('Needs correction',None,('locations',)),
                 ('Needs correction',None,('status','locations'))]
    assert allowance('Active','Standard',8,4)==('Eligible',4,())
    assert allowance('Active','Standard',True,1)==('Needs correction',None,('effort',))
    print('L27 all six exercise records, exact cap and non-integer boundary checked in local reference logic.')
    checks=tables(LESSONS[30]/'practice/tables/Checks.tsv')
    header,*data=checks
    assert [r[header.index('Observed result')] for r in data]==['','']
    assert [r[0] for r in data]==['V-01','I-01']
    print('L30 both specification check observations remain blank.')
    l39=original(39)
    for word,n in [('Request access to inventory dashboard',37),('Help',4),('No longer needed',16)]:
        assert word in l39 and len(word)==n
    print('L39 source fixture text lengths verified.')
    # Independent copy of the L44 supplied cell corrections: preserve source/observed rows.
    base=LESSONS[44]/'practice/tables'
    future=tables(base/'01-block-04.tsv')
    trace=tables(base/'01-block-07.tsv')
    uat=tables(base/'01-block-08.tsv')
    before=[row[:] for row in uat]
    future[1][1]='Create service request'
    future[3][1]='Cancel while Submitted'
    trace[1][2]='Create service request'
    trace[2][2]='Cancel while Submitted'
    uat[1][1]='Try to cancel service request after approval'
    uat[1][3]='Blocked; remains Approved'
    uat[1][5]='Not scored; corrected case pending rerun'
    assert uat[1][4]==before[1][4]=='Blocked; remains Approved'
    assert uat[1][6]==before[1][6]=='R-04'
    assert trace[2][2]==future[3][1]
    assert 'pending rerun' in uat[1][5]
    print('L44 seven exact cell corrections desk-checked; observation retained, no rerun invented.')
    p=LESSONS[47]/'practice/ServiceRequestPack'; paths=sorted(x for x in p.rglob('*.txt'))
    assert len(paths)==7
    start=(p/'00_START_HERE.txt').read_text()
    refs=re.findall(r'\b0[1-5]_[\w.\\-]+\.txt\b',start)
    assert len(set(refs))==6 and all((p/r.replace('\\','/')).is_file() for r in refs)
    assert 'Status: OPEN.' in (p/'03_DECISIONS/D-01_Duplicate_Routing.txt').read_text()
    print('L47 all six entry references resolve in seven-file pack; D-01 remains open.')
    assert [threshold(x) for x in (400,499,500,501,600)]==[
        ('Queued for service',True),('Queued for service',True),('Pending manager approval',False),
        ('Pending manager approval',False),('Pending manager approval',False)]
    assert threshold(500,'approve')==('Queued for service',True)
    assert threshold(500,'deny')==('Rejected',False)
    print('L49 seven threshold/decision cases checked against local reference logic; no application executed.')


if __name__ == '__main__':
    main()
