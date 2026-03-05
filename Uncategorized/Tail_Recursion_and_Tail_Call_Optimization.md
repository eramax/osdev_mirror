---
title: "Tail Recursion and Tail Call Optimization"
date: "17 February 2025, at 22:41."
---

## What is a tail call?

Informally, a tail call is when a function calls another function, then returns immediately. In assembly, it's when a `CALL` and a `RET` instruction are found right next to each other. For example, in the following code:

```yaml
myFunction:
    CALL foo
    CALL bar
    RET
```

`CALL bar` is a tail call, but `CALL foo` is not.

It's important that there is no operation between `CALL bar` and `RET`. Consider the following example:

```asm
int foo(x){
  return bar(x) * 2;
}
```

Even though this looks like a tail call, the caller has to modify the return value after the `CALL` operation. As such, it's not actually a tail call. In assembly:

```
    CALL bar
    SHL EAX, 1
    RET
```

However the following is a tail call:

```asm
int foo(x){
  return bar(x * 2);
}
```

In assembly:

```
    SHL EAX, 1
    CALL bar
    RET
```markdown
As you can see, there is no operation between `CALL` and `RET` this time.

## Optimizing a tail call

A tail call can be optimized by simply replacing `CALL` and `RET` with `JMP`. So looking at this example, one more time:

```asm
int foo(x){
  return bar(x * 2);
}
```

In assembly, no tail call optimization:

```
    SHL EAX, 1
    CALL bar
    RET
```

In assembly, with tail call optimization:

```
    SHL EAX, 1
    JMP bar
```

This has a minor speed up as you no longer have to save and restore the instruction pointer. The callee (in this case, `bar`) will return all the way back to the caller of this function.

It doesn't have much of an impact on a function like this, but it can have immense impact on recursive calls. A recursive call that takes 1000 recursions will have to save and restore the instruction pointer 1001 times without tail call optimization, but only once with it.

## Epilogues and Prologues

In the above examples, it is assumed that functions don't have a prologue or epilogue which is highly impractical. As such a proper implementation of tail call optimization is a lot trickier than shown here. This is only a rudimentary example.

Retrieved from "<https://wiki.osdev.org/index.php?title=Tail_Recursion_and_Tail_Call_Optimization&oldid=29412>"
