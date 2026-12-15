# Packages
import os
import numpy as np
import pandas as pd
from astropy.io import fits
import matplotlib.pyplot as plt

# PyRAF
from pyraf import iraf
iraf.noao()
iraf.onedspec()

# create initial folders
for folder in ['00_original', 'binary']:
    
    if folder not in os.listdir('.'):
        
        os.mkdir(folder)

# add star/spectrum to trash file
if 'trash' not in os.listdir('.'):
    
    t = open('trash', 'w')
    t.write('star,ARCFILE\n')
    t.close()
    
def add_trash(star, arcfile):
    
    t = open('trash', 'a+')       
    t.write(star + ',' + arcfile.replace('.fits', '') + '\n')
    t.close()
        
    return('\n\nSpectrum ' + arcfile + ' of ' + star + ' added to trash list.\n\n')   

for i in os.listdir('.'):
    if i[-8:] == '_eso.csv':
        eso_file = i
        
eso = pd.read_csv(eso_file, comment = '#')
eso = eso[eso['R (&lambda;/&delta;&lambda;)'] == 115000]
eso = eso.rename(columns = {'Uploaded file input value': 'star', 'SNR (spectra)': 'SNR'})
eso = eso[(eso['Object'] != 'Sun') & (eso['Object'] != 'SUN')].reset_index(drop = True)

nasa = pd.read_csv('nasa_exoplanet_archive.csv', low_memory = False, comment = '#')
nasa = nasa[pd.isna(nasa['ra']) == False]
nasa = nasa[pd.isna(nasa['dec']) == False]

stars = eso.drop_duplicates('star').reset_index(drop = True)['star']

# Check if the spectra are, in fact, of the star that they are assigned
yes = pd.DataFrame()
for star in stars:

    ra = nasa[nasa['hostname'] == star].reset_index(drop = True).loc[0, 'ra']
    dec = nasa[nasa['hostname'] == star].reset_index(drop = True).loc[0, 'dec']
    temp = eso[(eso['RA'] > ra-0.02) & (eso['RA'] < ra+0.02) & (eso['DEC'] > dec-0.02) & (eso['DEC'] < dec+0.02)]

    temp1 = temp[temp['star'] == star] # correct id
    temp2 = temp[temp['star'] != star] # incorrect id
    temp2.loc[:,'star'] = star

    yes = pd.concat([yes, temp1, temp2])

eso = yes
del temp, temp1, temp2, yes

for i in os.listdir('.'):
    if 'ADP.' in i:
        os.remove(i)

for s, star in enumerate(stars):
    
    if star.replace(' ', '') not in os.listdir('00_original'):
    
        print(s, star)
        
        if star.replace(' ', '') not in os.listdir('00_original'):
    
                os.mkdir('00_original/' + star.replace(' ', '')) # create star's folder 
                
        # Check spectra that are in trash
        trash = pd.read_csv('trash')
        temp = eso[(eso['star'] == star) & (eso['ARCFILE'].isin(trash['ARCFILE']) == False)]
        temp = temp.sort_values('SNR', ascending = False).reset_index(drop = True) # sorting based on SNR values

        # Check if the spectra is, in fact, of this star
        ra = nasa[nasa['hostname'] == star].reset_index(drop = True).loc[0, 'ra']
        dec = nasa[nasa['hostname'] == star].reset_index(drop = True).loc[0, 'dec']
        temp = temp[(temp['RA'] > ra-0.2) & (temp['RA'] < ra+0.2) & (temp['DEC'] > dec-0.2) & (temp['DEC'] < dec+0.2)]

        if len(temp) != 0:
            
            for i, arcfile in enumerate(temp['ARCFILE']):
        
                print(i, arcfile)
        
                w = open('n', 'w')
                w.write(str(s) + ' ' + star + ' ' + str(i) + ' ' + arcfile)
                w.close()
        
                if arcfile + '.fits' not in os.listdir('00_original/' + star.replace(' ', '')):
        
                    if arcfile not in os.listdir('binary'):
        
                        os.system('wget https://dataportal.eso.org/dataportal_new/file/' + arcfile) # download spectrum
    
                        # Deal with private data
                        if arcfile not in os.listdir('.'):
                            
                            add_trash(star, arcfile)
    
                        else:
                            
                            # Convert to txt
                            hdul = fits.open(arcfile)
                            hdr = hdul[1].data
            
                            f = open(arcfile + '.txt', 'w')
                            for i in range(len(hdr[0][0])):
                                f.write(str(hdr[0][0][i]) + '\t' + str(hdr[0][1][i]) + '\n')
                            f.close()
            
                            f = open(arcfile + '.txt', 'r').read()
            
                            if len(f) == 0:
                                
                                os.remove(arcfile)
                                add_trash(star, arcfile)
            
                            else:
            
                                os.system('mv ' + arcfile + ' binary/.')
                                
                                # txt to 1d spectrum
                                iraf.rspectext(input = arcfile + '.txt', output = '00_original/' + star.replace(' ', '') + '/' + arcfile + '.fits', dtype = 'interp')
                                
                            os.remove(arcfile + '.txt')
                            
        # Clean empty folders
        if len(os.listdir('00_original/' + star.replace(' ', ''))) == 0:
            os.system('rm -r 00_original/' + star.replace(' ', ''))