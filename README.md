# slesinger-lab-projects
batch plotter for now, more to follow  
this readme will serve as the batch plotter and analysis sheet protocols for Gauri (hi gauri!!)  
i will make improvements as time passes, and upload them here  

# Getting Started

## Python Setup
To run this project, you will need Python 3.14  
Go to https://www.python.org/downloads/, select version 3.14, and follow the instructions  
IMPORTANT: When installing, make sure to let the installer install pip and add it to your path  

## Installing VSCode
You can run python programs through the terminal, but its a bit of a pain  
We can get around this by installing VSCode, which allows you to run any programs you have through its own terminal (shows up as a little play button on the upper right hand of the screen)  
Go to https://code.visualstudio.com/ and follow the instructions


## Setting Up your Python Environment
To get started, you need to install a number of libraries  
This can be done with a *virtual environment*, which saves you the trouble of manual installation  

Install miniconda (this is our virtual environment manager) at https://www.anaconda.com/docs/getting-started/miniconda/install/windows-cli-install and follow the instructions on the website  

Download the slesinger_lab_ephys_tools.yml  
This contains all the neccesary dependencies for the scripts to run

Open vscode and open the terminal  
Run:  
`conda env create -f slesinger_lab_ephys.yml`  
The environment name will match the name of the .yml file, but if you want to choose your own name (eg. "gauri's_ephys"), run:  
 
`conda env create -f slesinger_lab_ephys.yml -n gauri's_ephys`  

Now activate the environment by running:  

`conda activate INSERTENVNAMEHERE`  

with your environment name where my all caps placeholder is  

Now you can use that environment in VSCode! Go to the Python interpreter on the bottom right of the screen (should say Python 3.something), and click on it.  
Select your environment from the drop down menu at the top of the screen, and click on it.  



 
# Batch Plotter (batchplotterv2) Setup

## Creating Input and Output Folders  
After installing dependencies, the plotter is _almost_ ready to go, it just needs two things on your end:  
The plotter needs an _input folder_, which contains the actual recording files, and an _output folder_, where completed plots will be deposited  
These folders live on your desktop, and you can name them whatever you want

## Feeding Folder Paths to the Plotter  
After creating your input and output folders, you need to pass the locations of those folders to the plotter  
This happens in 2 lines: Line **81** (input) and line **86** (output)  
Right click on your designated **input** folder on your desktop (or wherever you put it), and select "copy as path"  
Go to line 74 of the program and replace the text surrounding the hashtags (INCLUDING THE HASHTAGS DO NOT LEAVE THEM IN) with your path  
Type a single lowercase letter "r" in front of the path  
The finished result will look something like **r"C:\Users\joego\Desktop\batchPlotterInput"**  
Repeat with your designated **output** folder on line 93

## perfusionInfo, drugDictionaries, and making sure people know what's in your perfusion lines  
One nifty feature of pyABF is that it known what external valves on or off at any given time, given as an eight-digit binary output 
perfusionInfo translates this into a dictionary of what sweeps have valve position 0 active, valve positon 1 active, and so on  
This information is plotted, and drugDictionaries is used to assign meaning to what is actually being released by those valves  
The first dictionary corresponds to what I use for KLS experiments, you can tweak it as neccesary to your workflows 




# Using batchplotterv2  

## A word of caution  
I have never had a file get corrupted by the script. That being said, only run use the plotter on DUPLICATES of your recording files.  
It can't hurt to be careful, and ephys data is hard enough to get already. Keep original files backed up and make copies for yourself to screw around with.  

## Directions  
Place the files you want plots of in your input folder  
Press the play button on the top of VSCode  
You will be prompted as to what perfusion dictionary you want to use. Select the option that aligns with your experiment and press ENTER.  
Check your output folder! You will now have one or more plots in PNG format.  
The script can handle as many recording files as you want, although it may take a second at higher volumes.   









