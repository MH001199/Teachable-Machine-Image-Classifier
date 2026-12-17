# Image classification with Teachable Machine

How much does changing the training setup help a small image classifier? We compared four models on the same 40 photographs of cats, dogs, cups and buildings. Two standard models tied at **37/40 (92.5%)**, one more correct prediction than the baseline.

[Selected model](run02.zip) | [All 160 predictions](predictions.csv) | [Verification script](verify.py)

## Browse the project

[Photo gallery](GALLERY.md) · [Full report](REPORT.md) · [Training files](training/) · [Evaluation photos](evaluation/) · [Experiment records](experiments/)

| Cat | Dog | Cup | Building |
|---|---|---|---|
| ![Cat](training/Cats_01.jpg) | ![Dog](training/Dogs_01.jpg) | ![Cup](training/Cups_01.jpg) | ![Building](training/Buildings_01.jpg) |

Open [original.tm](training/original.tm) in Teachable Machine to inspect the project samples. [retrain02.tm](training/retrain02.tm) restores the selected training settings. Retraining can change predictions.

For a browser demo, download the repository ZIP and extract it. Open [ClassifierDemo.html](ClassifierDemo.html) locally with internet access for the libraries, select run02.zip, then choose an evaluation image. The selected export is also available as [model.json](model.json), [metadata.json](metadata.json) and [weights.bin](weights.bin).

## Experiment results

Each run used 32 source images (9 cats, 9 dogs, 6 cups and 8 buildings), including 7 reserved for internal evaluation. The learning rate was 0.001. Each external class had 10 images. Click a run to open its TensorFlow.js export.

| Run | Model | Epochs | Batch size | Internal | External | Accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| [01](run01.zip) | Standard baseline | 50 | 16 | 7/7 | 36/40 | 90.0% |
| [02](run02.zip) | Standard, selected | 100 | 16 | 7/7 | 37/40 | 92.5% |
| [03](run03.zip) | Standard | 50 | 32 | 6/7 | 37/40 | 92.5% |
| [04](run04.zip) | Embedded | 50 | 16 | 3/7 | 19/40 | 47.5% |

## Where the models differed

| Correct out of 10 | Cats | Dogs | Cups | Buildings |
| --- | ---: | ---: | ---: | ---: |
| Run 01 | 9 | 9 | 8 | 10 |
| Run 02 | 9 | 9 | 9 | 10 |
| Run 03 | 9 | 9 | 9 | 10 |
| Run 04 | 3 | 5 | 1 | 10 |

Runs 02 and 03 both missed Cat_05 and Dog_05. They disagreed on which cup was hardest. Run 02 missed Cup_05 and run 03 missed Cup_06. We chose run 02 for the demonstration because it classified one more internal image correctly. Seven internal images give limited evidence for that choice.

The embedded model identified all ten buildings but only one cup. Its 96 x 96 grayscale input also differs from the standard models' 224 x 224 color input, so this comparison cannot isolate the effect of image size.

## Check the results

Download the repository ZIP, extract it and run `python verify.py` from the extracted directory with Python 3.9 or later. No additional packages are required. The script checks archive integrity, class labels and weight sizes, then recalculates accuracy from the saved predictions. Each score in the CSV is the recorded top class confidence on a 0 to 1 scale.

## Use the selected model

Extract [run02.zip](run02.zip) and keep `model.json`, `metadata.json` and `weights.bin` together. Serve the directory over HTTP and load the model and metadata URLs with the [Teachable Machine image library](https://github.com/googlecreativelab/teachablemachine-community/tree/master/libraries/image). The standard exports contain the original label `Bildings`. The results table and CSV use `Buildings`.

## Scope and limitations

We trained each configuration once and used the same 40 external images for comparison and selection. A fresh evaluation set would be needed to estimate accuracy on new images. The public edition excludes the video, student identifiers and private file metadata. The verification script checks recorded results without running new predictions.
