# Ковылин Александр Б05-432 

### Задачи на построение регулярных выражений по словесному описанию

#### Задача 1

![alt text](images/1.png)

Рассмотрим всевозможные расположения двух b и не более двух a:

1. aabb
2. abab
3. abba
4. baba
5. baab
6. bbaa
7. abb
8. bab
9. bba
10. bb
     
Для начала рассмотрим все случаи когда 2я $a$ находится после всех $b$: 3,4,6 тогда в конце имеет место суффикс со вторым условием:
$suf_{no bc} = (a+c)^*b^*(a(a+c)^*b^*)^*$

тогда рассмотрим выражения для префиксов:
$(3 + 4 + 6) = (c^*ac^*bc^*bc^*a + c^*bc^*ac^*bc^*a + c^*bc^*bc^*ac^*a )$

Теперь рассмотрим случаи где букв $a$ хотя бы 2, но после последней нужно требовать хотя бы одной $b$: 2,5. Для этого достаточно в суффиксе потребовать наличия $b$:
$suf_{no bc with b} = (a+c)^*b^+(a(a+c)^*b^*)^*$

Префиксы:
$(2+5) = (c^*ac^*bc^*a + c^*bc^*ac^*a)$

Из случаев где букв $a$ бывает произвольное кол-во осталось - 1:
$c^*ac^*ac^*b(a(a+c)^*)^*b(a(suf_{nobc})^*)^*$ 

Здесь мы лишь предусмотрели прослойку из $a$ для первого суффикса

Остались случаи с фиксированным количеством букв $a$:

7: $c^*ac^*bc^*b(b + c)^*$
8: $c^*bc^*ac^*b(b + c)^*$
9: $c^*bc^*bc^*a(b + c)^*$
10: $c^*bc^*b(b + c)^*$

Итого: $1 + (3 + 4 + 6)suf_{nobc} + (2 + 5)suf_{nobcwithb} + (7 + 8 + 9 + 10)$

#### Задача 2

![alt text](images/2.png)

Заметим что как только мы встречаем $а$, то начинаем блок вида
$block = ab^*d$
То есть на самом деле  мы можем заменить букву $a$ на букву $block$

Итого: $(block + b + c + d)^*$

#### Задача 3

![alt text](images/3.png)

Построим сведением автомата к реглярному выражению

q0: $a$ - четно, $b$ - четно
q1: $a$ - нечетно, $b$ - четно
q2: $a$ - четно, $b$ - нечетно
q3: $a$ - нечетно, $b$ - нечетно


``` mermaid
flowchart LR
start(( )) --> q0((q0))
q0 --> |a| q1((q1))
q0 --> |b| q2((q2))
q1 --> |b| q3((q3))
q1 --> |a| q0
q2 --> |b| q0
q2 --> |a| q3
q3 --> |a| q2
q3 --> |b| q1
q2 --> f((end))


style f stroke:#e53935,stroke-width:3px;
```

``` mermaid
flowchart LR
start(( )) --> q0((q0))
q0 ---> |b| q2((q2))
q2 --> |b| q0
q2 --> |a| q3((q3))
q0 --> |ab| q3
q0 --> |aa| q0
q3 --> |bb| q3
q3 --> |ba| q0
q3 --> |a| q2
q2 --> f((end))


style f stroke:#e53935,stroke-width:3px;
```

``` mermaid
flowchart LR
start(( )) --> q0((q0))
q0 --> |"(b + ab(bb)*a)"| q2((q2))
q2 --> |"(b + a(bb)*ba)"| q0
q0 --> |"(aa + ab(bb)*ba)"| q0
q2 --> |"a(bb)*a"|q2
q2 --> f((end))


style f stroke:#e53935,stroke-width:3px;
```

``` mermaid
flowchart LR
start(( )) --> q0((q0))

q0 --> |"(aa + ab(bb)*ba + ((b + ab(bb)*a)(a(bb)*a)*(b + a(bb)*ba)))"| q0
q0 --> |"(b + ab(bb)*a(a(bb)*a)*)"|f((end))


style f stroke:#e53935,stroke-width:3px;
```

Итого: $((aa + ab(bb)^*ba + ((b + ab(bb)^*a)(a(bb)^*a)^*(b + a(bb)^*ba)))^*(b + ab(bb)^*a(a(bb)^*a)^*))$

#### Задача 4

![alt text](images/4.png)

Действуем аналогично

q0: Пустое слово
q1: слово оканчивается на $a$
q2: слово оканчивается на $b$
q3: слово оканчивается на $c$
 
