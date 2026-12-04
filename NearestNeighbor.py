from math import sqrt
from collections import Counter
import sys

def euclidean_distance(r1, r2):
   dist = 0.0
   for i in range(len(r1)-1):
     dist += (r1[i] - r2[i])**2

   return sqrt(dist)


def get_neighbors(training, testing_row, num_neighbors):
    if num_neighbors <= 0 or num_neighbors > len(training):
      raise ValueError(
        f"k ({num_neighbors}) must be between 1 and {len(training)}."
      )

    distances = [
        (training_row, euclidean_distance(testing_row, training_row))
        for training_row in training
    ]
    distances.sort(key=lambda tup: tup[1])
    return [row for row, _ in distances[:num_neighbors]]

def percent_accuracy(actual, predicted):
    if not actual:
        raise ValueError("The actual label lists can't be empty.")
    correct = sum(1 for act, pred in zip(actual, predicted) if act == pred)
    return (correct / len(actual)) * 100.0

def predicting_classification(training, row, num_neighbors):
   neighbors = get_neighbors(training, row, num_neighbors)
   labels = [neighbor[-1] for neighbor in neighbors]
   return Counter(labels).most_common(1)[0][0]

def k_nearest_neighbors(training, testing, num_neighbors):
   return [
      predicting_classification(training, row, num_neighbors) for row in testing
  ]


def load_dataset(filename):
  dataset = []
  with open(filename, "r", encoding="utf-8") as f:
    for line in f:
      line = line.strip()
      if not line:
        continue
      parts = [p.strip() for p in line.split(",")]
      if len(parts) != 5:
        raise ValueError(f"Expected 5 columns, got {len(parts)}: {line}")
      features = [float(x) for x in parts[:-1]]
      label = parts[-1]
      dataset.append(features + [label])
  return dataset

def main():
  if len(sys.argv) != 4:
    print("Using: python NearestNeighbor.py <train_file> <test_file> <k>")
    sys.exit(1)

  train_path = sys.argv[1]
  test_path = sys.argv[2]
  k = int(sys.argv[3])

  training = load_dataset(train_path)
  testing = load_dataset(test_path)

  actual = [row[-1] for row in testing]
  predicted = k_nearest_neighbors(training, testing, k)
  accuracy = percent_accuracy(actual, predicted)

  print(f"k={k}: {accuracy:.2f}%")


if __name__ == "__main__":
  main()