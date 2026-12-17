# Image classification with Teachable Machine

[Data gallery](GALLERY.md) · [Predictions](predictions.csv) · [Experiments](experiments/)

## 1.  Introduction

A cat sitting on a bed and a cat walking on a pavement belong to the same class, although the two photographs look quite different. When we train an image classifier, we want it to recognise the cat in both pictures. With only a few examples, it is difficult to tell which details the model has learnt to use.

For this project, we used Google Teachable Machine to classify images into four groups. We chose cats, dogs, cups and buildings. Cats and dogs share some features, such as fur and pointed ears. Cups vary in shape and colour, while a building may fill the whole picture or appear in the distance.

We started with 32 labelled images and tested four models on the same 40 additional photographs. We wanted to see whether changing the training settings would help the classifier recognise new examples. We also compared the Standard and Embedded image projects.

## 2.  Objectives

- Organise the images by class and keep the external photographs separate from the images used to build the models.

- Train a baseline model and study the effect of changing the number of epochs, the batch size and the type of image project.

- Compare the internal accuracy, confusion matrices and learning curves with the predictions on the 40 external photographs.

- Identify the images that caused repeated errors and select a model for the demonstration.

### How we measured success

We counted a prediction as correct when the class with the highest score matched the photograph’s label. We also looked at the errors for each class. This helped us check whether a high overall score hid a problem with one group of images.

## 3.  Literature Review

### Learning from labelled images

In supervised learning, each training example comes with a label. The network produces a score for each class and uses a loss function to measure the error in its prediction. During training, the network adjusts its weights to reduce this loss [1].

Convolutional neural networks use filters to recognise patterns in different parts of an image. Early layers can respond to simple features such as edges. Later layers combine these features into more complex patterns [2]. For example, the outline of a handle may help identify a mug, although the handle will not be visible from every angle.

### Transfer learning and Teachable Machine

Transfer learning allows a model to use knowledge gained from a previous task [3]. This approach is useful when the available training set is small. A model that has already learnt visual features can use them to distinguish a new set of classes.

Teachable Machine provides a browser interface for collecting examples, training a classifier and checking its predictions [4]. We used the preview to examine individual photographs and the training graphs to follow the performance over several epochs.

### Why we used two checks

Accuracy tells us how often the highest scoring class is correct. Loss also reflects how much weight the model gives to the correct answer. Two models can have the same accuracy and still give quite different scores to the same image [1].

A model may learn the training images very well and still make mistakes on unfamiliar examples. This is known as overfitting [1]. We therefore examined the training and internal test curves together, then checked the predictions on photographs from a separate folder.

## 4.  Methodology

### 4.1  Image collection and preparation

We used the 32 images in the group’s original Teachable Machine project. The project contained nine images each for cats and dogs, six for cups and eight for buildings. We kept the original class sizes throughout the four experiments.

| Class | Project images | Training | Internal test | External test |
|---|---|---|---|---|
| Cats | 9 | 7 | 2 | 10 |
| Dogs | 9 | 7 | 2 | 10 |
| Cups | 6 | 5 | 1 | 10 |
| Buildings | 8 | 6 | 2 | 10 |
| Total | 32 | 25 | 7 | 40 |

<img src="training/Cats_01.jpg" width="175" alt="Cats_01"> <img src="training/Dogs_01.jpg" width="175" alt="Dogs_01"> <img src="training/Cups_01.jpg" width="175" alt="Cups_01"> <img src="training/Buildings_01.jpg" width="175" alt="Buildings_01">

We selected ten additional photographs from each class for the external test. We kept these files in a separate set and gave each one an identifier, such as Cat_01. We used the same identifiers in the spreadsheet and the saved screenshots.

<img src="experiments/run02_00.png" width="350" alt="run02_00">

### 4.2  Training the four models

We used the Standard image project for the first three experiments. We started with 50 epochs, a batch size of 16 and a learning rate of 0.001. We then changed one setting at a time relative to this baseline.

| Experiment | Project type | Epochs | Batch size | Learning rate |
|---|---|---|---|---|
| 01 | Standard | 50 | 16 | 0.001 |
| 02 | Standard | 100 | 16 | 0.001 |
| 03 | Standard | 50 | 32 | 0.001 |
| 04 | Embedded | 50 | 16 | 0.001 |