``` mermaid
flowchart LR
start(( )) --> q0((q0))
q0 --> |a| q1((q1))
q0 --> |b| q2((q2))
q0 --> |c| q3((q3))
q1 --> |b| q2
q2 --> |a| q1
q2 --> |c| q3
q3 --> |b| q2
q3 --> |a| q1
q1 --> |c| q3
q2 --> f((end))
q1 --> f((end))
q0 --> f((end))
q3 --> f((end))

style f stroke:#e53935,stroke-width:3px;
```

``` mermaid
flowchart LR
start(( )) --> q0((q0))
q0 --> |"(a + ca)"| q1((q1))
q0 --> |"(b + cb)"| q2((q2))
q1 --> |"ca"| q1
q2 --> |"cb"| q2
q1 --> |"(b + cb)"| q2
q2 --> |"(a + ca)"| q1
q2 --> |"c"|f((end))
q1 --> |"c"|f((end))
q0 --> |"c"|f((end))


style f stroke:#e53935,stroke-width:3px;
```

``` mermaid
flowchart 
start(( )) --> q0((q0))
q0 --> |"(a + ca + (b + cb)(cb)*(a + ca))"| q1((q1))
q1 --> |"(ca + (a + ca)(cb)*(b + cb))"| q1
q1 ---> |"(c + (b + cb)(cb)*c)"| f((end))
q0 --> |"(c + (b + cb)(cb)*c)"|f((end))


style f stroke:#e53935,stroke-width:3px;
```

Итого: $(c + (b + cb)(cb)^*c + (a + ca + (b + cb)(cb)^*(a + ca))(ca + (a + ca)(cb)^*(b + cb))^*)(c + (b + cb)(cb)^*c)$

### Задачи на построение конечных автоматов по словесному описанию

#### Задача 1

 ![alt text](images/5.png)

 Разобъем все множество состояний на дизъюнктные 
 qE1, qE2, qE0 - позиции на четном месте, а индекс - значение разности
 QO1, qO2, qO0 - аналогично для нечетных позиций

 ``` mermaid
 flowchart LR
 start(( )) --> q0((qE0))
 q0 --> |b| q3((qO0))
 q0 --> |a| q5((qO2))
 q3 --> |a| q0
 q3 --> |b| q1((qE1))
 q1 --> |a| q3
 q1 --> |b| q4((qO1))
 q4 --> |a| q1
 q4 --> |b| q2((qE2))
 q2 --> |b| q5
 q2 --> |a| q4
 q5 --> |a| q2
 q5 --> |b| q0

 
 style q2 stroke:#e53935,stroke-width:3px,fill:none
 style q5 stroke:#e53935,stroke-width:3px,fill:none
 ```

#### Задача 2

 ![alt text](images/6.png)

Аналогично разобъем на состояния:

qABC, где A $\in$ {E, O} - четность текущей позиции; B $\in$ {0,1,2} - кол-во букв $c$ на нечетных местах; C $\in$ {T,F} была ли а на четной позиции
       

 ``` mermaid
 flowchart LR
 classDef accept stroke:#e53935,stroke-width:3px;

 start(( )) --> E0f((qE0F))
 E0f --> |b| O0f((qO0F))
 E0f --> |a| O0f
 E0f --> |c| O1f((qO1F))

 O0f --> |a| E0t((qE0T))
 O0f --> |b| E0f
 O0f --> |c| E0f

 E0t --> |b| O0t((qO0T))
 E0t --> |a| O0t
 E0t --> |c| O1t((qO1T)) 

 O0t --> |b| E0t 
 O0t --> |a| E0t
 O0t --> |c| E0t


 

 E1f --> |b| O1f
 E1f --> |a| O1f
 E1f --> |c| O2f((qO2F))

 O1f --> |a| E1t((qE1T))
 O1f --> |b| E1f((qE1F))
 O1f --> |c| E1f

 E1t --> |b| O1t
 E1t --> |a| O1t
 E1t --> |c| O2t((qO2T))

 O1t --> |b| E1t 
 O1t --> |a| E1t
 O1t --> |c| E1t




 E2f --> |b| O2f
 E2f --> |a| O2f

 O2f --> |a| E2t((qE2T))
 O2f --> |b| E2f((qE2F))
 O2f --> |c| E2f

 E2t --> |b| O2t
 E2t --> |a| O2t

 O2t --> |b| E2t 
 O2t --> |a| E2t
 O2t --> |c| E2t

 class E2t,O2t,E1t,O1t,E0t,O0t accept;
 
 ```

#### Задача 3

![alt text](images/7.png)

В этом случае классами будут qD, где D - разница между кол-вом а и кол-вом б

 ``` mermaid
 flowchart LR
  classDef accept stroke:#e53935,stroke-width:3px;

 start(( )) --> q0((q0))
 q0 --> |b| q-1((q-1))
 q0 --> |a| q1((q1))
 q1 --> |a| q2((q2))
 q1 --> |b| q0
 q2 --> |b| q1
 q-1 --> |b| q-2((q-2))
 q-1 --> |a| q0
 q-2 --> |a| q-1

class q2,q1,q0,q-1,q-2 accept;
 ```

