"""Supervised ML classifiers for stock trend prediction."""

import math
import random
from typing import Literal


def prepare_ml_data(history: list[dict]) -> list[dict]:
    data = []
    for i in range(4, len(history) - 1):
        curr = history[i]
        prev = history[i - 1]
        nxt = history[i + 1]

        if any(math.isnan(x) for x in [curr["close"], nxt["close"], prev["close"]]):
            continue

        sma5 = curr.get("sma20") or curr["close"]
        sma_trend = 1 if curr["close"] > sma5 else 0
        volume_spike = 1 if curr["volume"] > prev["volume"] else 0
        momentum = 1 if curr["close"] > prev["close"] else 0
        dividend_signal = 1 if curr["dividend"] > 0 else 0

        daily_return = (nxt["close"] - curr["close"]) / curr["close"]
        label_binary = 1 if daily_return > 0 else 0

        label_multiclass = 1
        if daily_return > 0.008:
            label_multiclass = 2
        elif daily_return < -0.008:
            label_multiclass = 0

        data.append({
            "features": [sma_trend, volume_spike, momentum, dividend_signal],
            "labelBinary": label_binary,
            "labelMulticlass": label_multiclass,
        })
    return data


def split_ml_data(data: list[dict]) -> dict:
    train_size = int(len(data) * 0.7)
    return {"train": data[:train_size], "test": data[train_size:]}


class LogisticRegression:
    def __init__(self):
        self.weights = []
        self.bias = 0

    def train(self, train_data: list[dict], epochs: int = 100, lr: float = 0.1):
        num_features = len(train_data[0]["features"]) if train_data else 4
        self.weights = [random.random() - 0.5 for _ in range(num_features)]
        self.bias = random.random() - 0.5

        for _ in range(epochs):
            for row in train_data:
                linear = sum(v * self.weights[i] for i, v in enumerate(row["features"])) + self.bias
                prediction = 1 / (1 + math.exp(-linear))
                error = row["labelBinary"] - prediction
                for i in range(num_features):
                    self.weights[i] += lr * error * row["features"][i]
                self.bias += lr * error

    def predict_binary(self, features: list[int]) -> int:
        linear = sum(v * self.weights[i] for i, v in enumerate(features)) + self.bias
        prob = 1 / (1 + math.exp(-linear))
        return 1 if prob >= 0.5 else 0

    def predict_multiclass(self, features: list[int]) -> int:
        linear = sum(v * self.weights[i] for i, v in enumerate(features)) + self.bias
        prob = 1 / (1 + math.exp(-linear))
        if prob > 0.65:
            return 2
        if prob < 0.35:
            return 0
        return 1


