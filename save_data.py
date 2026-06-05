import asyncio
asyncio.set_event_loop(asyncio.new_event_loop())

import json
from analyse import analyse_capture

results = analyse_capture('capture.pcapng')

output = {
    'total_packets': results['total_packets'],
    'total_data_mb': results['total_data_mb'],
    'top_sources': results['top_sources'],
    'top_destinations': results['top_destinations'],
    'protocols': results['protocols'],
}

with open('data.json', 'w') as f:
    json.dump(output, f)

print("Data saved to data.json successfully!")