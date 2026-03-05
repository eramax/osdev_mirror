#!/usr/bin/env python3
"""
Fix markdown code blocks by detecting and adding language identifiers.
Adds syntax highlighting support for GitHub.
"""

import os
import re


# Language detection patterns
LANGUAGE_PATTERNS = [
    # Assembly languages
    (r'^\s*\.(section|text|data|bss|rodata|globl|global|extern|align|equ|dd|resb|db|dw|dq)', 'asm'),
    (r'^\s*(mov|push|pop|call|ret|jmp|je|jne|jz|jnz|lea|add|sub|mul|div|and|or|xor|not|neg|cmp|test|shl|shr|sal|sar|rol|ror|loop|inc|dec|nop|int|cli|sti|hlt|lds|les|lidt|lgdt|lldt|ltr|clts|smsw|lmsw|invd|wbinvd|xchg|bswap|cpuid|rdmsr|wrmsr|rdtsc|rdpmc|invlpg|lar|lsl|verr|verw|sgdt|sidt|sldt|str|smsw|clts|lldt|ltr|clts|arpl|lar|lsl|verr|verw)', 'asm'),
    (r'^\s*(mrs|msr|ldr|str|mov|add|sub|and|or|eor|cmp|b|bl|bx|blx|beq|bne|bcs|bcc|bmi|bpl|bvs|bvc|bhi|bls|bge|blt|bgt|ble|cbz|cbnz|tbz|tbnz|ldrb|ldrh|ldrw|ldrd|strb|strh|strw|strd|ldm|stm|push|pop|nop|wfe|wfi|dsb|dmb|isb)', 'asm'),  # ARM/AArch64
    (r'^\s*(\.section\s+\.boot|_start:|kern_main)', 'asm'),
    
    # Linker scripts
    (r'^\s*SECTIONS\s*\{', 'ld'),
    (r'^\s*\.(text|data|bss|rodata)\s*:', 'ld'),
    (r'^\s*KEEP\s*\(', 'ld'),
    (r'^\s*ENTRY\s*\(', 'ld'),
    (r'^\s*(PHDRS|MEMORY)\s*\{', 'ld'),
    
    # C/C++
    (r'#include\s*[<"]', 'cpp'),
    (r'^\s*(int|void|char|short|long|unsigned|signed|float|double|struct|union|enum|typedef|extern|static|register|volatile|const|inline)\b', 'cpp'),
    (r'^\s*(if|else|for|while|do|switch|case|break|continue|return|goto|default)\b', 'cpp'),
    (r'^\s*(class|namespace|template|typename|virtual|override|final|public|private|protected|friend|using)\b', 'cpp'),
    (r'^\s*(bool|true|false|nullptr)\b', 'cpp'),
    (r'//', 'cpp'),
    (r'/\*', 'cpp'),
    (r'\*/', 'cpp'),
    
    # Rust
    (r'^\s*(fn|let|mut|const|static|struct|enum|impl|trait|mod|pub|use|extern|crate|self|Self|as|where|for|in|loop|while|if|else|match|return|break|continue|yield|async|await|dyn)\b', 'rust'),
    (r'^\s*#!?\[', 'rust'),
    (r'->\s*\w+', 'rust'),
    (r'=>', 'rust'),
    
    # Python
    (r'^\s*(def|class|import|from|as|with|try|except|finally|raise|assert|yield|lambda|async|await|pass|break|continue|return|if|elif|else|for|while|in|is|and|or|not|global|nonlocal)\b', 'python'),
    (r'^\s*@[\w.]+', 'python'),
    (r'^\s*print\s*\(', 'python'),
    
    # JavaScript/TypeScript
    (r'^\s*(var|let|const|function|class|import|export|from|as|async|await|yield|return|if|else|for|while|do|switch|case|break|continue|try|catch|finally|throw|new|this|typeof|instanceof|in|of)\b', 'javascript'),
    (r'=>', 'javascript'),
    (r'^\s*console\.', 'javascript'),
    
    # Java
    (r'^\s*(public|private|protected|class|interface|extends|implements|import|package|void|int|boolean|char|byte|short|long|float|double|static|final|abstract|native|synchronized|volatile|transient|strictfp|throws|throw|try|catch|finally|return|if|else|for|while|do|switch|case|break|continue|new|this|super|instanceof)\b', 'java'),
    
    # C#
    (r'^\s*(public|private|protected|internal|protected\s+internal|class|struct|interface|enum|delegate|namespace|using|static|readonly|const|virtual|override|abstract|sealed|partial|async|await|yield|return|if|else|for|foreach|while|do|switch|case|break|continue|try|catch|finally|throw|new|this|base|typeof|sizeof|nameof)\b', 'csharp'),
    
    # Go
    (r'^\s*(package|import|func|type|struct|interface|map|chan|go|defer|select|case|break|continue|return|if|else|for|range|switch|fallthrough|var|const|iota|nil|true|false|make|new|len|cap|close|panic|recover|print|println)\b', 'go'),
    
    # Bash/Shell
    (r'^\s*#!/bin/(ba)?sh', 'bash'),
    (r'^\s*\$\s*', 'bash'),
    (r'^\s*(if|then|else|elif|fi|for|do|done|while|until|case|esac|in|function|return|exit|export|source|\.|set|unset|readonly|local|declare|typeset|echo|printf|read|test|\[)\b', 'bash'),
    
    # Makefile
    (r'^[A-Za-z_][A-Za-z0-9_]*\s*:\s*[^=]', 'makefile'),
    (r'^\s*\$[\(\{]', 'makefile'),
    (r'^\t+', 'makefile'),  # Tab-indented recipe lines
    
    # HTML
    (r'^\s*<!DOCTYPE\s+html', 'html'),
    (r'^\s*<html', 'html'),
    (r'^\s*<head', 'html'),
    (r'^\s*<body', 'html'),
    (r'^\s*<div', 'html'),
    (r'^\s*</', 'html'),
    
    # CSS
    (r'^\s*[.#]?[\w-]+\s*\{', 'css'),
    (r'^\s*(color|background|margin|padding|border|font|display|position|width|height)\s*:', 'css'),
    
    # JSON
    (r'^\s*\{', 'json'),
    (r'^\s*\[', 'json'),
    (r'"\s*:\s*"', 'json'),
    
    # XML
    (r'^\s*<\?xml', 'xml'),
    (r'^\s*<[A-Za-z][\w:.-]*\s*>', 'xml'),
    (r'^\s*</[A-Za-z][\w:.-]*>', 'xml'),
    
    # SQL
    (r'^\s*(SELECT|INSERT|UPDATE|DELETE|CREATE|DROP|ALTER|TRUNCATE|GRANT|REVOKE|COMMIT|ROLLBACK|SAVEPOINT|SET|SHOW|DESCRIBE|EXPLAIN|USE|DATABASE|TABLE|INDEX|VIEW|TRIGGER|PROCEDURE|FUNCTION|SCHEMA)\b', 'sql', re.IGNORECASE),
    
    # YAML
    (r'^\s*[\w-]+\s*:\s*[^:]*$', 'yaml'),
    (r'^\s*-\s+', 'yaml'),
    
    # Markdown
    (r'^#+\s+', 'markdown'),
    (r'^\s*\*\s+', 'markdown'),
    (r'^\s*-\s+', 'markdown'),
    
    # Diff
    (r'^---\s+', 'diff'),
    (r'^\+\+\+\s+', 'diff'),
    (r'^@@\s+', 'diff'),
    
    # PowerShell
    (r'^\s*\$', 'powershell'),
    (r'^\s*(Get-|Set-|New-|Remove-|Write-|Read-|Invoke-|Import-|Export-|Select-|Where-|Sort-|Group-|Measure-|Format-|Out-|Clear-|Copy-|Move-|Rename-|Test-|Trace-|Watch-|Add-|Update-|Connect-|Disconnect-|Enter-|Exit-|Request-|Send-|Receive-|Start-|Stop-|Suspend-|Resume-|Restart-|Reset-|Initialize-|Install-|Uninstall-|Enable-|Disable-|Allow-|Deny-|Approve-|Decline-|Confirm-|Deny-)', 'powershell'),
    
    # Ruby
    (r'^\s*(def|class|module|include|extend|require|load|yield|return|if|elsif|else|end|unless|case|when|while|until|for|in|rescue|ensure|begin|retry|redo|break|next|super|self|nil|true|false|and|or|not|alias|defined\?|freeze|freeze|private|protected|public|attr_accessor|attr_reader|attr_writer)\b', 'ruby'),
    
    # PHP
    (r'<\?php', 'php'),
    (r'\?>', 'php'),
    (r'^\s*\$\w+\s*=', 'php'),
    (r'^\s*(echo|print|var_dump|print_r|isset|empty|unset|include|require|include_once|require_once|function|class|interface|trait|namespace|use|extends|implements|abstract|final|static|public|private|protected|const|define)\b', 'php'),
    
    # Lua
    (r'^\s*(function|local|end|if|then|else|elseif|until|while|for|in|do|return|break|repeat|not|and|or|nil|true|false|goto)\b', 'lua'),
    
    # Swift
    (r'^\s*(import|func|class|struct|enum|protocol|extension|let|var|if|else|guard|for|while|repeat|switch|case|where|in|return|break|continue|fallthrough|try|catch|throw|rethrows|defer|async|await|public|private|internal|fileprivate|open|static|final|override|weak|unowned|lazy|mutating|nonmutating|convenience|required|indirect|associatedtype|typealias|init|deinit|subscript|willSet|didSet|get|set|didSet)\b', 'swift'),
    
    # Kotlin
    (r'^\s*(package|import|class|interface|object|companion|data|sealed|enum|fun|val|var|constructor|init|abstract|final|open|override|lateinit|lazy|inline|infix|operator|tailrec|suspend|external|annotation|inner|nested|public|private|protected|internal|if|else|when|for|while|do|try|catch|finally|throw|return|break|continue|as|is|in|to|rangeTo|until|downTo|step|and|or|not|xor|inv|shl|shr|ushr|plus|minus|times|div|rem|mod|eq|neq|lt|gt|lte|gte|inc|dec|plusAssign|minusAssign|timesAssign|divAssign|modAssign|null|true|false|this|super|Nothing|Any|Unit|String|Int|Long|Double|Float|Char|Boolean|Short|Byte|Array|List|Map|Set|Collection|Iterable|Sequence|Comparable|CharSequence|Number|Enum|Annotation|Throwable|Exception|RuntimeException|Error|AssertionError|NullPointerException|IllegalArgumentException|IllegalStateException|IndexOutOfBoundsException|UnsupportedOperationException|ClassCastException|ArithmeticException|ArrayIndexOutOfBoundsException|StringIndexOutOfBoundsException|NegativeArraySizeException|NumberFormatException|DateTimeException|IOException|FileNotFoundException|EOFException|InterruptedException|IllegalMonitorStateException|SecurityException|UnsupportedCharsetException|BufferOverflowException|BufferUnderflowException|ReadOnlyBufferException|MappedByteBuffer|CharBuffer|ByteBuffer|DoubleBuffer|FloatBuffer|IntBuffer|LongBuffer|ShortBuffer|BitSet|Calendar|TimeZone|Locale|Currency|Date|Time|Timestamp|SimpleDateFormat|DateFormat|DateFormatSymbols|DateFormatProvider|DateFormatProvider|DateFormatProvider)\b', 'kotlin'),
    
    # Scala
    (r'^\s*(package|import|object|class|trait|case|def|val|var|type|extends|with|override|abstract|final|sealed|implicit|lazy|private|protected|public|if|else|match|case|for|while|do|try|catch|finally|throw|return|yield|new|this|super|null|true|false|and|or|not|is|as|instanceof|typeof)\b', 'scala'),
    
    # Haskell
    (r'^\s*(module|import|data|newtype|type|class|instance|deriving|let|in|where|if|then|else|case|of|do|let|in|where|forall|exists|foreign|export|default|hiding|qualified|as|safe|unsafe|interruptible|family|role|pattern|viewpattern|mdo|rec|proc|arrow|mdo|rec|proc|arrow)\b', 'haskell'),
    
    # Erlang
    (r'^\s*-(module|export|import|include|include_lib|define|undef|ifdef|ifndef|else|endif|if|elif|endif)\b', 'erlang'),
    (r'^\s*[a-z][a-zA-Z0-9_]*\s*\(', 'erlang'),
    
    # Elixir
    (r'^\s*(def|defp|defmacro|defmacrop|defdelegate|defguard|defguardp|defmodule|defprotocol|defimpl|defstruct|deftype|deftypep|defexception|defoverridable|use|import|require|alias|with|case|cond|if|unless|try|catch|throw|rescue|after|receive|send|spawn|spawn_link|spawn_monitor|Task|Agent|GenServer|GenEvent|GenStateMachine|Supervisor|Application|Mix|IO|File|Path|System|Enum|Stream|List|Map|Set|Tuple|Atom|Integer|Float|String|Regex|Date|Time|NaiveDateTime|DateTime|Calendar|TimeZone|Keyword|Range|MapSet|URI|Version|Access|Collectable|Enumerable|Inspect|List.Chars|String.Chars|Protocol|Macro|Module|Code|Compiler|Debug|ExUnit|ExUnit\.Case|ExUnit\.Callbacks|ExUnit\.Runner|ExUnit\.Server|ExUnit\.Formatter|ExUnit\.Reporter|ExUnit\.CLI|ExUnit\.Exceptions|ExUnit\.Assertions|ExUnit\.Capture|ExUnit\.Test|ExUnit\.Suite|ExUnit\.Config|ExUnit\.Runner\.Server|ExUnit\.Runner\.Supervisor|ExUnit\.Runner\.Worker|ExUnit\.Runner\.Task|ExUnit\.Runner\.Agent|ExUnit\.Runner\.GenServer|ExUnit\.Runner\.GenEvent|ExUnit\.Runner\.GenStateMachine|ExUnit\.Runner\.Supervisor\.Supervisor|ExUnit\.Runner\.Worker\.Worker|ExUnit\.Runner\.Task\.Task|ExUnit\.Runner\.Agent\.Agent|ExUnit\.Runner\.GenServer\.GenServer|ExUnit\.Runner\.GenEvent\.GenEvent|ExUnit\.Runner\.GenStateMachine\.GenStateMachine)\b', 'elixir'),
    
    # Clojure
    (r'^\s*\([\w-]+\s+', 'clojure'),
    (r'^\s*(def|defn|defmacro|defmulti|defmethod|defprotocol|defrecord|deftype|definterface|deftype|defstruct|defonce|declare|import|use|require|refer|load|ns|let|letfn|do|if|when|unless|case|cond|condp|for|doseq|dotimes|while|try|catch|finally|throw|recur|fn|loop|binding|with-open|locking|time|assert|eval|compile|macroexpand|macroexpand-1|resolve|symbol|keyword|str|name|namespace|identical|identical\?|instance\?|isa\?|type|class|supers|bases|ancestors|descendants|derive|parents|children|siblings|make-hierarchy|is-a?|isa|derive|parents|children|siblings|make-hierarchy|is-a\?|underive|subvec|rsubseq|subseq|rseq|seq|first|rest|next|nth|nthnext|take|drop|take-nth|take-while|drop-while|repeat|repeatedly|iterate|range|cycle|interleave|interpose|map|mapcat|filter|remove|keep|keep-indexed|map-indexed|distinct|frequencies|group-by|partition|partition-all|partition-by|shuffle|random-sample|butlast|cons|conj|concat|lazy-cat|mapv|filterv|reduce|reductions|reduced|reduced\?|completing|ensure-reduced|unreduced|run!|some|some\?|every\?|every-pred|not-any\?|not-every\?|comp|complement|partial|juxt|memoize|trampoline|constantly|identity|comparator|compare|sort|sort-by|sorter|sorted-map|sorted-map-by|sorted-set|sorted-set-by|array-map|hash-map|hash-set|set|set\?|map\?|vector\?|list\?|seq\?|coll\?|sequential\?|associative\?|reversible\?|sorted\?|counted\?|empty\?|not-empty|count|empty|into|conj|cons|concat|distinct|reverse|cycle|repeat|repeatedly|iterate|range|take|drop|take-nth|take-while|drop-while|split-at|split-with|filter|remove|keep|keep-indexed|map-indexed|interpose|interleave|shuffle|random-sample|butlast|last|nth|nthrest|next|fnext|nnext|first|rest|ff|fr|nf|nr|fff|ffr|fnf|fnr|frf|frr|nff|nfr|nnf|nnr|nrf|nrr|rff|rfr|rnf|rnr|rrf|rrr|rrrf|rrrr|reduce|reductions|reduced|reduced\?|completing|ensure-reduced|unreduced|run!|some|some\?|every\?|every-pred|not-any\?|not-every\?|comp|complement|partial|juxt|memoize|trampoline|constantly|identity|comparator|compare|sort|sort-by|sorter|sorted-map|sorted-map-by|sorted-set|sorted-set-by|array-map|hash-map|hash-set|set|set\?|map\?|vector\?|list\?|seq\?|coll\?|sequential\?|associative\?|reversible\?|sorted\?|counted\?|empty\?|not-empty|count|empty|into)\b', 'clojure'),
    
    # R
    (r'^\s*(if|else|for|while|repeat|function|return|break|next|in|TRUE|FALSE|NULL|NA|NaN|Inf|library|require|source|setwd|getwd|list|vector|matrix|data\.frame|factor|array|table|data\.table|tibble|ggplot|plot|hist|boxplot|barplot|pie|lines|points|text|mtext|axis|legend|title|par|layout|split\.screen|close\.screen|screen|locator|grconvertX|grconvertY|dev\.cur|dev\.list|dev\.new|dev\.off|dev\.print|dev\.set|dev\.size|png|jpeg|bmp|tiff|svg|pdf|postscript|cairo_pdf|cairo_ps|pictex|win\.metafile|quartz|x11|X11|windows|win\.graph|win\.print|bitmap)\b', 'r'),
    
    # MATLAB
    (r'^\s*(function|end|if|elseif|else|for|while|parfor|switch|case|otherwise|try|catch|break|continue|return|pause|keyboard|global|persistent|spmd|parfor|classdef|properties|methods|events|enumeration|arguments|superclass|handle|mlcpy|mlarg|mlret|mlthis|mlvarargin|mlvarargout|varargin|varargout|nargin|nargout| narginchk|nargoutchk|error|warning|assert|isequal|isempty|isscalar|isvector|ismatrix|isrow|iscolumn|issquare|islogical|isnumeric|ischar|isstring|iscell|isstruct|isfield|isobject|isjava|isfloat|isinteger|isreal|iscomplex|isfinite|isinf|isnan|isnat|ismissing|ispresent|all|any|exist|which|whos|who|clear|clc|clf|close|figure|gcf|gca|gco|cla|grid|hold|box|axis|xlabel|ylabel|zlabel|title|subtitle|legend|colorbar|caxis|clabel|contour|contour3|contourc|contourf|contourslice|fcontour|ezcontour|ezcontourf|ezmesh|ezmeshc|ezplot|ezplot3|ezpolar|ezsurf|ezsurfc|fimplicit|fimplicit3|fmesh|fsurf|mesh|meshc|meshz|surfc|surfl|surf2patch|patch|area|bar|bar3|bar3h|barh|compass|errorbar|feather|fill|fill3|histogram|histogram2|hist3|line|lines|loglog|pareto|plot|plot3|plotmatrix|plotyy|polar|polarplot|polarplot3|quiver|quiver3|ribbon|rose|scatter|scatter3|semilogx|semilogy|stairs|stem|stem3|surfnorm|wordcloud|wordcloud2|wordcloud3|wordcloud4|wordcloud5|wordcloud6|wordcloud7|wordcloud8|wordcloud9|wordcloud10)\b', 'matlab'),
    
    # Fortran
    (r'^\s*(program|end|if|then|else|elseif|endif|do|while|enddo|for|endfor|subroutine|function|end subroutine|end function|call|return|implicit|integer|real|double|precision|complex|logical|character|dimension|parameter|common|block|data|include|format|write|read|print|open|close|rewind|backspace|endfile|inquire|save|static|external|intrinsic|optional|intent|module|use|only|contains|private|public|type|end type|select|case|end select|where|elsewhere|end where|forall|end forall|associate|end associate|select type|end select|class|end class|procedure|generic|sequence|namelist|pointer|target|allocatable|allocate|deallocate|nullify|assigned|associated|present|lbound|ubound|shape|size|rank|kind|len|trim|adjustl|adjustr|index|scan|verify|repeat|insert|remove|replace|merge|pack|unpack|reshape|transpose|matmul|dot_product|norm2|sum|product|maxval|minval|maxloc|minloc|count|any|all|cshift|eoshift|spread|gather|scatter|co_sum|co_min|co_max|co_reduce|co_broadcast|sync all|sync images|sync memory|lock|unlock|atomic define|atomic ref|atomic cas|atomic add|atomic and|atomic or|atomic xor|critical|end critical|team|change team|end team|sync team|co_sum|co_min|co_max|co_reduce|co_broadcast|sync all|sync images|sync memory|lock|unlock|atomic define|atomic ref|atomic cas|atomic add|atomic and|atomic or|atomic xor|critical|end critical)\b', 'fortran'),
    
    # Ada
    (r'^\s*(package|procedure|function|generic|type|subtype|is|begin|end|with|use|all|renames|new|separate|body|task|protected|entry|accept|select|or|elsif|then|else|case|when|for|loop|while|declare|pragma|exception|raise|others|goto|return|exit|next|if|and|or|xor|not|in|mod|rem|abs|not|null|record|access|constant|variable|out|in|in out)\b', 'ada'),
    
    # Pascal
    (r'^\s*(program|unit|uses|interface|implementation|initialization|finalization|begin|end|var|const|type|label|resourcestring|threadvar|library|package|exports|function|procedure|constructor|destructor|property|class|object|record|set|array|file|pointer|string|integer|char|boolean|byte|word|dword|qword|single|double|extended|comp|currency|variant|olevariant|shortint|smallint|longint|int64|bytebool|wordbool|longbool|ansistring|shortstring|widestring|unicodestring|rawbytestring|utf8string|ansichar|widechar|unicodechar|byte|word|dword|qword|nativeint|nativeuint|ptrint|ptruint|smallint|longint|int64|single|double|extended|comp|currency|variant|olevariant|text|textfile|boolean|bytebool|wordbool|longbool|if|then|else|while|do|for|to|downto|case|of|repeat|until|break|continue|exit|abort|halt|goto|with|try|except|on|finally|raise|assert|inherited|override|virtual|dynamic|abstract|final|class|static|private|protected|public|published|automated|default|stored|read|write|index|nodefault|implements|contains|requires|exports|library|package|unit|uses|interface|implementation|initialization|finalization|begin|end)\b', 'pascal'),
    
    # Objective-C
    (r'@interface|@implementation|@end|@property|@synthesize|@dynamic|@optional|@required|@try|@catch|@finally|@throw|@autoreleasepool|@synchronized|@selector|@encode|@protocol|@class|import\s*<', 'objectivec'),
    
    # Verilog/VHDL
    (r'^\s*(module|endmodule|input|output|wire|reg|always|initial|begin|end|assign|posedge|negedge|posedge|negedge|if|else|case|endcase|default|for|while|repeat|forever|disable|fork|join|task|endtask|function|endfunction|generate|endgenerate|genvar|parameter|localparam|specify|endspecify|specparam|pulsestyle_onevent|pulsestyle_ondetect|noshowcancelled|showcancelled|posedge|negedge|posedge|negedge)\b', 'verilog'),
    (r'^\s*(library|use|entity|end entity|architecture|end architecture|component|end component|configuration|end configuration|package|end package|package body|end package body|context|end context|signal|variable|constant|file|type|subtype|alias|attribute|shared variable|group|template|function|end function|procedure|end procedure|process|end process|block|end block|generate|end generate|for|if|case|when|else|elsif|then|return|next|exit|assert|report|severity|note|warning|error|failure|wait|null|rising_edge|falling_edge|to_bit|to_bitvector|to_stdulogic|to_stdlogicvector|to_integer|to_unsigned|to_signed|std_logic|std_ulogic|std_logic_vector|std_ulogic_vector|unsigned|signed|integer|natural|positive|real|time|delay_length|boolean|bit|bit_vector|character|severity_level|note|warning|error|failure|line|text|side|width|input|output|inout|in|out|inout|buffer|linkage|impure|pure|impure|pure)\b', 'vhdl'),
    
    # Tcl
    (r'^\s*(proc|if|then|else|elseif|endif|for|foreach|while|switch|case|default|break|continue|return|exit|catch|throw|error|try|trap|finally|on|namespace|eval|expr|set|unset|incr|append|prepend|list|lappend|lindex|linsert|llength|lrange|lreplace|lsearch|lset|lsort|concat|join|lreverse|lrepeat|lmap|array|parray|puts|gets|flush|eof|fblocked|fconfigure|fcopy|file|fileevent|glob|open|close|read|seek|tell|truncate|cd|pwd|exec|auto_execok|auto_import|auto_load|auto_mkindex|auto_mkindex_old|auto_qualify|auto_reset|bgerror|history|info|interp|memory|package|pgk::create|pgk::index|pgk::load|pgk::mkIndex|pgk::scan|source|unknown|rename|uplevel|upvar|variable|global|noname|proc|return|catch|throw|error|try|trap|finally|on|namespace|eval|expr|set|unset|incr|append|prepend|list|lappend|lindex|linsert|llength|lrange|lreplace|lsearch|lset|lsort|concat|join|lreverse|lrepeat|lmap|array|parray|puts|gets|flush|eof|fblocked|fconfigure|fcopy|file|fileevent|glob|open|close|read|seek|tell|truncate|cd|pwd|exec|auto_execok|auto_import|auto_load|auto_mkindex|auto_mkindex_old|auto_qualify|auto_reset|bgerror|history|info|interp|memory|package|pgk::create|pgk::index|pgk::load|pgk::mkIndex|pgk::scan|source|unknown|rename|uplevel|upvar|variable|global)\b', 'tcl'),
    
    # Perl
    (r'^\s*(use|require|package|sub|my|our|local|local|state|given|when|default|if|unless|elsif|else|then|while|until|for|foreach|do|eval|BEGIN|END|CHECK|INIT|UNITCHECK|END|continue|break|goto|next|last|redo|return|exit|die|warn|croak|carp|confess|cluck|assert|print|printf|sprintf|say|readline|readpipe|quotemeta|chomp|chop|chr|ord|lc|uc|lcfirst|ucfirst|capitalize|length|index|rindex|substr|pack|unpack|vec|caller|dbmopen|dbmclose|exists|delete|each|keys|values|defined|undef|tie|untie|ref|bless|require|do|eval|evalbytes|quotemeta|use|no|local|my|our|state|given|when|default|if|unless|elsif|else|then|while|until|for|foreach|do|eval|BEGIN|END|CHECK|INIT|UNITCHECK|END|continue|break|goto|next|last|redo|return|exit|die|warn|croak|carp|confess|cluck|assert|print|printf|sprintf|say|readline|readpipe|quotemeta|chomp|chop|chr|ord|lc|uc|lcfirst|ucfirst|capitalize|length|index|rindex|substr|pack|unpack|vec|caller|dbmopen|dbmclose|exists|delete|each|keys|values|defined|undef|tie|untie|ref|bless)\b', 'perl'),
    
    # Dart
    (r'^\s*(import|library|export|part|part of|main|void|int|double|num|String|bool|dynamic|var|final|const|late|class|enum|mixin|extension|interface|abstract|implements|extends|with|in|on|as|is|is!|new|this|super|assert|try|on|catch|finally|rethrow|throw|async|await|yield|sync\*|async\*|if|else|switch|case|default|for|while|do|break|continue|return|yield|in|is|is!|as|assert|try|on|catch|finally|rethrow|throw|async|await|yield|sync\*|async\*|if|else|switch|case|default|for|while|do|break|continue|return|yield)\b', 'dart'),
    
    # Dockerfile
    (r'^\s*(FROM|RUN|CMD|LABEL|MAINTAINER|EXPOSE|ENV|ADD|COPY|ENTRYPOINT|VOLUME|USER|WORKDIR|ARG|ONBUILD|STOPSIGNAL|HEALTHCHECK|SHELL)\s+', 'dockerfile'),
    
    # CMake
    (r'^\s*(cmake_minimum_required|project|add_executable|add_library|add_subdirectory|target_link_libraries|target_include_directories|target_compile_definitions|target_compile_options|set|get|if|else|elseif|endif|foreach|endforeach|while|endwhile|function|endfunction|macro|endmacro|include|find_package|find_library|find_path|find_file|find_program|option|message|string|list|file|math|mark_as_advanced|unset|define_property|get_property|set_property|get_directory_property|set_directory_properties|get_filename_component|get_source_file_property|get_target_property|get_test_property|get_variable|cmake_policy|cmake_push_check_state|cmake_pop_check_state|check_c_compiler_flag|check_cxx_compiler_flag|check_c_source_compiles|check_cxx_source_compiles|check_c_source_runs|check_cxx_source_runs|check_include_file|check_include_file_cxx|check_library_exists|check_symbol_exists|check_type_size|check_struct_has_member|check_function_exists|check_prototype_exists|check_c_compiler_flag|check_cxx_compiler_flag|check_c_source_compiles|check_cxx_source_compiles|check_c_source_runs|check_cxx_source_runs|check_include_file|check_include_file_cxx|check_library_exists|check_symbol_exists|check_type_size|check_struct_has_member|check_function_exists|check_prototype_exists)\b', 'cmake'),
    
    # Nginx
    (r'^\s*(server|location|listen|root|index|proxy_pass|fastcgi_pass|uwsgi_pass|grpc_pass|proxy_set_header|fastcgi_param|uwsgi_param|grpc_set_header|ssl_certificate|ssl_certificate_key|ssl_protocols|ssl_ciphers|ssl_prefer_server_ciphers|ssl_session_cache|ssl_session_timeout|ssl_dhparam|ssl_ecdh_curve|ssl_session_tickets|ssl_stapling|ssl_stapling_verify|ssl_trusted_certificate|ssl_resolver|ssl_session_ticket_key|ssl_early_data|ssl_reject_handshake|ssl_conf_command|proxy_http_version|proxy_set_header|proxy_buffering|proxy_buffer_size|proxy_buffers|proxy_busy_buffers_size|proxy_temp_path|proxy_max_temp_file_size|proxy_temp_file_write_size|proxy_read_timeout|proxy_send_timeout|proxy_connect_timeout|proxy_send_lowat|proxy_headers_hash_bucket_size|proxy_headers_hash_max_size|proxy_hide_header|proxy_pass_header|proxy_pass_request_body|proxy_pass_request_headers|proxy_redirect|proxy_intercept_errors|proxy_next_upstream|proxy_next_upstream_tries|proxy_next_upstream_timeout|proxy_cache|proxy_cache_valid|proxy_cache_min_uses|proxy_cache_use_stale|proxy_cache_methods|proxy_cache_bypass|proxy_no_cache|proxy_cache_background_update|proxy_cache_lock|proxy_cache_lock_timeout|proxy_cache_lock_age|proxy_cache_revalidate|proxy_cache_convert_head|proxy_cache_purge|proxy_ignore_headers|proxy_ignore_client_abort|proxy_request_buffering|proxy_ssl|proxy_ssl_server_name|proxy_ssl_protocols|proxy_ssl_ciphers|proxy_ssl_verify|proxy_ssl_verify_depth|proxy_ssl_trusted_certificate|proxy_ssl_crl|proxy_ssl_certificate|proxy_ssl_certificate_key|proxy_ssl_password_file|proxy_ssl_session_reuse|proxy_ssl_name|proxy_ssl_conf_command|fastcgi_param|fastcgi_pass|fastcgi_index|fastcgi_buffers|fastcgi_buffer_size|fastcgi_busy_buffers_size|fastcgi_temp_path|fastcgi_max_temp_file_size|fastcgi_temp_file_write_size|fastcgi_read_timeout|fastcgi_send_timeout|fastcgi_connect_timeout|fastcgi_intercept_errors|fastcgi_next_upstream|fastcgi_next_upstream_tries|fastcgi_next_upstream_timeout|fastcgi_cache|fastcgi_cache_valid|fastcgi_cache_min_uses|fastcgi_cache_use_stale|fastcgi_cache_methods|fastcgi_cache_bypass|fastcgi_no_cache|fastcgi_cache_background_update|fastcgi_cache_lock|fastcgi_cache_lock_timeout|fastcgi_cache_lock_age|fastcgi_cache_revalidate|fastcgi_cache_convert_head|fastcgi_cache_purge|fastcgi_ignore_headers|fastcgi_ignore_client_abort|fastcgi_request_buffering|uwsgi_param|uwsgi_pass|uwsgi_modifier1|uwsgi_modifier2|uwsgi_ssl|uwsgi_ssl_server_name|uwsgi_ssl_protocols|uwsgi_ssl_ciphers|uwsgi_ssl_verify|uwsgi_ssl_verify_depth|uwsgi_ssl_trusted_certificate|uwsgi_ssl_crl|uwsgi_ssl_certificate|uwsgi_ssl_certificate_key|uwsgi_ssl_password_file|uwsgi_ssl_session_reuse|uwsgi_ssl_name|uwsgi_ssl_conf_command|grpc_pass|grpc_set_header|grpc_buffer_size|grpc_ssl|grpc_ssl_server_name|grpc_ssl_protocols|grpc_ssl_ciphers|grpc_ssl_verify|grpc_ssl_verify_depth|grpc_ssl_trusted_certificate|grpc_ssl_crl|grpc_ssl_certificate|grpc_ssl_certificate_key|grpc_ssl_password_file|grpc_ssl_session_reuse|grpc_ssl_name|grpc_ssl_conf_command|grpc_intercept_errors|grpc_next_upstream|grpc_next_upstream_tries|grpc_next_upstream_timeout|grpc_cache|grpc_cache_valid|grpc_cache_min_uses|grpc_cache_use_stale|grpc_cache_methods|grpc_cache_bypass|grpc_no_cache|grpc_cache_background_update|grpc_cache_lock|grpc_cache_lock_timeout|grpc_cache_lock_age|grpc_cache_revalidate|grpc_cache_convert_head|grpc_cache_purge|grpc_ignore_headers|grpc_ignore_client_abort|grpc_request_buffering)\b', 'nginx'),
    
    # Vim script
    (r'^\s*(function|endfunction|if|endif|else|elseif|while|endwhile|for|endfor|try|catch|finally|endtry|return|break|continue|echo|echom|echon|execute|let|unlet|call|set|setlocal|setglobal|map|nmap|vmap|imap|cmap|omap|tmap|nnoremap|vnoremap|inoremap|cnoremap|onoremap|tnoremap|noremap|autocmd|augroup|command|delcommand|clearautocmds|doautocmd|doautoall|filetype|syntax|colorscheme|highlight|source|runtimepath|packadd|packloadall|normal|feedkeys|cursor|winrestcmd|winsaveview|getpos|setpos|line|col|getline|setline|append|delete|search|match|substitute|substitute|confirm|input|inputdialog|inputsecret|browse|browsedir|getcwd|chdir|lcd|tcd|pwd|ls|buffers|files|args|argadd|argdelete|argedit|argglobal|arglocal|argu|argument|all|amake|make|grep|lgrep|grepadd|lgrepadd|grepfile|lgrepfile|vimgrep|lvimgrep|vimgrepadd|lvimgrepadd|cfile|cgetfile|caddfile|lcfile|lcgetfile|lcaddfile|cnext|cprevious|cfirst|clast|cc|copen|cclose|cwindow|lfile|lgetfile|laddfile|lnext|lprevious|lfirst|llast|ll|lopen|lclose|lwindow|tag|tselect|tjump|tags|ptag|ptselect|ptjump|ptnext|ptprevious|ptfirst|ptlast|tnext|tprevious|tfirst|tlast|pop|psearch|help|helptags|man|Man|terminal|term_start|term_sendkeys|term_wait|term_getjob|term_getsize|term_getstatus|term_gettitle|term_getcursor|term_getscrolled|term_scrolled|term_dumpdiff|term_dumpload|term_dumpwrite|term_chansize|term_wait|term_send|term_sendline|term_read|term_readline|term_close|term_kill|term_list|term_exists|term_setansicolors|term_setapi|term_settitle|term_setsize|term_setstatus|term_settype|term_setkill|term_setescape|term_setoptions|term_setcallback|term_setrestore|term_setsave|term_setwinbuf|term_setwinid|term_setwincfg|term_setwinpos|term_setwinsize|term_setwintype|term_setwinescape|term_setwinoptions|term_setwincallback|term_setwinrestore|term_setwinsave|term_setwinwinbuf|term_setwinwinid|term_setwinwincfg|term_setwinwinpos|term_setwinwinsize|term_setwinwintype|term_setwinwinescape|term_setwinwinoptions|term_setwinwincallback|term_setwinwinrestore|term_setwinwinsave)\b', 'vim'),
]