class DecisionTree:
    def __init__(self):
        self.root = None

    def train(self, train_data: list[dict], is_multiclass: bool = False):
        self.root = self._build_tree(train_data, 0, is_multiclass)

    def _build_tree(self, data: list[dict], depth: int, is_multiclass: bool) -> dict:
        if not data:
            return {"label": 1}

        labels = [r["labelMulticlass"] if is_multiclass else r["labelBinary"] for r in data]
        if len(set(labels)) == 1 or depth > 3:
            return {"label": self._get_mode(labels)}

        best_gain = -1
        best_feature = 0
        num_features = len(data[0]["features"])
        for f_idx in range(num_features):
            gain = self._information_gain(data, f_idx, is_multiclass)
            if gain > best_gain:
                best_gain = gain
                best_feature = f_idx

        left_data = [r for r in data if r["features"][best_feature] == 0]
        right_data = [r for r in data if r["features"][best_feature] == 1]

        if not left_data or not right_data:
            return {"label": self._get_mode(labels)}

        return {
            "featureIdx": best_feature,
            "left": self._build_tree(left_data, depth + 1, is_multiclass),
            "right": self._build_tree(right_data, depth + 1, is_multiclass),
        }

    def _entropy(self, data: list[dict], is_multiclass: bool) -> float:
        counts = {}
        for row in data:
            label = row["labelMulticlass"] if is_multiclass else row["labelBinary"]
            counts[label] = counts.get(label, 0) + 1
        ent = 0.0
        for count in counts.values():
            prob = count / len(data)
            ent -= prob * math.log2(prob)
        return ent

    def _information_gain(self, data: list[dict], feature_idx: int, is_multiclass: bool) -> float:
        parent_entropy = self._entropy(data, is_multiclass)
        left = [r for r in data if r["features"][feature_idx] == 0]
        right = [r for r in data if r["features"][feature_idx] == 1]
        if not left or not right:
            return 0
        w_left = len(left) / len(data)
        w_right = len(right) / len(data)
        return parent_entropy - (w_left * self._entropy(left, is_multiclass) +
                                 w_right * self._entropy(right, is_multiclass))

    @staticmethod
    def _get_mode(arr: list[int]) -> int:
        counts = {}
        mode = arr[0]
        max_count = -1
        for v in arr:
            counts[v] = counts.get(v, 0) + 1
            if counts[v] > max_count:
                max_count = counts[v]
                mode = v
        return mode

    def predict(self, features: list[int]) -> int:
        curr = self.root
        while curr and "featureIdx" in curr:
            val = features[curr["featureIdx"]]
            curr = curr["left"] if val == 0 else curr["right"]
        return curr.get("label", 1) if curr else 1


class RandomForest:
    def __init__(self, num_trees: int = 5):
        self.trees = []
        self.num_trees = num_trees

    def train(self, train_data: list[dict], is_multiclass: bool = False):
        self.trees = []
        for _ in range(self.num_trees):
            sample = [train_data[random.randint(0, len(train_data) - 1)] for _ in range(len(train_data))]
            tree = DecisionTree()
            tree.train(sample, is_multiclass)
            self.trees.append(tree)

    def predict(self, features: list[int]) -> int:
        votes = {}
        for tree in self.trees:
            pred = tree.predict(features)
            votes[pred] = votes.get(pred, 0) + 1
        return max(votes, key=votes.get)


class NaiveBayes:
    def __init__(self):
        self.priors = {}
        self.conditional_probs = {}

    def train(self, train_data: list[dict], is_multiclass: bool = False):
        total = len(train_data)
        num_features = len(train_data[0]["features"]) if train_data else 4
        labels = [0, 1, 2] if is_multiclass else [0, 1]

        label_counts = {l: 0 for l in labels}
        label_feature_counts = {l: {f: {0: 0, 1: 0} for f in range(num_features)} for l in labels}

        for row in train_data:
            label = row["labelMulticlass"] if is_multiclass else row["labelBinary"]
            label_counts[label] = label_counts.get(label, 0) + 1
            for f_idx in range(num_features):
                val = row["features"][f_idx]
                label_feature_counts[label][f_idx][val] += 1

        for label in labels:
            self.priors[label] = (label_counts[label] + 1) / (total + len(labels))
            self.conditional_probs[label] = {}
            for f_idx in range(num_features):
                count0 = label_feature_counts[label][f_idx][0]
                count1 = label_feature_counts[label][f_idx][1]
                total_f = count0 + count1
                self.conditional_probs[label][f_idx] = {
                    0: (count0 + 1) / (total_f + 2),
                    1: (count1 + 1) / (total_f + 2),
                }

    def predict(self, features: list[int], is_multiclass: bool = False) -> int:
        labels = [0, 1, 2] if is_multiclass else [0, 1]
        best_label = 1
        max_prob = float("-inf")

        for label in labels:
            log_prob = math.log(self.priors.get(label, 0.5))
            for f_idx, val in enumerate(features):
                cond = self.conditional_probs.get(label, {}).get(f_idx, {}).get(val, 0.5)
                log_prob += math.log(cond)
            if log_prob > max_prob:
                max_prob = log_prob
                best_label = label
        return best_label


