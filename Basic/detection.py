
import json
# defining main
def main():
    text = '{"image": "apple_01.jpg", "detections": [{"label": "bruise", "confidence": 0.91}, {"label": "mold", "confidence": 0.42}, {"label": "cut", "confidence": 0.77}]}'
    data = json.loads(text)

    count = detection_text(data)
    print(count)



# defining detection text
def detection_text(data):
    count = 0
    for item in data["detections"]:
        if item["confidence"] >= 0.5:
            print(f"{item['label']}: {item['confidence']:.0%}")
            count += 1
    return count        

if __name__=="__main__":
    main()