#### Задача 4

 ![alt text](images/8.png)

 Здесь используем классы вида qAB, где A $\in {0,1,2}$ - кол-во букв а в слове, а B $\in {T,F}$ - есть ли с после последней а

  ``` mermaid
 flowchart LR
  classDef accept stroke:#e53935,stroke-width:3px;
 start(( )) --> 0f((q0F))

 
 0f --> |a| 1f((q1F))
 0f --> |"c,b"| 0f

 1f --> |b| 1f
 1f --> |a| 2f((q2F))
 1f --> |c| 1t((q1T))

 1t --> |b| 1t
 1t --> |a| 2f

 2f --> |b| 2f
 2f --> |c| 2t((q2T))

 2t --> |b| 2t
 class 0f,1f,2f,1t,2t accept;
 ```

#### Задача 5
 ![alt text](images/9.png)

Классы определяем  аналогично задаче 3

 ``` mermaid
 flowchart LR
  classDef accept stroke:#e53935,stroke-width:3px;

 start(( )) --> q0((q0))
 q0 --> |b| q-1((q-1))
 q0 --> |a| q1((q1))
 q1 --> |a| q2((q2))
 q1 --> |b| q0
 q2 --> |b| q1
 q2 --> |a| q3((q3))
 q3 --> |b| q2
 q-1 --> |a| q0

class q3,q2,q1,q0,q-1 accept;
 ```

#### Задача 6
![alt text](images/10.png)

qABC, где A $\in$ {E, O} - четность текущей позиции; B $\in$ {0,1} - четность букв $a$ на нечетных местах; C $\in$ {0, 1} - четность букв $b$ на четных местах; 

 ``` mermaid
 flowchart LR
 classDef accept stroke:#e53935,stroke-width:3px;

 start(( )) --> E00((qE00))
 E00 --> |b| O00((qO00))
 E00 --> |a| O10((qO10))

 O00 --> |a| E00
 O00 --> |b| E01((qE01))

 E01 --> |b| O01((qO01))
 E01 --> |a| O11((qO11))
 
 O01 --> |a| E01
 O01 --> |b| E00

 E10 --> |b| O10
 E10 --> |a| O00

 O10 --> |a| E10
 O10 --> |b| E11((qE11))

 E11 --> |b| O11
 E11 --> |a| O01

 O11 --> |a| E11
 O11 --> |b| E10((qE10))

 class E01,O01 accept;
 ```

### Задачи на определение регулярности языка 

#### Задача 1

![alt text](images/11.png)

Для произвольного $P$:

1. $\omega = a^Pba^Pb$
2. $\omega = xyz$
3. $|xy| \le P \Rightarrow xy = a^m$
4. $x = a^l, y = a^{m - l}, z = a^{P - m}ba^Pb$
5. $xy^2z = a^{P + (m - l)}ba^Pb$
6. $|y| \ge 1 \Rightarrow m \gt l \Rightarrow P + (m - l) \gt P$
7. $xy^2z \notin \mathbb{L}$

Следовательно язык не регулярный по отрицанию Леммы о разрастании

#### Задача 2

![alt text](images/12.png)

Для произвольного $P$:

Достаточно рассмотреть $\omega = a^Pb$ и по пред. пункту получим что язык не регулярен


#### Задача 3

![alt text](images/13.png)

Для произвольного $P$:

1. $\omega = a^Pb^{2P}a^P$
2. $\omega = xyz$
3. $|xy| \le P \Rightarrow xy = a^m$
4. $x = a^l, y = a^{m - l}, z = a^{P - m}ba^Pb$
5. $xy^2z = a^{P + (m - l)}b^{2P}a^P$
6. $|y| \ge 1 \Rightarrow m \gt l \Rightarrow P + (m - l) \gt P$
7. $xy^2z \notin \mathbb{L}$

Следовательно язык не регулярный по отрицанию Леммы о разрастании

#### Задача 4

![alt text](images/14.png)

Для произвольного $P$:

Достаточно рассмотреть $\omega = a^Pb^P$ и по пред. пункту получим что язык не регулярен

#### Задача 5

![alt text](images/15.png)

Заметим $L \cap L(a^*b^*) = \{a^nb^n| n \in \mathbb{N}\}$. Здесь $"(" = a;")" = b$. Заметим, что полученный язык не регулярен по Задаче 1, значит и исходный не регулярен, так как в противном случае в силу того, что регулярные языки удовретворяют теоретико-множественным операциям, полученный был бы регулярен. 

