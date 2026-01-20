from ultralytics.utils.plotting import Annotator
from ultralytics import YOLO
import cv2

shelves = YOLO("models/shelves.pt")
product = YOLO("models/product.pt")

SLOTS_PER_SHELF = 10

def product_and_shelves(img):
    count_p = 0
    count_s = 0

    results_p = product(img)
    results_s = shelves(img)

    annotator = Annotator(img.copy())

    for r in results_p:
        count_p = len(r.boxes)
        for box in r.boxes:
            b = box.xyxy[0]
            annotator.box_label(b, label=None, color=(0, 0, 255))

    for r in results_s:
        count_s = len(r.boxes)
        for box in r.boxes:
            b = box.xyxy[0]
            annotator.box_label(b, label=None, color=(255, 0, 0))

    total_slots = count_s * SLOTS_PER_SHELF
    empty_slots = max(0, total_slots - count_p)

    final_img = annotator.result()
    final_img = cv2.cvtColor(final_img, cv2.COLOR_BGR2RGB)

    return final_img, count_p, count_s, empty_slots

