import re
import pandas as pd
def clean_text(s: str) -> str:
    if not isinstance(s, str): return ""
    return re.sub(r"\s+"," ",s).strip()
def emoji_density(s: str) -> float:
    if not isinstance(s, str) or not s: return 0.0
    return sum(s.count(e) for e in ["😀","😄","❤","💀"])/max(1,len(s))
def simple_polarity(s: str) -> float:
    pos=sum(s.count(w) for w in[":)","😀","😄","❤","love","great","good","amazing","wow"])
    neg=sum(s.count(w) for w in[":(","😢","💀","hate","bad","terrible","awful"])
    tot=max(1,pos+neg); return (pos-neg)/tot
def featurize_text(df: pd.DataFrame, text_col: str) -> pd.DataFrame:
    out=df.copy(); out[text_col]=out[text_col].astype(str).map(clean_text)
    out["emoji_density"]=out[text_col].map(emoji_density)
    out["proxy_polarity"]=out[text_col].map(simple_polarity)
    out["text_len"]=out[text_col].str.len()
    return out[[text_col,"emoji_density","proxy_polarity","text_len"]]
