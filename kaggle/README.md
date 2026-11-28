# Pakistani Cars Dataset

This is the text live on the Kaggle dataset's Data Card (set 2026-11-29), plus the dataset DOI.

**Dataset DOI:** https://doi.org/10.34740/kaggle/dsv/23034981

## About Dataset

For view-independent vehicle make and model recognition (VMMR): identifying a vehicle's make, model and generation from a single image, from any angle. It covers vehicles in Pakistani traffic, from internet listings and overhead traffic video across Pakistan. Images are low-resolution and realistic: occluded vehicles, partial views, overhead views under low illumination.

Supports the paper "A Novel FDLSR-Based Technique for View-Independent Vehicle Make and Model Recognition", Sensors 2023, 23, 7920 (ResNet50/152: 90%; VGG-16: 70.8%).

## Content

127,500 JPG images in 94 classes, labelled by make, model and generation (e.g. Honda_City_5 = Honda City, 5th generation). Train: 114,846; Valid: 6,327; Test: 6,327 — as published, no re-splitting. Kaggle unpacks the original zips, so the layout is Train/Train/[Class]/imgN.jpg (same for Valid and Test). The paper reports 129,000 images; the files contain 127,500.

## Acknowledgements

Sobia Hayee, Fawad Hussain and Muhammad Haroon Yousaf (Dept. of Computer Engineering, UET Taxila; SWARM Robotics Lab, NCRA). Funded in part by HEC Pakistan / NCRA grant DF-1009-31. Docs, class list, citation, PyTorch example: https://github.com/fawadh/rnd-hub

## Inspiration

Benchmark view-independent vehicle recognition on low-resolution, real-world traffic imagery — classification, fine-grained recognition, occlusion and viewpoint robustness. Contact: fawad.hussain@uettaxila.edu.pk

---

Other Data Card sections (set on Kaggle, not part of the description text): subtitle "127,500 images of Pakistani vehicles in 94 make/model classes"; tags Automobiles and Vehicles, Computer Vision, Image Classification; authors Sobia Hayee, Fawad Hussain, Muhammad Haroon Yousaf; coverage Pakistan, 2022; provenance (sources, collection methodology, paper citation https://doi.org/10.3390/s23187920); licence CC BY-NC 4.0; cover image is a collage of 8 dataset cars (workspace: datasets/pakistani-cars/kaggle/cover-collage.jpg).
