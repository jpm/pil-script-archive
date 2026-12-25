1) Copy vbx files onto your system dir, those are the newer version so dont be worried
on overwriting.. well check date before as you could receive this zip in 2 years or so..

2) Rename your sound list to midlist.txt. If you dont rename that file the pil would work 
but the exe would not! And will create a midlist.txt in your sound dir.

3) Open jb2.pil with an editor and change line $file:=c:\wav... with your path.

4)events : *!*@* level ON TEXT:@*:*:/runscript [jb2] $nick $1
	your level (if you have one) ON INPUT:@*:*:*1 |/runscript [jb2] $me $1

5) Add an alias for upjuke.exe. For a fast run append your sound dir to command line 
(i.e. /run upjuke.exe c:\wav). You can run it also outside of pirch

Thats it! At least I hope uh..
Enjoy
Gigetto

