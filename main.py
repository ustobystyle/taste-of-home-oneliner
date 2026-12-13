"""Entry for make.fun bounty: Taste of Home: One Line, One Trick."""
import os
LINE = "Mom's tomato egg: scramble the eggs first, take them out, then let the tomatoes collapse into their own juice before reuniting them — patience is the seasoning."
def main():
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(LINE+"\n")
    print(LINE)
if __name__=="__main__": main()
