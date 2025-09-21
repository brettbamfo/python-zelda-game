import pygame
from csv import reader # allows to read csv file
from os import walk

def import_csv_layout(path):
    terrian_map = []
    with open(path) as level_map:
        layout = reader(level_map, delimiter = ',')
        for row in layout: # whenever there is a -1 player can move there, and 395 means character can't move there
           terrian_map.append(list(row))
        return terrian_map

def import_folder(path):
    surface_list = []
    for _,__,img_files in walk(path):
        for image in img_files:
            full_path = path + '/' + image
            image_surf = pygame.image.load(full_path).convert_alpha()
            surface_list.append(image_surf)
        
        return surface_list