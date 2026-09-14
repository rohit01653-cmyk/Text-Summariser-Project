import setuptools

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()


_version = "0.0.0"

REPO_NAME = "Text-Summariser-Project"
AUTHOR_USER_NAME = "rohit0653-cmyk"
SRC_REPO = "textSummarizer"
AUTHOR_EMAIL = "rohit01653@gmail.com"

setuptools.setup(
    name=SRC_REPO,
    version=_version,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="A simple text summarizer for NLP app",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url=f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    packages=setuptools.find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)