---
title: "Creating A Shell"
date: "12 July 2016, at 08:20."
---

|  |  |
| --- | --- |
| [This page is under construction!](Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

Please note that the contents of this article may not be applicable to all operating system designs, and is modeled predominantly after the shells found on Windows and UNIX systems. All code in this article is based around a typical userspace API, using common or understandable names for the API functions.

## Contents

* [1 What is a shell?](Creating_A_Shell.md)
* [2 Outline of shell](Creating_A_Shell.md)
* [3 Implementation](Creating_A_Shell.md)
* [4 TODO](Creating_A_Shell.md)
* [5 External Links](Creating_A_Shell.md)

# What is a shell?

A shell is a userspace application that provides a simple interface to an operating system kernel. The simplest shell performs the following tasks:

1. Execute other userspace binaries
2. Provide input data for the binaries executed
3. Provide a means for the executing binaries to output data

A shell may also offer other features depending on the operating system targeted, such as a means to set and use environment variables if such a concept exists in the kernel. The way that a shell is designed depends heavily on the operating system targeted, for example if the operating system has the concept of a "working directory" then the shell may want to maintain its own working directory which will become the working directory of any binaries executed (and provide commands to change the working directory, which may be a built-in command - a command handled by the shell itself, rather than an external binary - such as the `cd` command in the BASH shell).

Depending on the design of the kernel, the shell may provide input and output facilities through the "standard input" and "standard output" streams provided by the kernel to each executing binary. In this case, the shell will typically offer some form of output redirection, whereby input may be read from a file and output may be written to a file or passed as input to a second binary; unredirected input will typically be read from the shell's own "standard input" stream and unredirected output will typically be written to the shell's own "standard output" stream.

As a shell is a form of user interface, it will typically read input from the user (which may, as aforementioned, occur through its "standard input" stream) and display output to the user. It's important, however, to get the distinction between the physical hardware used to interact with the user and the shell's interface with the user. For example, the user may be working at a physical keyboard and monitor attached to the computer, or they may be connected over a network, or they may be using a serial console. A versatile shell should be able to work in all of these situations, reading input and sending output through whatever device the user is using (of course, this may not be possible in all operating systems, unless a concept analogous to the UNIX "standard input" and "standard output" is present in the kernel, or the kernel provides some other way of abstracting input devices or emulating one input device as another).

Typically, thus, a simple shell will do the following for each binary executed:

1. Read a command from the user, which becomes the name of the binary to execute plus any command-line arguments (if applicable)
2. Tell the kernel to execute the binary
3. Read input from the user and send it to the binary
4. Read output from the binary and send it to the user
5. Repeat steps 3 and 4 until the binary terminates

In order to do this, the shell will require the following:

1. A kernel with an API call for executing a binary
2. A way to get input from the user (typically, this requires a keyboard driver for the kernel and an API call for reading from the keyboard - may take the form of "standard input")
3. A way to send output to the user (typically, this requires a video driver for the kernel and an API call for printing text to the screen - may take the form of "standard output")

It's probably also desirable for the user to be able to edit their commands without having to type them all over again, so a set of string editing functions (ala GNU readline) are also preferable.

# Outline of shell

Based on the explanations above, here is the main function for a simple shell:

```
void main(int argc, char* argv[]) // edit as appropriate for your kernel
{
    while (true) // you may want to provide a built-in "exit" command
    {
        char* command;
        int proc;
standard I/O streams
        output_prompt();               // display a prompt
        command = input_line();        // get a line of input, which will become the command to execute
        proc = process_start(command); // start a process from the command
        free(command);

        while (process_executing(proc))
        {
            if (input_line_waiting())
            {
                char* line;
                line = input_line();                 // read input from user
                process_send_input_line(proc, line); // send input to process
                free(line);
            }
            if (process_output_line_waiting(proc))
            {
                char* output;
                output = process_get_output_line(proc); // get output from process
                output_line(output);                    // write output to user
                free(output);
            }
        }
    }
}
```

# Implementation

The implementation of the functions referred to in the above code snippet depends heavily on the design of your operating system, but here are some typical examples:

```
static void output_prompt()
{
    output_line(">");
}

static void output_line(char* line)
{
    printf("%s\n", line);
}

static int input_line_waiting()
{
    // TODO: perhaps someone more familiar with the C library could write a better example?
}

static char* input_line()
{
    // TODO: perhaps someone more familiar with the C library could write a better example?
    // TODO: this function will allocate a char buffer containing the line read
}

static int process_start(char* command)
{
    exec(command);
    // TODO: needs to return an int identifying this process
}

static int process_executing(int proc)
{
    // TODO: what would be a good example here?
}

static void process_send_input_line(int proc, char* line)
{
    // TODO: what would be a good example here?
}

static int process_output_line_waiting(int proc)
{
    // TODO: what would be a good example here?
}

static char* process_get_output_line(int proc)
{
    // TODO: what would be a good example here?
    // TODO: this function will allocate a char buffer containing the line read
}
```

# TODO

* Where to include string editing functions?
* How to implement working directory, I/O redirection/piping, etc.?

# External Links

* <http://stephen-brennan.com/2015/01/16/write-a-shell-in-c/>

Retrieved from "<https://wiki.osdev.org/index.php?title=Creating_A_Shell&oldid=19431>"