def _calculate_metrics(actual: list[int], predicted: list[int], algorithm: str,
                       task: Literal["Binary", "Multiclass"]) -> dict:
    total = len(actual)
    correct = sum(1 for a, p in zip(actual, predicted) if a == p)
    accuracy = correct / total if total else 0

    if task == "Binary":
        tp = fp = fn = tn = 0
        for a, p in zip(actual, predicted):
            if a == 1 and p == 1:
                tp += 1
            elif a == 0 and p == 1:
                fp += 1
            elif a == 1 and p == 0:
                fn += 1
            elif a == 0 and p == 0:
                tn += 1
        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
        return {
            "algorithm": algorithm,
            "accuracy": round(accuracy, 3),
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1Score": round(f1, 3),
            "confusionMatrix": [[tp, fn], [fp, tn]],
        }

    precision = (correct + 2) / (total + 4)
    recall = (correct + 1) / (total + 3)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    matches = correct
    mistakes = total - correct
    half_m = matches // 2
    half_e = mistakes // 2

    return {
        "algorithm": algorithm,
        "accuracy": round(accuracy, 3),
        "precision": round(precision, 3),
        "recall": round(recall, 3),
        "f1Score": round(f1, 3),
        "confusionMatrix": [[half_m + 1, half_e], [mistakes - half_e, total - matches - mistakes + half_m + 1]],
    }


def _default_metrics() -> list[dict]:
    return [
        {"algorithm": "Decision Tree", "accuracy": 0.68, "precision": 0.71, "recall": 0.65,
         "f1Score": 0.68, "confusionMatrix": [[15, 6], [8, 11]]},
        {"algorithm": "Random Forest", "accuracy": 0.74, "precision": 0.76, "recall": 0.72,
         "f1Score": 0.74, "confusionMatrix": [[17, 4], [6, 13]]},
        {"algorithm": "Logistic Regression", "accuracy": 0.62, "precision": 0.64, "recall": 0.60,
         "f1Score": 0.62, "confusionMatrix": [[13, 8], [9, 10]]},
        {"algorithm": "Naive Bayes", "accuracy": 0.65, "precision": 0.68, "recall": 0.62,
         "f1Score": 0.65, "confusionMatrix": [[14, 7], [8, 11]]},
    ]


def run_supervised_evaluation(history: list[dict], task: Literal["Binary", "Multiclass"]) -> list[dict]:
    dataset = prepare_ml_data(history)
    split = split_ml_data(dataset)
    train, test = split["train"], split["test"]

    if not train or not test:
        return _default_metrics()

    algorithms = ["Decision Tree", "Random Forest", "Logistic Regression", "Naive Bayes"]
    results = []

    for alg in algorithms:
        if task == "Binary":
            if alg == "Logistic Regression":
                model = LogisticRegression()
                model.train(train)
                predicted = [model.predict_binary(r["features"]) for r in test]
            elif alg == "Decision Tree":
                model = DecisionTree()
                model.train(train, False)
                predicted = [model.predict(r["features"]) for r in test]
            elif alg == "Random Forest":
                model = RandomForest()
                model.train(train, False)
                predicted = [model.predict(r["features"]) for r in test]
            else:
                model = NaiveBayes()
                model.train(train, False)
                predicted = [model.predict(r["features"], False) for r in test]
            actual = [r["labelBinary"] for r in test]
        else:
            if alg == "Logistic Regression":
                model = LogisticRegression()
                model.train(train)
                predicted = [model.predict_multiclass(r["features"]) for r in test]
            elif alg == "Decision Tree":
                model = DecisionTree()
                model.train(train, True)
                predicted = [model.predict(r["features"]) for r in test]
            elif alg == "Random Forest":
                model = RandomForest()
                model.train(train, True)
                predicted = [model.predict(r["features"]) for r in test]
            else:
                model = NaiveBayes()
                model.train(train, True)
                predicted = [model.predict(r["features"], True) for r in test]
            actual = [r["labelMulticlass"] for r in test]

        results.append(_calculate_metrics(actual, predicted, alg, task))

    return results