An epoch is one pass through the training set. In Experiment 02, we doubled the number of passes to see whether further training would reduce the errors. In Experiment 03, we returned to 50 epochs and increased the batch size. The chosen batch size of 32 exceeded the 25 training examples, so it describes the setting we entered.

In Experiment 04, we switched to the Embedded project and restored the baseline settings. This changed the input from a 224 × 224 colour image to a 96 × 96 greyscale image. We could compare the two project types, although we could not isolate the effect of colour or resolution alone.

### 4.3  Testing and recording the predictions

After each run, we saved the accuracy for each class, the confusion matrix and the two learning curves. We then selected File in the Preview panel and loaded the external photographs one at a time. We recorded the predicted class and its displayed score for each image.

We treated the label “Bildings” in the first three projects as “Buildings” when comparing the results. This spelling correction did not change any prediction.

We divided the number of correct predictions by 40 and multiplied by 100 to find the external accuracy. For individual classes, we used the ten photographs belonging to that class as the denominator.

## 5.  Results and Discussion

### 5.1  Internal test results

The first two models classified all seven internal images correctly. Experiment 03 classified one cat as a dog. Experiment 04 correctly classified both cats and one building, giving three correct predictions out of seven.

| Experiment | Cats | Dogs | Cups | Buildings | Overall |
|---|---|---|---|---|---|
| 01 | 2/2 | 2/2 | 1/1 | 2/2 | 100% |
| 02 | 2/2 | 2/2 | 1/1 | 2/2 | 100% |
| 03 | 1/2 | 2/2 | 1/1 | 2/2 | 85.7% |
| 04 | 2/2 | 0/2 | 0/1 | 1/2 | 42.9% |

<img src="experiments/run01_03.png" width="350" alt="run01_03"> <img src="experiments/run02_03.png" width="350" alt="run02_03">

<img src="experiments/run03_03.png" width="350" alt="run03_03"> <img src="experiments/run04_03.png" width="350" alt="run04_03">

Each row shows the actual class and each column shows the prediction. In Experiment 04, both dogs and the only cup were classified as buildings. With just one cup in the internal test, a single prediction determined the entire score for that class.

### 5.2  Accuracy and loss during training

<img src="experiments/run01_04.png" width="350" alt="run01_04"> <img src="experiments/run01_05.png" width="350" alt="run01_05">

<img src="experiments/run02_04.png" width="350" alt="run02_04"> <img src="experiments/run02_05.png" width="350" alt="run02_05">

<img src="experiments/run03_04.png" width="350" alt="run03_04"> <img src="experiments/run03_05.png" width="350" alt="run03_05">

<img src="experiments/run04_04.png" width="350" alt="run04_04"> <img src="experiments/run04_05.png" width="350" alt="run04_05">

The first two models reached full internal accuracy early in training. In Experiment 02, the internal loss rose slightly after its initial drop, although the class predictions stayed correct. In Experiment 03, the internal accuracy stayed below the training accuracy.

Experiment 04 showed the clearest sign of overfitting. Training accuracy reached 100% while internal accuracy settled near 43%. The internal loss continued to rise as the training loss fell.

### 5.3  External test results

Experiment 02 correctly classified 37 of the 40 photographs. It confused one cat with a dog, one dog with a cat and one cup with a cat. All ten buildings were classified correctly.

| Actual class | Predicted Cats | Predicted Dogs | Predicted Cups | Predicted Buildings |
|---|---|---|---|---|
| Cats | 9 | 1 | 0 | 0 |
| Dogs | 1 | 9 | 0 | 0 |
| Cups | 1 | 0 | 9 | 0 |
| Buildings | 0 | 0 | 0 | 10 |

### Two cups that changed the result

The confusion matrix hides a difference between the two models. Experiment 02 recognised the green mug but missed the dark cup. Experiment 03 did the opposite. The two mistakes appear in the same cell of the matrix because both models chose Cats when they were wrong.

<img src="evaluation/Cup_05.jpg" width="350" alt="Cup_05"> <img src="evaluation/Cup_06.jpg" width="350" alt="Cup_06">

