import os
import matplotlib.pyplot as plt
import numpy as numpy
import scipy
from scipy import stats
import copy
numpy.set_printoptions(precision=3)

os.chdir('D:\Kuba\IBPM')
# -*- coding: utf-8 -*-




Template1 = {'All': [], 'Gdynia-IB': [], 'Gdynia-PM': [],'UMK-PM': [],'Staszic-PM': [],'Batory-IB': [], 'Batory-PM': [], 'K': [],'M': []};

Template2 = copy.deepcopy(Template1)
Template3 = copy.deepcopy(Template1)
Template4 = copy.deepcopy(Template1)
Template5 = copy.deepcopy(Template1)
Template6 = copy.deepcopy(Template1)
Template7 = copy.deepcopy(Template1)
Template8 = copy.deepcopy(Template1)
Template9 = copy.deepcopy(Template1)
Template10 = copy.deepcopy(Template1)
Template11 = copy.deepcopy(Template1)
Template12 = copy.deepcopy(Template1)
Template13 = copy.deepcopy(Template1)
Template14 = copy.deepcopy(Template1)
Template15 = copy.deepcopy(Template1)
Template16 = copy.deepcopy(Template1)
Template17 = copy.deepcopy(Template1)
Template18 = copy.deepcopy(Template1)
Template19 = copy.deepcopy(Template1)
Template20 = copy.deepcopy(Template1)

Stat = {'God': Template1, 'Relativism': Template2,
        'Gender': Template3, 'Religion': Template4,
        'Positivism': Template5, ##'Metaphysics': Template6,
        'Tradition': Template7, 'H-Harm': Template8,
        'H-Fairness': Template9, 'H-Loyalty': Template10,
        'H-Authority': Template11, 'H-Purity': Template12,
        'Chastity': Template13, 'Mathematics': Template14,
        'StudyAbroad': Template15, 'Religiosity': Template16,
        'Utility': Template17, 'GenderRoles': Template18,
        'Abortion': Template19, 'SameSex': Template20
        };

Names = {'Gdynia': 'III LO w Gdyni','UMK': 'Liceum UMK w Toruniu','Staszic': 'XIV LO im. Staszica w Warszawie',
         'Batory': 'II LO im. Batorego w Warszawie','IB': '(IB)','PM': u'turą','K': 'Kobieta','M': u'Mężczyzna'};

NamesInvert = {'III LO w Gdyni': 'Gdynia','Liceum UMK w Toruniu': 'UMK','XIV LO im. Staszica w Warszawie': 'Staszic',
         'II LO im. Batorego w Warszawie': 'Batory','(IB)': 'IB',u'turą': 'PM','Kobieta': 'K',u'Mężczyzna': 'M'};

Groups = {'All': [], 'Gdynia-IB': [], 'Gdynia-PM': [],'UMK-PM': [],'Staszic-PM': [],'Batory-IB': [], 'Batory-PM': [], 'K': [],'M': []};

V = [];

import csv
with open('DataEdited.txt', 'r', encoding='utf-8') as f:
    Data = csv.reader(f, dialect='excel', delimiter='\t')
    for row in Data:
        V.append(row);

GdyniaIB = [];
GdyniaPM = [];
UMK = [];
Staszic = [];
BatoryIB = [];
BatoryPM = [];
IB = [];
PM = [];
K = [];
M = [];
j = 1;
while j < len(V):
    if int(V[j][11]) > 2:
        del V[j];
    else:
        j = j+1;

def Remove(position, group):
    j=1;
    while j < len(V):

        if V[j][position] ==  group:
            del V[j];
        else:
            j = j+1;
    return

#Remove(1, 'Liceum UMK w Toruniu');
#Remove(1, 'III LO w Gdyni');
#Remove(1, 'XIV LO im. Staszica w Warszawie');
#Remove(1, 'II LO im. Batorego w Warszawie');
Remove(5, u'Mężczyzna');
#Remove(5, 'Kobieta');

## Here we may delete IB individuals
##j=1;
##while j < len(V):
##
##    if V[j][2][(len(V[j][2])-4):len(V[j][2])]  ==  '(IB)':
##        del V[j];
##    else:
##        j = j+1;


del V[0];

