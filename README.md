# Pakistani Cars Dataset

**Vehicle make and model recognition — 127,500 images, 94 classes**

[![Kaggle](https://img.shields.io/badge/Kaggle-Download%20dataset-blue)](https://www.kaggle.com/datasets/fhsabf/pakistani-cars-dataset)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)
[![Paper](https://img.shields.io/badge/Paper-Sensors%202023%2C%2023%2C%207920-green)](https://doi.org/10.3390/s23187920)

This repository is the home page for the **Pakistani Cars** dataset. The dataset itself is **not** stored here — it is hosted on Kaggle, and this repo routes you there. GitHub holds the documentation, licence, citation and example code.

**Download the dataset on Kaggle:** https://www.kaggle.com/datasets/fhsabf/pakistani-cars-dataset

**Dataset DOI:** https://doi.org/10.34740/kaggle/dsv/23059065

## About

The Pakistani Cars dataset was created for view-independent vehicle make and model recognition, including cars seen in Pakistani traffic. Images were collected from internet listings and Pakistani overhead traffic videos at different locations, then cleaned and cropped.

- **127,500 images** (verified from the zips; the paper reports 129,000)
- **94 classes**, labelled by make, model and generation — for example `Honda_City_5` is the Honda City, 5th generation
- **View-independent, low resolution**
- Includes **occluded images, partial views and overhead camera views under low illumination**
- Format: **JPG**, one folder per class

### Related research

Two papers use this dataset:

**1. The benchmark dataset paper:**

> Hayee, S.; Hussain, F.; Yousaf, M.H.; Yasir, M.; Ahmad, S.; Viriri, S. A benchmark dataset and methodology for fine grained vehicle make and model classification. *Frontiers in Computer Science* **2025**, *7*, 1561899. https://doi.org/10.3389/fcomp.2025.1561899

Authors: Sobia Hayee, Fawad Hussain, Muhammad Haroon Yousaf, Muhammad Yasir, Shahzor Ahmad and Serestina Viriri — UET Taxila; SWARM Robotics Lab, NCRA; Lahore Leads University; Synapsify, Islamabad; University of KwaZulu-Natal, South Africa.

In that paper, EfficientNet reached **97.3% accuracy** and the Vision Transformer **98.5%** on this dataset.

**2. The FDLSR method paper:**

> Hayee, S.; Hussain, F.; Yousaf, M.H. A Novel FDLSR-Based Technique for View-Independent Vehicle Make and Model Recognition. *Sensors* **2023**, *23*, 7920. https://doi.org/10.3390/s23187920

Authors: Sobia Hayee, Fawad Hussain, Muhammad Haroon Yousaf — Department of Computer Engineering, University of Engineering & Technology, Taxila, Pakistan; SWARM Robotics Lab, National Center of Robotics & Automation (NCRA).

In the paper, ResNet50 and ResNet152 both reached **90% accuracy** on this dataset, and VGG-16 reached 70.8%.

## Dataset splits — as published, unchanged

| Split | Kaggle folder | Images (verified) |
|---|---|---:|
| Train | `Train/` | 114,846 |
| Valid | `Valid/` | 6,327 |
| Test | `Test/` | 6,327 |
| **Total** | | **127,500** |

Verified from the original zips before upload: Valid and Test each contain 6,327 JPG images across all 94 classes, with the same per-class counts in both splits (for example Suzuki Mehran 935, Wagon Minibus 588, Bus 447; smallest classes 16). The full per-class table is in [`classes.md`](classes.md).

Kaggle unpacks zip archives while processing a dataset, so the three original zips (Train.zip 4.9 GB, Valid.zip 263 MB, Test.zip 281 MB) arrive on Kaggle as folders of images — the images themselves are unchanged, there are just no zip files to download. Each split folder contains one nested folder of the same name, holding the 94 class folders:

```
Train/
  Train/
    Suzuki_Mehran/
      img1.jpg
      ...
    Toyota_Corolla_11/
      ...
Valid/
  Valid/
    Suzuki_Mehran/
      ...
Test/
  Test/
    Suzuki_Mehran/
      ...
```

The dataset is used exactly as supplied — Train / Valid / Test as above, no re-splitting.

### Image index (Version 2)

Version 2 adds `image_index.csv` at the dataset root — a machine-readable index of all 127,500 images, one row per image:

| Column | Meaning |
|---|---|
| `split` | Train, Valid or Test |
| `class` | Make/model/generation, e.g. `Honda_City_5` |
| `path` | The image's path in the dataset, e.g. `Train/Train/Honda_City_5/img1.jpg` |

```python
import pandas as pd

index = pd.read_csv("image_index.csv")
print(index["class"].value_counts().head())
```

Note: both papers report 129,000 images; the zips as supplied contain 127,500 (114,846 Train + 6,327 Valid + 6,327 Test). The 2025 paper's tables explain the difference: 127,500 images come from the four annotation iterations, plus 1,500 images from the final 10-second test sequences.

## Download

### Option 1 — Kaggle website

Open the dataset page and click Download. You will need a free Kaggle account.

https://www.kaggle.com/datasets/fhsabf/pakistani-cars-dataset

### Option 2 — Kaggle CLI

```bash
pip install kaggle
kaggle datasets download -d fhsabf/pakistani-cars-dataset --unzip
```

You will need a Kaggle API token (`kaggle.json`) from your Kaggle account settings.

### Option 3 — kagglehub (Python)

```python
import kagglehub

path = kagglehub.dataset_download("fhsabf/pakistani-cars-dataset")
print(path)
```

## Quick start

```python
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

train = datasets.ImageFolder("Train/Train", transform=transform)
loader = DataLoader(train, batch_size=32, shuffle=True)
print(len(train), train.classes[:5])
```

A fuller example is in [`examples/load_dataset.py`](examples/load_dataset.py).

## Licence — research use only

This dataset is licensed under **CC BY-NC 4.0** (Creative Commons Attribution-NonCommercial 4.0 International). See [`LICENSE`](LICENSE).

- You may use it for **research and non-commercial** purposes, with attribution.
- **Commercial use is not allowed** without permission from the authors.
- If you use this dataset, please cite the paper (below).

The paper itself is open access under CC BY; the dataset licence above is the one that applies to the images.

## Citation

```bibtex
@article{hayee2023novel,
  title   = {A Novel FDLSR-Based Technique for View-Independent Vehicle Make and Model Recognition},
  author  = {Hayee, Sobia and Hussain, Fawad and Yousaf, Muhammad Haroon},
  journal = {Sensors},
  volume  = {23},
  pages   = {7920},
  year    = {2023},
  doi     = {10.3390/s23187920},
  url     = {https://doi.org/10.3390/s23187920}
}
```

```bibtex
@article{hayee2025benchmark,
  title   = {A benchmark dataset and methodology for fine grained vehicle make and model classification},
  author  = {Hayee, Sobia and Hussain, Fawad and Yousaf, Muhammad Haroon and Yasir, Muhammad and Ahmad, Shahzor and Viriri, Serestina},
  journal = {Frontiers in Computer Science},
  volume  = {7},
  pages   = {1561899},
  year    = {2025},
  doi     = {10.3389/fcomp.2025.1561899},
  url     = {https://doi.org/10.3389/fcomp.2025.1561899}
}
```

Also in [`CITATION.bib`](CITATION.bib).

Cite the dataset itself with its Kaggle DOI:

```bibtex
@misc{hayee2026pakistani,
  title     = {Pakistani Cars Dataset},
  author    = {Hayee, Sobia and Hussain, Fawad and Yousaf, Muhammad Haroon and Yasir, Muhammad and Ahmad, Shahzor and Viriri, Serestina},
  year      = {2026},
  publisher = {Kaggle},
  doi       = {10.34740/kaggle/dsv/23059065},
  url       = {https://doi.org/10.34740/kaggle/dsv/23059065}
}
```

## Contact

- Fawad Hussain — fawad.hussain@uettaxila.edu.pk
- Kaggle: [@fhsabf](https://www.kaggle.com/fhsabf)
- GitHub: [@fawadh](https://github.com/fawadh)

Questions about access or commercial use: please contact the authors above.

## Acknowledgements

Funded in part by HEC Pakistan / NCRA grant DF-1009-31, as noted in the paper.

This work was partially supported by the Higher Education Commission (HEC) Technology Development Fund (TDF) grant TDF03-219 for Dr. Shahzor Ahmad when he was an Assistant Professor at the National University of Sciences and Technology, Pakistan.
