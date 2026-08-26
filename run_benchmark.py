import time, subprocess

jar = r'D:\hadoop\share\hadoop\tools\lib\hadoop-streaming-3.3.6.jar'
datasets = [
    ('A', 1000, 'dataset_A_1000.csv', '/student/output_A'),
    ('B', 10000, 'dataset_B_10000.csv', '/student/output_B'),
    ('C', 100000, 'dataset_C_100000.csv', '/student/output_C'),
    ('D', 1000000, 'dataset_D_1000000.csv', '/student/output_D')
]

print('='*75)
print('RUNNING HADOOP BENCHMARKS ACROSS DATASETS A, B, C, D')
print('='*75)

results = []
for ds, rec, fn, out in datasets:
    print(f'\n--> Processing Dataset {ds} ({rec:,} records)...')
    subprocess.run(f'hdfs dfs -rm -r -f {out}', shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    t0 = time.time()
    cmd = f'hadoop jar "{jar}" -files "mapper_subject.py,reducer_subject.py" -input /student/input/{fn} -output {out} -mapper "python mapper_subject.py" -reducer "python reducer_subject.py"'
    proc = subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    duration = round(time.time() - t0, 2)
    
    out_raw = subprocess.check_output(f'hdfs dfs -cat {out}/part-00000', shell=True).decode('utf-8', errors='ignore').strip()
    out_summary = out_raw.replace('\r', '').replace('\n', ', ').replace('\t', ': ')
    
    print(f'Done in {duration} s')
    print(f'Output preview: {out_summary}')
    results.append((ds, rec, f'{duration} s', out_summary))

print('\n' + '='*75)
print('| Dataset | # Records | Execution Time | Output |')
print('| :--- | :--- | :--- | :--- |')
for r in results:
    print(f'| **{r[0]}** | {r[1]:,} | {r[2]} | {r[3]} |')
print('='*75)