for i in range(len(V)):
    Groups['All'].append(V[i]);
    if V[i][1] == 'III LO w Gdyni' and V[i][2][(len(V[i][2])-4):len(V[i][2])] == '(IB)':
        Groups['Gdynia-IB'].append(V[i]);
    if V[i][1] == 'III LO w Gdyni' and V[i][2][(len(V[i][2])-4):len(V[i][2])] == u'turą':
        Groups['Gdynia-PM'].append(V[i]);
    if V[i][1] == 'Liceum UMK w Toruniu':
        Groups['UMK-PM'].append(V[i]);
    if  V[i][1] == 'XIV LO im. Staszica w Warszawie':
        Groups['Staszic-PM'].append(V[i]);
    if  V[i][1] == 'II LO im. Batorego w Warszawie' and V[i][2][(len(V[i][2])-4):len(V[i][2])] == '(IB)':
        Groups['Batory-IB'].append(V[i]);
    if  V[i][1] == 'II LO im. Batorego w Warszawie' and V[i][2][(len(V[i][2])-4):len(V[i][2])] == u'turą':
        Groups['Batory-PM'].append(V[i]);
    if  V[i][5] == 'Kobieta':
        Groups['K'].append(V[i]);
    if  V[i][5] == u'Mężczyzna':
        Groups['M'].append(V[i]);

for group in Groups.keys():
    print(group, len(Groups[group]));

def Pearson(catX, catY):
    X = Stat[catX]['All'];
    Y = Stat[catY]['All'];
    [r, p] = scipy.stats.pearsonr(X,Y);
    if p < 0.02:
        ##print('Correlation coefficient r between ' + catX + ' and ' + catY + ': %.4g' % r, 'p=%.3g' % p);
        print(catX + ' vs ' + catY + ': %.2g,' % r, 'p = %.2g' % p);

    return [r, p];

def Ttest(cat, group1, group2):
    X = Stat[cat][group1];
    Y = Stat[cat][group2];
    if len(X) == 0:
        print(group1);
    if numpy.mean(Y) > numpy.mean(X):
        grouptemp = group1;
        group1 = group2;
        group2 = grouptemp;
    [t, p] = scipy.stats.ttest_ind(X,Y, equal_var = False);
    if p < 0.05:
        print('Group ' + group1 + ' believes in ' + cat + ' more than group ' + group2 + ' with a p-value of: %.4g' % p);
    return p;


def Write( item , v):
    for group in Groups.keys():
        for ind in Groups[group]:
            s = 0;
            for k in v:
                k = int(k);
                s = s + numpy.sign(k)*int(ind[abs(k)]);
            Stat[item][group].append(s);

    return

def WriteDesc( item , k):
    for group in Groups.keys():
        for ind in Groups[group]:
            s = ind[k];
            Stat[item][group].append(s);

    return

def PrintStats(item):
    print(item + '-Gdynia: ', numpy.mean(Stat[item]['Gdynia']));
    print(item + '-UMK: ', numpy.mean(Stat[item]['UMK']));
    print(item + '-Staszic: ', numpy.mean(Stat[item]['Staszic']));
    print(item + '-Batory: ', numpy.mean(Stat[item]['Batory']));

    print(item + '-IB: ', numpy.mean(Stat[item]['IB']));
    print(item + '-PM: ', numpy.mean(Stat[item]['PM']));

    print(item + '-K: ', numpy.mean(Stat[item]['K']));
    print(item + '-M: ', numpy.mean(Stat[item]['M']));

    return

def ComparisonPlot(item):
    Av = {};
    Stdev = {};
    for group in Stat[item].keys():
        Av[group] = numpy.mean(Stat[item][group]);
        Stdev[group] = numpy.sqrt(numpy.var(Stat[item][group])/len(Stat[item][group]));
    plt.errorbar(range(len(Stat[item])), list(Av.values()), yerr = list(Stdev.values()), capsize =6, linestyle = 'None', marker = '.');
    plt.xticks(range(len(Stat[item])), list(Stat[item].keys()));
    plt.title(item);
    plt.show();
    return

def PieChart(item):
    Height = 3;
    Width = 3;
    i = 0;
    for group in Stat[item].keys():
        i = i+1;
        plt.subplot(Height, Width, i);
        unique, counts = numpy.unique(Stat[item][group], return_counts=True)
        Array = numpy.asarray((unique,counts))
        plt.pie(Array[:][1]);
    plt.show();
    return

