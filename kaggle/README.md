# Pakistani Cars Dataset

127,500 images, 94 classes, for view-independent vehicle make and model recognition in Pakistani traffic.

## About

Images collected from internet listings and Pakistani overhead traffic videos, cleaned and cropped. Labelled by make, model and generation — e.g. `Honda_City_5` = Honda City, 5th generation.

- View-independent, low resolution
- Includes occluded images, partial views and overhead camera views under low illumination
- JPG, one folder per class

## Splits

- `Train.zip` (4.9 GB) — 114,846 images, 94 classes
- `Valid.zip` (263 MB) — 6,327 images, 94 classes
- `Test.zip` (281 MB) — 6,327 images, 94 classes

Total: 127,500 images verified (114,846 Train + 6,327 Valid + 6,327 Test; the paper reports 129,000).

Full documentation, class list and example code are on GitHub: https://github.com/fawadh/rnd-hub

## Paper

Hayee, S.; Hussain, F.; Yousaf, M.H. A Novel FDLSR-Based Technique for View-Independent Vehicle Make and Model Recognition. *Sensors* 2023, *23*, 7920. https://doi.org/10.3390/s23187920

ResNet50 and ResNet152 both reached 90% accuracy on this dataset in the paper.

## Licence

CC BY-NC 4.0 — research and non-commercial use only, with attribution. Commercial use needs permission from the authors. Contact: fawad.hussain@uettaxila.edu.pk