####  Задача 6

![alt text](images/16.png)

Для произвольного $N$:

1. $\omega = a^{P_N}$
2. $\omega = xyz$
3. $|xy| \le N \Rightarrow xy = a^m$
4. $x = a^l, y = a^{m - l}, z = a^{P_N - m}$
5. $xy^{P_N}z = a^{P_N + P_N(m - l)}$
6. $|y| \ge 1 \Rightarrow m \gt l \Rightarrow P_N(m - l + 1) \notin \mathbb{P}$
7. $xy^{P_N(m - l + 1)}z \notin \mathbb{L}$

Следовательно язык не регулярный по отрицанию Леммы о разрастании

#### Задача 7

![alt text](images/17.png)

Заметим, что дополнение регулярного языка - регулярный язык $\Rightarrow$ дополнение нерегулярного нерегулярно $\Rightarrow$ т.к. мы имеем дополнение языка из задачи 6,то язык нерегулярный

#### Задача 8

![alt text](images/18.png)

Для произвольного $N$:

1. $\omega = a^{N^2}$
2. $\omega = xyz$
3. $|xy| \le N \Rightarrow xy = a^m$
4. $x = a^l, y = a^{m - l}, z = a^{N^2 - m}$
5. $xy^{2}z = a^{N^2 + (m - l)}$
6. $|y| \lt N \Rightarrow m - l < N  \Rightarrow N^2 + (m-l) \lt N^2 + N \lt (N + 1)^2 $
7. $xy^{2}z \notin \mathbb{L}$

Следовательно язык не регулярный по отрицанию Леммы о разрастании

#### Задача 9

![alt text](images/19.png)

Предположим, что язык ($L$) регулярен, тогда $L \cap L(ab^*c^*) = \{ab^nc^n| n \in \mathbb{N}\}$ - регулярен

Для произвольного $P$:

1. $\omega = ab^Pc^P$
2. $\omega = xyz$
3. $|xy| \le P \Rightarrow xy = ab^m$

1 случай: 
- $x = ab^k, y = b^{m - k}$
- $xy^2z = ab^{P + (m- k)}c^P$
- $(m - k) \gt 0 \Rightarrow xy^2z \notin L$
2 случай: 
- $x = \empty, y = ab^{m - k}$
- $xy^2z = ab^{m- k}ab^Pc^P$
- $xy^2z \notin L$ (т.к. две буквы $a$)

Следовательно язык не регулярный по отрицанию Леммы о разрастании - Противорчие

#### Задача 10

![alt text](images/20.png)


Для произвольного $P$:

1. $\omega = a^Pb^Pc$
2. $\omega = xyz$
3. $|xy| \le P \Rightarrow xy = a^m$
4. $x = a^l, y = a^{m - l}, z = a^{P - m}b^Pc$
5. $xy^2z = a^{P + (m - l)}b^Pc$
6. $|y| \ge 1 \Rightarrow m \gt l \Rightarrow P + (m - l) \gt P$
7. $xy^2z \notin \mathbb{L}$

Следовательно язык не регулярный по отрицанию Леммы о разрастании

### Нетипичные задачи

#### Задача 1

![alt text](images/21.png)

Возможны два варианта:

1. Таких p бесконечно много, тогда язык описывается как $L(a*)$
2. Таких p конечно, тогда существует максимальное $P \Rightarrow$ язык описывается автоматом с $P$ состояниями

В любом случае язык является регулярным 

#### Задача 3

![alt text](images/22.png)

#### (a) 
 
Пусть $\omega \in L(r(s + t))$, тогда $\exist x, y,\quad xy = \omega , x \in L(r)$, тогда $y \in L(s) | y \in L(t)$, что означает принадлежность правому языку, обратно аналогично

#### (b)

Пусть $r = a, s = b, t = c$, тогда $\omega = a \in L(r^*(s + t)^*)\quad \And \quad \omega \notin L((rs + rt)^*)$

#### (c)

$\forall n > 0 \quad 0^n = 0, \, \textbf{при} \quad n = 0, 0^0 = 1$

#### (d)

Достаточно заметить $(1 + r)^n = r^k, k <= n$

#### (e)

Пусть $r = a, s = b$, тогда $ab \in L((r + s)^*) \And ab \notin L(r^* + s^*)$

#### (f)

Достаточно заметить, что обе части представляют собой произвольные последовательности из $r \And s$

#### Задача 4

![alt text](images/23.png)

Если начать раскручивать рекурренту, то получится:

$X = Xf^n + gf^{n-1} + \cdots + gf + g$

По индукции тривиально получим $X = gf^*$, так как все слагаемые такого вида встретятся.

