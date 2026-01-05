import pygame
import scripts
import utilities            #This just gets the module, not specific functions
utilities.printf("Hello World")     #You have to reference the module


from utilities import *         #Import only what you need



def function1():
    scripts.printf("change")            #No need to reference the module
    pass

function1()

#D.R.Y.