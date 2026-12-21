---
license: mit
language:
- en
datasets:
- iris
metrics:
- accuracy
- f1
pipeline_tag: tabular-classification
---

## Model Details
Model name: tab_classifier1.01
Author: AD
Date: 18.12.2026
Version: 1.0
Model type: RandomForestClassifier (scikit-learn)
License: MIT

## Intended Use
The model was built with educational and illustrative purposes. It classifies Iris flowers into their scientific name based on their sepal and petal features.

- Out-of-scope Use: Not designed for research nor high-stakes decision making. 

## Factors (Facteurs)
- Tabular model
- The dataset contains 150 samples of measurements (length/width of sepals and petals) corresponding to three classes of iris flowers.
- The three classes: iris versicolor, iris setosa, iris virginica are evenly balanced at 50 samples each. 

## Metrics (Métriques)
`=== Métriques d'évaluation ===
Accuracy : 1.0000

Classification Report :
              precision    recall  f1-score   support

      setosa       1.00      1.00      1.00        10
  versicolor       1.00      1.00      1.00         9
   virginica       1.00      1.00      1.00        11

    accuracy                           1.00        30
   macro avg       1.00      1.00      1.00        30
weighted avg       1.00      1.00      1.00        30

Taille du jeu d'entraînement : 120 exemples
Taille du jeu de test        : 30 exemples``

Accuracy shows the overall percentage of flowers the model guessed correctly across the test set. Macro average calculates precision, recall, and F1 separately for each of the three flower species and averages them equally, so every species counts the same.This prevents the easilly classifiable flowers to hide the mistakes on the hard ones. Weighted average also averages those per-species scores, but gives more weight to species that have more examples in the test set. Because the Iris dataset has the same number of examples for each species, accuracy, macro average, and weighted average are very close.

## Training Data (Données d'entraînement)
- Dataset name: Iris flower dataset
- Source: sklearn.datasets.load_iris, 
- Size: 120 examples for training
- Features: Sepal and petal length and width.
- Target: iris versicolor, iris setosa, iris virginica

## Evaluation Data (Données d'évaluation)
- Source: same dataset as training (Iris flower dataset), test split
- Size: 30 examples in the test set 
- Split method: train/test split. Ratio test size: 0.2; Random State: 42
- Preprocessing: no specific preprocessing applied

## Quantitative Analyses (Analyses quantitatives)
On the 30-sample test, the model achieves an overall accuracy of 1 with completely homogeneous performance across all three classes: setosa (support 10), versicolor (support 9), and virginica (support 11) each record 1.00 precision, 1.00 recall, and 1.00 F1-score. 

## Ethical Considerations (Considérations éthiques)
This model is not suitable for high-stakes decisions uses and it should remain limited to educational demonstrations. Given its size and homogeneity, it yields a very accurate result that will likely not reflect real world complexities. In fact, the the Iris dataset is not  representative, it covers only a narrow historical sample across four sepal and petal measurements. Other Iris species, hybrids, cultivars, and shifts in geography, season, or measurement tools are missing.

## Caveats and Recommendations (Limites et recommandations)
- Very small dataset (150 observations). These results should not be generalized beyond the Iris dataset without further validation. 
- The data is not representative of the real world. Therefore testing should take place on data collected under varied conditions (locations, seasons, growth stages, and measurement setups), which can cause silent errors. 
- No cross-validation took place, this means that a more robust evaluation is necessary before any deployment. 

## Reproductibility
Git commit (git_sha): abc1234
MLflow run_id: 67260ab84e5e4f0a93c4fff67674f6a4
Dataset hash: N/A (not used in this chapter)
Model version : iris-v1