def detect_language(code_content):
    """Detect the programming language of a code block."""
    lines = code_content.strip().split('\n')
    if not lines:
        return None
    
    # Score each language based on matched patterns
    scores = {}
    for pattern, language, *flags in LANGUAGE_PATTERNS:
        regex_flags = flags[0] if flags else 0
        for line in lines[:10]:  # Check first 10 lines for efficiency
            if re.search(pattern, line, regex_flags):
                scores[language] = scores.get(language, 0) + 1
    
    if scores:
        # Return the language with the highest score
        return max(scores, key=scores.get)
    
    return None


def fix_code_blocks(directory):
    """Fix code blocks by adding language identifiers."""
    for root, _, files in os.walk(directory):
        for file in files:
            if not file.endswith('.md'):
                continue

            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
            except (UnicodeDecodeError, IOError) as e:
                print(f"Error reading {filepath}: {e}")
                continue

            # Pattern to match code blocks without language specifier
            # Matches ``` followed by optional whitespace and newline
            code_block_pattern = r'```\s*\n(.*?)```'
            
            def replacer(match):
                full_match = match.group(0)
                code_content = match.group(1)
                
                # Check if this code block already has a language specifier
                # by looking at the original match
                opening_backticks = full_match.split('\n')[0]
                if len(opening_backticks.strip('`')) > 0:
                    # Already has language specifier, return unchanged
                    return full_match
                
                # Detect language
                language = detect_language(code_content)
                
                if language:
                    return f'```{language}\n{code_content}```'
                else:
                    # No language detected, return unchanged
                    return full_match

            new_content = re.sub(code_block_pattern, replacer, content, flags=re.DOTALL)

            if new_content != content:
                try:
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    print(f"Fixed: {filepath}")
                except IOError as e:
                    print(f"Error writing {filepath}: {e}")


if __name__ == '__main__':
    fix_code_blocks('/media/emo/data1/projects/wiki.osdev.org/markdown_wiki_organized')