Write('God', [45]); # This should be 45
Write('Relativism', [43, 52]);
Write('Religion', [21, -39, 40, -41, -42, -44, 45, 46, -50, -51]);
Write('Positivism', [41, 42]);
Write('Tradition', [38]);
##Write('Metaphysics', [46]); # Soul only
Write('Chastity', [36]);
Write('Religiosity', [48, 49]); # Maybe 49 only?
Write('Mathematics', [-3]);
Write('StudyAbroad', [4]);
Write('Utility', [37]);
Write('GenderRoles', [30]);
WriteDesc('Abortion', 53);
WriteDesc('SameSex', 54);
A = numpy.concatenate(([6], numpy.linspace(12, 32, num = 5)), axis=0 );


Write('H-Harm', A);
Write('H-Fairness', 1+A);
Write('H-Loyalty', 2+A);
Write('H-Authority', 3+A);
Write('H-Purity', 4+A);


##PrintStats('God');
##PrintStats('Metaphysics');
##PrintStats('Religion');
##PrintStats('Tradition');
##PrintStats('Relativism');
##PrintStats('Positivism');
##
#PrintStats('H-Harm');
#PrintStats('H-Fairness');
#PrintStats('H-Loyalty');
#PrintStats('H-Authority');
#PrintStats('H-Purity');

for category in Stat.keys():

    if category != 'Gender' and category != 'Abortion' and category != 'SameSex':
        Ttest(category, 'K', 'M');
        
for category in Stat.keys():

    if category != 'Gender' and category != 'Abortion' and category != 'SameSex':
        Ttest(category, 'All', 'Gdynia-PM');
        Ttest(category, 'All', 'UMK-PM');
        Ttest(category, 'All', 'Staszic-PM');
        Ttest(category, 'All', 'Batory-PM');
        Ttest(category, 'All', 'Gdynia-IB');
        Ttest(category, 'All', 'Batory-IB');

##for category in Stat.keys():
##    
##    if category != 'Gender' and category != 'Abortion' and category != 'SameSex' and category != 'Tradition':
##
##        for category2 in Stat.keys():
##               if category2 != category and category2 != 'Gender' and category2 != 'Abortion' and category2 != 'SameSex' and category2 != 'Tradition':
##                    Pearson(category, category2);


TableNames = ['Mathematics',
              'H-Harm','H-Fairness', 'H-Loyalty','H-Authority', 'H-Purity',
              'Chastity','Utility','GenderRoles','Tradition',
              'God', 'Positivism', 'Relativism', 'Religion','Religiosity'];

#ComparisonPlot('God');
#ComparisonPlot('GenderRoles');
#ComparisonPlot('Chastity');
#ComparisonPlot('Tradition');
#ComparisonPlot('Religiosity');

#PieChart('GenderRoles')
#PieChart('Abortion');
#PieChart('SameSex');
#PieChart('Chastity');

##Pearson('Religiosity', 'Chastity');
##Pearson('Utility', 'Chastity');
##Pearson('Religiosity', 'Utility');
##Pearson('Positivism', 'Religion');
##Pearson('Relativism', 'Religion');
##Pearson('Relativism', 'Positivism');
##Pearson('Mathematics', 'Positivism');
##Pearson('Mathematics', 'Religiosity');
##Pearson('Mathematics', 'Relativism');
##Pearson('Mathematics', 'God');



## 0: signatura czasowa
## 1-5: zmienne kontrolne (Szkoła, klasa, zainteresowania, plany, płeć)
## 6-21: Matryce moralne Haidta A (11: Matematyka, throw out if > 2)
## 22-37: Matryce moralne Haidta B (30: Men/women)
## Dodatkowo, 21 i 36: Religia+ (Bóg, seks)
## 38 Tradycja+
## 39 Religia-
## 40 Religia+
## 41, 42 Pozytywizm+, Religia-, Metaf.-(?)
## 43 Relatywizm+
## 44 Religia-
## 45 Religia+ (Bóg)
## 46 Religia+(?), Metaf.+ (soul?)
## 47-49: Religijność (self-reported)
## 50-51: Religia-
## 52: Relatywizm+
## 53-54 Aborcja, same-sex marriage.
## 55: Adres email
## 56: opcje (nagroda + wyniki)
