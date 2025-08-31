from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="polygen_scene",
    version="0.1.0",
    author="Your Name",
    description="Symbolic 2D scene generator using polynomial geometry",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/polygen_scene",
    packages=find_packages(),
    install_requires=["numpy", "matplotlib"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
    ],
    python_requires=">=3.7",
)
