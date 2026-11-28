"""Load the Pakistani Cars dataset with PyTorch / torchvision.

Download first from Kaggle, e.g.:
    kaggle datasets download -d fhsabf/pakistani-cars-dataset --unzip

Expected layout after download (Kaggle unpacks the original zips, so each
split has a nested folder of the same name):
    Train/Train/<Class>/imgN.jpg
    Valid/Valid/<Class>/imgN.jpg
    Test/Test/<Class>/imgN.jpg
"""

from pathlib import Path

import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader


def get_loaders(data_root=".", batch_size=32, image_size=224, num_workers=4):
    root = Path(data_root)
    transform = transforms.Compose([
        transforms.Resize((image_size, image_size)),
        transforms.ToTensor(),
    ])

    train = datasets.ImageFolder(root / "Train" / "Train", transform=transform)
    valid = datasets.ImageFolder(root / "Valid" / "Valid", transform=transform)
    test = datasets.ImageFolder(root / "Test" / "Test", transform=transform)

    print(f"Train: {len(train)} images, {len(train.classes)} classes")
    print(f"Valid: {len(valid)} images")
    print(f"Test:  {len(test)} images")

    return (
        DataLoader(train, batch_size=batch_size, shuffle=True, num_workers=num_workers),
        DataLoader(valid, batch_size=batch_size, num_workers=num_workers),
        DataLoader(test, batch_size=batch_size, num_workers=num_workers),
    )


if __name__ == "__main__":
    train_loader, valid_loader, test_loader = get_loaders()
    images, labels = next(iter(train_loader))
    print(images.shape, labels.shape)
    print("PyTorch", torch.__version__)
