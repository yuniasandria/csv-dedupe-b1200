import os

ENTRY = r"""import {readFileSync,writeFileSync} from 'node:fs';
const input=process.argv[2];
const output=process.argv[3]||input.replace(/\.in$/,'.out');
const text=readFileSync(input,'utf8');
const rows=text.split('\n');
if(rows.at(-1)==='')rows.pop();
const seen=new Set(),kept=[];
rows.forEach((raw,index)=>{
 const row=raw.endsWith('\r')?raw.slice(0,-1):raw;
 if(index===0){kept.push(row);return;}
 const before=seen.size;
 seen.add(row);
 if(seen.size>before)kept.push(row);
});
writeFileSync(output,kept.length?kept.join('\n')+'\n':'');
"""


def main():
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
