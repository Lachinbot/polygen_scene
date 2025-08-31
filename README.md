#Acknowledgments

This project was born out of a series of thoughtful questions and conversations that challenged me to think differently. I’d like to thank:

- Eachone who asked “Why not use polynomials for image generation? along with Noise generation?”
- The curious minds who wondered how symbolic geometry could replace noise
- Those who nudged me to publish, even when I wasn’t sure it was ready
- Specific thanks to students whom i engage in discussion with text to image generation
- Thanks also to Ashwin Rajagopalan M (Advocate) and Dr Sambath Narayanan(Phd in Fluid Dynamics) for constantly asking me questions and to my parents too.
- This was born out to constant questions to me on subjects like Stable diffusion and how denoising happens with scheduler.
- There came an idea for this python package to generate smooth polynomial images from text, which can be added to existing methods to try to reduce time in smooth rendering or to tune it to fasten the process of image generation or in combination with already existing methods


Your questions became my roadmap. This project is for you.


Simple use 

from polygen_scene import extract_objects, draw_scene

sentence = "mountain mountain zebra tree"
objects = extract_objects(sentence)
draw_scene(objects)