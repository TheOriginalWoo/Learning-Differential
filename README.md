<div align="center">

# Differential Equation Tests

</div>

Set of modules working with differencial equations

> note
> this project uses my **useful functions** project. Click [here](https://github.com/TheOriginalWoo/Useful-fuctions-again.git) to check it out.

## Current tests
1. [Spring Weight Simulation](#1-spring-weight-simulation)
2. [Population Growth](#2-population-growth)
3. [Three objects motion](#3-three-objects-motion)
4. [Heat flow of a sheet](#4-heat-flow-of-a-sheet)

## 1) Spring Weight Simulation

Simulation of a mass connected to a solid pole via a (loaded/stretched) spring actiong with respect to time.

**Differenial equation:**  
$\ddot d = -\mu\dot d - kd$
> d: position, distance from center


**Equation flow**  
loop:  

$
\begin{aligned}
&1)\ddot x \ equation \\
&2)\frac{d\dot x}{dx} = \frac{\ddot x}{\dot x} \\
&3)\dot x = \dot x + \frac{d\dot x}{dx} . \dot x  \delta t \\
&4)x = x + \dot x \delta t
\end{aligned}
$

> note:  
> x=d in here


### Results
**Graph**
![spring graph](spring%20weight%20simulation/Spring%20graph.png)

**Video of simulation**

## 2) Population growth

Simulation of a growth of a population with respect to time

**Differential equation**  
$ \dot p = (1 - kp)p $
> k: constant. k ended up becoming,   
> $ 
> \begin{aligned}
> k = \frac{1}{p_{max}} 
> \end{aligned}
> $  

**Equation flow**  
loop: 
$ 
\begin{aligned}
&1)\dot p = (1 - kp)p \\
&2)p = \dot p \delta t
\end{aligned}
$

### Results  
**Graph**   
![population growth graph](population%20growth/Population%20growth%20graph.PNG)
> note  
> $k = 10^{-3}$

## 3) Three objects motion

Simulation of three masses with an attractive force to each other

**Differential equation**  
$ 
\begin{aligned}
\ddot x = \frac{km}{\Delta x ^ 2}
\end{aligned}
$  

> k: constant

**Equation flow**  
loop:  
$
\begin{aligned}
&1)\ddot x = \displaystyle\sum \frac{km_i}{\Delta x_i ^ 2} \\
&2)\dot x = \ddot x \delta t \\
&3)x = \dot x \delta t \\
\end{aligned}
$

## 4) Heat flow of a sheet  

Simulates the changes of temperature over time of a sheet (2d plane).  

**Differential equation**  
$
\begin{aligned}
& \frac{\partial T}{\partial t} = \alpha \cdot \frac{d^2T}{{dx}^2}
\end{aligned}
$

though in practice(a.k.a simulation), the following equation is used,  
$T = T + \delta t \cdot \alpha \cdot \displaystyle\sum_{k=1}^4 (T_i - T$)  

This simulation has no equation flow since all of the simulation is done through the above equation.

## Results  
**video**  
![heat spread vid](Heat%20spread/heat%20spread.gif)

> note:  
> i am aware that the video quality is dogshit. i am working on it

