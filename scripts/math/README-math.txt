================================================
functions for Floating point calculations
by Jellowe [083000]
================================================
Include this in your own script by using the
'$i' directive. EG: {$i [math]}
================================================
http://users.fdn.com/~kirkland
================================================


Instructions:

Add this PIL to your aliases.
In your own PIL script, use the $i directive to include this
library in your script. Here is an example:



{$i [math]}

begin
	writeln('Math included');
end;
{ end of example }




All of these functions will return the number in STRING form.
Here is a list of functions:
______________________________________________


FAdd	:	Adds two numbers

$answer	:= FAdd('1.5','99.7');

______________________________________________


FSub	:	Subtracts second number from  first

$answer	:= FSub('99.9','0.9');

______________________________________________


FMul	:	Mulitplies two numbers

$answer	:= FMul('5.1','5.5');

______________________________________________


FDiv	:	Divides first number by second

$answer	:= FDiv('99.9','33.3');

______________________________________________



