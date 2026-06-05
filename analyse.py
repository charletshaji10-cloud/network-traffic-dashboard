import asyncio
import pyshark
import pandas as pd
from collections import Counter

def analyse_capture(filepath):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    cap = pyshark.FileCapture(filepath, keep_packets=False)
    
    packets = []
    for pkt in cap:
        try:
            packets.append({
                'time': float(pkt.sniff_timestamp),
                'protocol': pkt.highest_layer,
                'src': pkt.ip.src,
                'dst': pkt.ip.dst,
                'length': int(pkt.length)
            })
        except AttributeError:
            continue
    
    cap.close()
    loop.close()
    
    df = pd.DataFrame(packets)
    
    results = {
        'total_packets': len(df),
        'top_sources': Counter(df['src']).most_common(5),
        'top_destinations': Counter(df['dst']).most_common(5),
        'protocols': Counter(df['protocol']).most_common(10),
        'total_data_mb': round(df['length'].sum() / 1024 / 1024, 2),
    }
    
    return results