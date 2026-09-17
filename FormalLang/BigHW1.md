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

 ```

#### Задача 5
 ![alt text](images/9.png)


#### Задача 6
![alt text](images/10.png)

qABC, где A $\in$ {E, O} - четность текущей позиции; B $\in$ {0,1} - четность букв $a$ на нечетных местах; C $\in$ {0, 1} - четность букв $b$ на четных местах;