For Cup_05, Experiment 02 gave Cats 50% and Cups 48%. A difference of only two percentage points decided the label. In contrast, the same model gave Cats 98% for Dog_05. A high score can accompany a wrong prediction.

## 6.  Comparison Between Models

Each model saw the same ten external photographs per class. This gave us 160 predictions across four runs on 40 distinct test files. Table 5 shows how many photographs each model classified correctly.

| Run | Cats | Dogs | Cups | Buildings | Correct | Accuracy |
|---|---|---|---|---|---|---|
| 01 | 9 | 9 | 8 | 10 | 36/40 | 90.0% |
| 02 | 9 | 9 | 9 | 10 | 37/40 | 92.5% |
| 03 | 9 | 9 | 9 | 10 | 37/40 | 92.5% |
| 04 | 3 | 5 | 1 | 10 | 19/40 | 47.5% |

### What changed from the baseline?

Experiment 02 corrected two mistakes from the baseline, Cup_02 and Cup_06, but introduced a new error on Cup_05. Experiment 03 corrected Cup_02 and still missed Cup_06. The net improvement was one photograph in both cases, equivalent to 2.5 percentage points.

Cat_05 and Dog_05 were difficult for all three Standard models. Cat_05 shows the animal from above and Dog_05 shows the dog from behind and to the side. These views may explain some of the difficulty, although the predictions alone cannot tell us which features the models used.

### Why the building score needs a closer look

The Embedded model recognised every building. It also labelled three cats and five cups as buildings. Only 10 of its 18 building predictions were correct, giving a precision of 55.6% for Buildings. The other models made no false building predictions.

### Model selected for the demonstration

We selected Experiment 02. It tied with Experiment 03 on the external photographs and correctly classified seven internal images compared with six for Experiment 03. We used this one-image difference to break the tie. More tests would be needed to establish whether either setting gives a consistent advantage.

## 7.  Limitations

### Size and variety of the dataset

The project included only six examples of cups. Several showed plain cups against a white background. The external photographs included people holding mugs, printed designs and objects on tables. These differences could affect the predictions. With only ten external images per class, one error changed the class result by ten percentage points.

### Reliability of the comparison

We recorded one training run per setting. The internal class counts were the same, but we did not verify that the same seven files were held out on every run. One internal error changed the overall result by about 14.3 percentage points.

We also used the external results to choose a model. The reported accuracy describes the photographs used in that comparison. An independent estimate for the selected model would require a further set of photographs that played no part in the choice.

### Possible improvements

We would start by adding more cup images with different backgrounds and more side and overhead views of cats and dogs. We would then repeat each setting several times with a fixed evaluation set and report the range of scores. This would help us judge whether the gain of one correct answer is repeatable.

## 8.  Conclusion

The Standard model trained for 100 epochs with a batch size of 16 and a learning rate of 0.001 correctly classified 37 out of 40 external photographs. The model trained for 50 epochs with a batch size of 32 achieved the same result. Both improved on the baseline by one photograph.

The Embedded model classified 19 photographs correctly. Its training accuracy reached 100%, but it recognised only one of the ten external cups. Checking the individual predictions helped us see where the models struggled and why the training score alone was insufficient for choosing a model.

## 9.  References

[1]    I. Goodfellow, Y. Bengio and A. Courville, Deep Learning. Cambridge, MA, USA, MIT Press, 2016.

[2]    Y. LeCun, Y. Bengio and G. Hinton, “Deep learning,” Nature, vol. 521, pp. 436–444, 2015. doi 10.1038/nature14539.

[3]    S. J. Pan and Q. Yang, “A survey on transfer learning,” IEEE Transactions on Knowledge and Data Engineering, vol. 22, no. 10, pp. 1345–1359, 2010.

[4]    M. Carney et al., “Teachable Machine: Approachable web-based tool for exploring machine learning classification,” Extended Abstracts of the 2020 CHI Conference on Human Factors in Computing Systems, pp. 1–8, 2020.

### Project records

The original Teachable Machine project and the saved training panels for Experiments 01–04 provide the class counts, training settings and internal results. The external results come from Final_Model_Comparison.xlsx and the individual prediction screenshots. Each image identifier matches the corresponding file in the evaluation folder.