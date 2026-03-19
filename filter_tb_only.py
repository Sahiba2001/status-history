import json
import re

input_file = "external_api_for_codes.txt" 
output_file = "tb_indicators.json"

with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()


pattern = re.compile(
    r'\{\s*"IndicatorCode"\s*:\s*"TB_[^"]+".*?\}',
    re.DOTALL
)

matches = pattern.findall(text)


tb_indicators = []
for block in matches:
    try:
        tb_indicators.append(json.loads(block))
    except json.JSONDecodeError:
        pass


with open(output_file, "w", encoding="utf-8") as f:
    json.dump(tb_indicators, f, indent=4, ensure_ascii=False)

print(f"✅ Exported {len(tb_indicators)} TB indicators to {output_file}")
