import re

def extract_features(url):
    return {
        'URLLength': len(url),
        'IsDomainIP': 1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,
        'IsHTTPS': 1 if url.startswith("https") else 0,
        'HasHyphen': url.count('-'),
        'HasAt': url.count('@'),
        'HasDot': url.count('.'),
        'HasSlash': url.count('/'),
        'Bank': 1 if 'bank' in url.lower() else 0,
        'Pay': 1 if 'pay' in url.lower() else 0,
        'Crypto': 1 if 'crypto' in url.lower() else 0,
    }
