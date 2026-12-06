# Devirtualized pseudocode — chain bdll_1803aaa16

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aaa16` |
| seed | `0xce37404fb4ce6db7` |
| insns_emulated | `920` |
| expected_insns | `828` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 822 |
| raw mem_writes | 1045 |
| stmts after lifting | 1867 |
| constant-only writes before fold | 1108 |
| constant-only writes after fold  | 1108 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 525 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2835)
    t2 = (v3196 - v2984)
    t3 = (v2839 - v3715)
    t4 = (v3717 - v3744)
    t5 = (v3759 + v3751)
    t6 = (v3744 + v3715)
    t7 = (v3773 + v3769)
    t8 = (v3804 ^ v3800)
    t9 = (v3806 * v3800)
   t10 = (v3817 >> 0x3c)
   t11 = (v3826 >> 0x20)
   t12 = (v3828 >> (zext<64>(extract<7:0>(v3819)) & 0x3f))
   t13 = (v3844 ^ v3842)
   t14 = (v3848 * v3842)
   t15 = (v3859 >> 0x3c)
   t16 = (v3868 >> 0x20)
   t17 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t18 = (v3835 ^ v3813)
   t19 = (v3884 * v3800)
   t20 = (v3877 ^ v3855)
   t21 = (v3895 * v3842)
   t22 = (v3891 ^ v3902)
   t23 = (v3913 + v3906)
   t24 = (v3925 ^ v3923)
   t25 = (v3927 * v3923)
   t26 = (v3938 >> 0x3c)
   t27 = (v3947 >> 0x20)
   t28 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t29 = (v3956 ^ v3934)
   t30 = (v3963 * v3923)
   t31 = (v3970 ^ v3902)
   t32 = (v3981 ^ v3974)
   t33 = (v3992 ^ v3990)
   t34 = (v3994 * v3990)
   t35 = (v4005 >> 0x3c)
   t36 = (v4014 >> 0x20)
   t37 = (v4016 >> (zext<64>(extract<7:0>(v4007)) & 0x3f))
   t38 = (v4023 ^ v4001)
   t39 = (v4030 * v3990)
   t40 = (v4037 ^ v3902)
   t41 = (v4048 ^ v4041)
   t42 = (v4050 | v3983)
   t43 = concat(0x0, ((v4069 == 1) ? 0x1 : 0x0))
   t44 = (v4075 ^ v4073)
   t45 = (v4077 * v4073)
   t46 = (v4088 >> 0x3c)
   t47 = (v4097 >> 0x20)
   t48 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
   t49 = (v4106 ^ v4084)
   t50 = (v4113 * v4073)
   t51 = (v4120 ^ v3902)
   t52 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4145)
   t54 = (v3915 * v4153)
   t55 = (v4375 - v4351)
   t56 = (v4563 - v4570)
   t57 = (v4586 + v4578)
   t58 = (v4828 - v4640)
   t59 = (v5063 - v4640)
   t60 = (v5123 + v5073)
   t61 = (v5303 - v5295)
   t62 = (v5513 - v4640)
   t63 = (v5547 + v5539)
   t64 = (v5295 + v2794)
   t65 = (v5573 + v5565)
   t66 = (v5619 - v5621)
   t67 = (v5643 - v5635)
   t68 = (v5429 - v5635)
   t69 = (v5844 - v5826)
   t70 = (v5846 - v5817)
   t71 = (v5862 + v5854)
   t72 = (v5935 + v5836)
   t73 = (v5836 - v5958)
   t74 = (v5974 - v5958)
   t75 = (v6156 - v6146)
   t76 = (v6158 - v6137)
   t77 = (v6182 + v6174)
   t78 = (v6192 + v6166)
   t79 = (v6392 - v6394)
   t80 = (v6408 * v6410)
   t81 = (v6416 + v6412)
   t82 = (v6438 + v6430)
   t83 = (v6460 - v6452)
   t84 = (v6554 + v6546)
   t85 = (v6585 + v6577)
   t86 = (v6792 * v6410)
   t87 = (v6806 + v6798)
   t88 = (v6828 + v6820)
   t89 = (v6794 + v2833)
   t90 = (v6898 + v6890)
   t91 = (v6900 + v5598)
   t92 = (v7064 * v7062)
   t93 = (v7070 >> 0x20)
   t94 = (v7079 >> 0x3c)
   t95 = (v7072 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
   t96 = (v7088 ^ v7066)
   t97 = (v7095 * v7062)
   t98 = (v7102 ^ v7060)
   t99 = (v7113 * v7106)
  t100 = (v7119 ^ v7115)
  t101 = (v7106 * v7136)
  t102 = (v7142 ^ v7138)
  t103 = extract<63:0>(bvudiv(0x0, zext<?>(v6950)))
  t104 = extract<63:0>(bvurem(0x0, zext<?>(v6950)))
  t105 = extract<63:56>(v2059)
  t106 = extract<55:48>(v2059)
  t107 = extract<47:40>(v2059)
  t108 = extract<39:32>(v2059)
  t109 = extract<31:24>(v2059)
  t110 = extract<23:16>(v2059)
  t111 = extract<15:8>(v2059)
  t112 = extract<63:56>(v2050)
  t113 = extract<55:48>(v2050)
  t114 = extract<47:40>(v2050)
  t115 = extract<39:32>(v2050)
  t116 = extract<31:24>(v2050)
  t117 = extract<23:16>(v2050)
  t118 = extract<15:8>(v2050)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2048)
  t127 = extract<55:48>(v2048)
  t128 = extract<47:40>(v2048)
  t129 = extract<39:32>(v2048)
  t130 = extract<31:24>(v2048)
  t131 = extract<23:16>(v2048)
  t132 = extract<15:8>(v2048)
  t133 = extract<63:56>(v2049)
  t134 = extract<55:48>(v2049)
  t135 = extract<47:40>(v2049)
  t136 = extract<39:32>(v2049)
  t137 = extract<31:24>(v2049)
  t138 = extract<23:16>(v2049)
  t139 = extract<15:8>(v2049)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2054)
  t148 = extract<55:48>(v2054)
  t149 = extract<47:40>(v2054)
  t150 = extract<39:32>(v2054)
  t151 = extract<31:24>(v2054)
  t152 = extract<23:16>(v2054)
  t153 = extract<15:8>(v2054)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2247)
  t162 = extract<55:48>(v2247)
  t163 = extract<47:40>(v2247)
  t164 = extract<39:32>(v2247)
  t165 = extract<31:24>(v2247)
  t166 = extract<23:16>(v2247)
  t167 = extract<15:8>(v2247)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2053)
  t176 = extract<55:48>(v2053)
  t177 = extract<47:40>(v2053)
  t178 = extract<39:32>(v2053)
  t179 = extract<31:24>(v2053)
  t180 = extract<23:16>(v2053)
  t181 = extract<15:8>(v2053)
  t182 = extract<63:56>(v2057)
  t183 = extract<55:48>(v2057)
  t184 = extract<47:40>(v2057)
  t185 = extract<39:32>(v2057)
  t186 = extract<31:24>(v2057)
  t187 = extract<23:16>(v2057)
  t188 = extract<15:8>(v2057)
  t189 = extract<63:56>(v2807)
  t190 = extract<55:48>(v2807)
  t191 = extract<47:40>(v2807)
  t192 = extract<39:32>(v2807)
  t193 = extract<31:24>(v2807)
  t194 = extract<23:16>(v2807)
  t195 = extract<15:8>(v2807)
  t196 = extract<63:56>(v2820)
  t197 = extract<55:48>(v2820)
  t198 = extract<47:40>(v2820)
  t199 = extract<39:32>(v2820)
  t200 = extract<31:24>(v2820)
  t201 = extract<23:16>(v2820)
  t202 = extract<15:8>(v2820)
  t203 = extract<63:56>(v2835)
  t204 = extract<55:48>(v2835)
  t205 = extract<47:40>(v2835)
  t206 = extract<39:32>(v2835)
  t207 = extract<31:24>(v2835)
  t208 = extract<23:16>(v2835)
  t209 = extract<15:8>(v2835)
  t210 = extract<63:56>(v2958)
  t211 = extract<55:48>(v2958)
  t212 = extract<47:40>(v2958)
  t213 = extract<39:32>(v2958)
  t214 = extract<31:24>(v2958)
  t215 = extract<23:16>(v2958)
  t216 = extract<15:8>(v2958)
  t217 = extract<63:56>(v2971)
  t218 = extract<55:48>(v2971)
  t219 = extract<47:40>(v2971)
  t220 = extract<39:32>(v2971)
  t221 = extract<31:24>(v2971)
  t222 = extract<23:16>(v2971)
  t223 = extract<15:8>(v2971)
  t224 = extract<63:56>(v2986)
  t225 = extract<55:48>(v2986)
  t226 = extract<47:40>(v2986)
  t227 = extract<39:32>(v2986)
  t228 = extract<31:24>(v2986)
  t229 = extract<23:16>(v2986)
  t230 = extract<15:8>(v2986)
  t231 = extract<63:56>(v3012)
  t232 = extract<55:48>(v3012)
  t233 = extract<47:40>(v3012)
  t234 = extract<39:32>(v3012)
  t235 = extract<31:24>(v3012)
  t236 = extract<23:16>(v3012)
  t237 = extract<15:8>(v3012)
  t238 = extract<63:56>(v3038)
  t239 = extract<55:48>(v3038)
  t240 = extract<47:40>(v3038)
  t241 = extract<39:32>(v3038)
  t242 = extract<31:24>(v3038)
  t243 = extract<23:16>(v3038)
  t244 = extract<15:8>(v3038)
  t245 = extract<63:56>(v3053)
  t246 = extract<55:48>(v3053)
  t247 = extract<47:40>(v3053)
  t248 = extract<39:32>(v3053)
  t249 = extract<31:24>(v3053)
  t250 = extract<23:16>(v3053)
  t251 = extract<15:8>(v3053)
  t252 = extract<63:56>(v2984)
  t253 = extract<55:48>(v2984)
  t254 = extract<47:40>(v2984)
  t255 = extract<39:32>(v2984)
  t256 = extract<31:24>(v2984)
  t257 = extract<23:16>(v2984)
  t258 = extract<15:8>(v2984)
  t259 = extract<63:56>(v3727)
  t260 = extract<55:48>(v3727)
  t261 = extract<47:40>(v3727)
  t262 = extract<39:32>(v3727)
  t263 = extract<31:24>(v3727)
  t264 = extract<23:16>(v3727)
  t265 = extract<15:8>(v3727)
  t266 = extract<63:56>(v3781)
  t267 = extract<55:48>(v3781)
  t268 = extract<47:40>(v3781)
  t269 = extract<39:32>(v3781)
  t270 = extract<31:24>(v3781)
  t271 = extract<23:16>(v3781)
  t272 = extract<15:8>(v3781)
  t273 = (v4124 - v4131)
  t274 = (extract<31:0>(v4143) & extract<31:0>(v4071))
  t275 = extract<63:56>(v4146)
  t276 = extract<55:48>(v4146)
  t277 = extract<47:40>(v4146)
  t278 = extract<39:32>(v4146)
  t279 = extract<31:24>(v4145)
  t280 = extract<23:16>(v4145)
  t281 = extract<15:8>(v4145)
  t282 = extract<63:56>(v5598)
  t283 = extract<55:48>(v5598)
  t284 = extract<47:40>(v5598)
  t285 = extract<39:32>(v5598)
  t286 = extract<31:24>(v5598)
  t287 = extract<23:16>(v5598)
  t288 = extract<15:8>(v5598)
  t289 = extract<63:56>(v5606)
  t290 = extract<55:48>(v5606)
  t291 = extract<47:40>(v5606)
  t292 = extract<39:32>(v5606)
  t293 = extract<31:24>(v5606)
  t294 = extract<23:16>(v5606)
  t295 = extract<15:8>(v5606)
  t296 = extract<63:56>(v5783)
  t297 = extract<55:48>(v5783)
  t298 = extract<47:40>(v5783)
  t299 = extract<39:32>(v5783)
  t300 = extract<31:24>(v5783)
  t301 = extract<23:16>(v5783)
  t302 = extract<15:8>(v5783)
  t303 = extract<63:56>(v5939)
  t304 = extract<55:48>(v5939)
  t305 = extract<47:40>(v5939)
  t306 = extract<39:32>(v5939)
  t307 = extract<31:24>(v5939)
  t308 = extract<23:16>(v5939)
  t309 = extract<15:8>(v5939)
  t310 = extract<63:56>(v6114)
  t311 = extract<55:48>(v6114)
  t312 = extract<47:40>(v6114)
  t313 = extract<39:32>(v6114)
  t314 = extract<31:24>(v6114)
  t315 = extract<23:16>(v6114)
  t316 = extract<15:8>(v6114)
  t317 = extract<63:56>(v6196)
  t318 = extract<55:48>(v6196)
  t319 = extract<47:40>(v6196)
  t320 = extract<39:32>(v6196)
  t321 = extract<31:24>(v6196)
  t322 = extract<23:16>(v6196)
  t323 = extract<15:8>(v6196)
  t324 = extract<63:56>(v6686)
  t325 = extract<55:48>(v6686)
  t326 = extract<47:40>(v6686)
  t327 = extract<39:32>(v6686)
  t328 = extract<31:24>(v6686)
  t329 = extract<23:16>(v6686)
  t330 = extract<15:8>(v6686)
  t331 = extract<63:56>(v6986)
  t332 = extract<55:48>(v6986)
  t333 = extract<47:40>(v6986)
  t334 = extract<39:32>(v6986)
  t335 = extract<31:24>(v6986)
  t336 = extract<23:16>(v6986)
  t337 = extract<15:8>(v6986)
  t338 = extract<63:56>(v6944)
  t339 = extract<55:48>(v6944)
  t340 = extract<47:40>(v6944)
  t341 = extract<39:32>(v6944)
  t342 = extract<31:24>(v6944)
  t343 = extract<23:16>(v6944)
  t344 = extract<15:8>(v6944)
  t345 = extract<63:56>(v6978)
  t346 = extract<55:48>(v6978)
  t347 = extract<47:40>(v6978)
  t348 = extract<39:32>(v6978)
  t349 = extract<31:24>(v6978)
  t350 = extract<23:16>(v6978)
  t351 = extract<15:8>(v6978)
  t352 = (v6972 & v7121)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e26bf5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811c6b54: mov rbp, rsp
    rbp = v2770;

    // 0x1811c6b5e: mov r13, r12
    r13 = v2673;

    // 0x1811c6b61: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811c6b69: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811c6b75: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811c6b81: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1811c6b86: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1811c6b8e: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1811c6b9d: mov rdx, rcx
    rdx = v2839;

    // 0x1811c6ba0: sub rdx, rdi
    rdx = t1;

    // 0x1811c6bbd: mov r8, rsi
    r8 = v2879;

    // 0x1811c6bf2: mov rax, rsi
    rax = v2930;

    // 0x1811c6bf5: or rax, r8
    rax = v2943;

    // 0x1811c6bf8: mov r15, r8
    r15 = v2881;

    // 0x1811c6bfb: imul rdx, rax
    rdx = v2843;

    // 0x1811c6bff: mov rsi, qword ptr [r13 + 0x78]
    rsi = v2048;

    // 0x1811c6c0a: mov rsi, qword ptr [r13 + 0x80]
    rsi = v2049;

    // 0x1811c6c18: mov r11, qword ptr [r13 + 0xa0]
    r11 = v2055;

    // 0x1811c6c1f: mov rsi, qword ptr [r13 + 0xb8]
    rsi = v2054;

    // 0x1811c6c2a: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2398;

    // 0x1811c6c35: mov rsi, qword ptr [r13 + 0xc8]
    rsi = v2051;

    // 0x1811c6c4e: mov rsi, qword ptr [r13 + 0x138]
    rsi = v2053;

    // 0x1811c6c5c: mov r9, qword ptr [r13 + 0x170]
    r9 = v2411;

    // 0x1811c6c63: mov rsi, qword ptr [r13 + 0x178]
    rsi = v2057;

    // 0x1811c6c7c: mov rdi, rdx
    rdi = v3066;

    // 0x1811c6c97: or rdx, r8
    rdx = v3081;

    // 0x1811c6cb7: mov rsi, rcx
    rsi = v2839;

    // 0x1811c6cbd: imul rsi, rax
    rsi = v3154;

    // 0x1811c6cdf: mov rdx, rcx
    rdx = v2839;

    // 0x1811c6ce9: sub rdx, r11
    rdx = t2;

    // 0x1811c6cec: imul rdx, rax
    rdx = v3209;

    // 0x1811c6d01: mov rsi, rcx
    rsi = v2839;

    // 0x1811c6d07: mov rdi, rsi
    rdi = v3243;

    // 0x1811c6d1a: imul r8, rax
    r8 = v3263;

    // 0x1811c6d3e: mov rbx, r8
    rbx = v3302;

    // 0x1811c6da9: add rdx, rdi
    rdx = v3325;

    // 0x1811c6ddd: sub rdi, r11
    rdi = v3457;

    // 0x1811c6df7: add rdx, r11
    rdx = v3483;

    // 0x1811c6e02: add rdx, rbx
    rdx = v3502;

    // 0x1811c6e12: mov r11, r9
    r11 = v3051;

    // 0x1811c6e40: mov rdi, rbx
    rdi = v3554;

    // 0x1811c6e43: imul rdi, rax
    rdi = v3594;

    // 0x1811c6e89: sub rsi, rdi
    rsi = v3661;

    // 0x1811c6e9c: add rdx, rdi
    rdx = v3687;

    // 0x1811c6ea3: add rdx, r11
    rdx = v3695;

    // 0x1811c6ea6: mov r10, qword ptr [rbp - 0x10]
    r10 = v3053;

    // 0x1811c6eaa: sub rcx, r10
    rcx = t3;

    // 0x1811c6ead: mov rsi, rax
    rsi = v2945;

    // 0x1811c6eb0: imul rsi, rcx
    rsi = v3717;

    // 0x1811c6ec5: sub rcx, rsi
    rcx = t4;

    // 0x1811c6ed2: add rdi, rcx
    rdi = t5;

    // 0x1811c6ed5: imul rdi, rax
    rdi = v3761;

    // 0x1811c6ed9: add rsi, r10
    rsi = t6;

    // 0x1811c6edc: add rsi, rdi
    rsi = t7;

    // 0x1811c6eed: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2986;

    // 0x1811c6ef1: mov rbx, rsi
    rbx = v3802;

    // 0x1811c6ef4: xor rbx, rax
    rbx = t8;

    // 0x1811c6ef7: imul rbx, rax
    rbx = t9;

    // 0x1811c6efb: mov rcx, rbx
    rcx = v3813;

    // 0x1811c6efe: shr rcx, 0x3c
    rcx = t10;

    // 0x1811c6f02: mov r11, rbx
    r11 = v3813;

    // 0x1811c6f05: shr r11, 0x20
    r11 = t11;

    // 0x1811c6f09: shr r11, cl
    r11 = t12;

    // 0x1811c6f16: mov r15, rsi
    r15 = v3802;

    // 0x1811c6f19: mov r10, rsi
    r10 = v3802;

    // 0x1811c6f1c: xor r15, r14
    r15 = t13;

    // 0x1811c6f1f: imul r15, r14
    r15 = t14;

    // 0x1811c6f23: mov rcx, r15
    rcx = v3855;

    // 0x1811c6f26: shr rcx, 0x3c
    rcx = t15;

    // 0x1811c6f2a: mov rdi, r15
    rdi = v3855;

    // 0x1811c6f2d: shr rdi, 0x20
    rdi = t16;

    // 0x1811c6f31: shr rdi, cl
    rdi = t17;

    // 0x1811c6f34: xor r11, rbx
    r11 = t18;

    // 0x1811c6f37: imul r11, rax
    r11 = t19;

    // 0x1811c6f3b: xor rdi, r15
    rdi = t20;

    // 0x1811c6f3e: imul rdi, r14
    rdi = t21;

    // 0x1811c6f42: xor r11, rdi
    r11 = t22;

    // 0x1811c6f4f: add rsi, r11
    rsi = t23;

    // 0x1811c6f5c: mov rbx, r10
    rbx = v3846;

    // 0x1811c6f5f: xor rbx, r11
    rbx = t24;

    // 0x1811c6f62: imul rbx, r11
    rbx = t25;

    // 0x1811c6f66: mov rcx, rbx
    rcx = v3934;

    // 0x1811c6f69: shr rcx, 0x3c
    rcx = t26;

    // 0x1811c6f6d: mov r14, rbx
    r14 = v3934;

    // 0x1811c6f70: shr r14, 0x20
    r14 = t27;

    // 0x1811c6f74: shr r14, cl
    r14 = t28;

    // 0x1811c6f77: xor r14, rbx
    r14 = t29;

    // 0x1811c6f7a: imul r14, r11
    r14 = t30;

    // 0x1811c6f7e: xor r14, rdi
    r14 = t31;

    // 0x1811c6f8b: xor r11, r14
    r11 = t32;

    // 0x1811c6f98: mov r14, r10
    r14 = v3846;

    // 0x1811c6f9b: xor r14, rbx
    r14 = t33;

    // 0x1811c6f9e: imul r14, rbx
    r14 = t34;

    // 0x1811c6fa2: mov rcx, r14
    rcx = v4001;

    // 0x1811c6fa5: shr rcx, 0x3c
    rcx = t35;

    // 0x1811c6fa9: mov r15, r14
    r15 = v4001;

    // 0x1811c6fac: shr r15, 0x20
    r15 = t36;

    // 0x1811c6fb0: shr r15, cl
    r15 = t37;

    // 0x1811c6fb3: xor r15, r14
    r15 = t38;

    // 0x1811c6fb6: imul r15, rbx
    r15 = t39;

    // 0x1811c6fba: xor r15, rdi
    r15 = t40;

    // 0x1811c6fc7: xor rcx, r15
    rcx = t41;

    // 0x1811c6fcc: or rcx, r11
    rcx = t42;

    // 0x1811c6fcf: sete bl
    rbx = t43;

    // 0x1811c6fdc: mov r14, r10
    r14 = v3846;

    // 0x1811c6fdf: xor r14, r11
    r14 = t44;

    // 0x1811c6fe2: imul r14, r11
    r14 = t45;

    // 0x1811c6fe6: mov rcx, r14
    rcx = v4084;

    // 0x1811c6fe9: shr rcx, 0x3c
    rcx = t46;

    // 0x1811c6fed: mov r15, r14
    r15 = v4084;

    // 0x1811c6ff0: shr r15, 0x20
    r15 = t47;

    // 0x1811c6ff4: shr r15, cl
    r15 = t48;

    // 0x1811c6ff7: xor r15, r14
    r15 = t49;

    // 0x1811c6ffa: imul r15, r11
    r15 = t50;

    // 0x1811c6ffe: xor r15, rdi
    r15 = t51;

    // 0x1811c7013: sete al
    rax = t52;

    // 0x1811c7016: and eax, ebx
    rax = t53;

    // 0x1811c7018: mov r10, rax
    r10 = v4146;

    // 0x1811c702c: mov r15, r9
    r15 = v3051;

    // 0x1811c702f: xor r15, rbx
    r15 = v4166;

    // 0x1811c7036: mov rcx, r15
    rcx = v4177;

    // 0x1811c703d: mov r11, r15
    r11 = v4177;

    // 0x1811c7051: mov rdi, r9
    rdi = v3051;

    // 0x1811c7054: xor rdi, r14
    rdi = v4206;

    // 0x1811c705b: mov rcx, rdi
    rcx = v4217;

    // 0x1811c7062: mov rax, rdi
    rax = v4217;

    // 0x1811c7094: mov r11, r9
    r11 = v3051;

    // 0x1811c7097: xor r11, rdi
    r11 = v4284;

    // 0x1811c709e: mov rcx, r11
    rcx = v4295;

    // 0x1811c70a5: mov r14, r11
    r14 = v4295;

    // 0x1811c70c6: imul rsi, r10
    rsi = t54;

    // 0x1811c70de: sub r11, rsi
    r11 = t55;

    // 0x1811c70f5: mov r14, r9
    r14 = v3051;

    // 0x1811c70f8: xor r14, rdi
    r14 = v4398;

    // 0x1811c70ff: mov rcx, r14
    rcx = v4409;

    // 0x1811c7106: mov r15, r14
    r15 = v4409;

    // 0x1811c713a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3727;

    // 0x1811c713e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3053;

    // 0x1811c7142: mov r10, qword ptr [rcx + rdx]
    r10 = v3310;

    // 0x1811c7150: mov r8, rdi
    r8 = v4494;

    // 0x1811c7161: xor r9, rdx
    r9 = v4514;

    // 0x1811c7168: mov rcx, r9
    rcx = v4523;

    // 0x1811c716f: mov rdi, r9
    rdi = v4523;

    // 0x1811c7183: add r11, rsi
    r11 = v4351;

    // 0x1811c7186: sub rdi, r11
    rdi = t56;

    // 0x1811c7193: add r15, rdi
    r15 = t57;

    // 0x1811c71a4: mov rdx, r10
    rdx = v4488;

    // 0x1811c71ae: mov rcx, rdx
    rcx = v4611;

    // 0x1811c71b5: mov rsi, rdx
    rsi = v4611;

    // 0x1811c71bf: add r15, r11
    r15 = v4570;

    // 0x1811c71d3: mov rdi, r10
    rdi = v4488;

    // 0x1811c71dd: mov rcx, rdi
    rcx = v4670;

    // 0x1811c71e4: mov rax, rdi
    rax = v4670;

    // 0x1811c720f: mov rdi, r10
    rdi = v4488;

    // 0x1811c7219: mov rcx, rdi
    rcx = v4737;

    // 0x1811c7220: mov r9, rdi
    r9 = v4737;

    // 0x1811c7251: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2900;

    // 0x1811c7262: sub rbx, r15
    rbx = t58;

    // 0x1811c728b: mov rdi, r10
    rdi = v4488;

    // 0x1811c7295: mov rcx, rdi
    rcx = v4893;

    // 0x1811c729c: mov r11, rdi
    r11 = v4893;

    // 0x1811c72c3: mov r9, rsi
    r9 = v4957;

    // 0x1811c72d0: mov rdi, r10
    rdi = v4488;

    // 0x1811c72da: mov rcx, rdi
    rcx = v4972;

    // 0x1811c72e5: mov r8, rdi
    r8 = v4972;

    // 0x1811c72f5: mov r13, r9
    r13 = v5014;

    // 0x1811c730a: mov rdx, r8
    rdx = v5045;

    // 0x1811c730d: sub rdx, r15
    rdx = t59;

    // 0x1811c7310: sub rdx, rbx
    rdx = v5065;

    // 0x1811c731d: mov r9, r14
    r9 = v4482;

    // 0x1811c7320: mov r11, r14
    r11 = v4482;

    // 0x1811c7323: xor r11, rsi
    r11 = v5081;

    // 0x1811c732a: mov rcx, r11
    rcx = v5094;

    // 0x1811c7331: mov rdi, r11
    rdi = v5094;

    // 0x1811c7345: add r10, rdx
    r10 = t60;

    // 0x1811c7359: mov rsi, r14
    rsi = v4482;

    // 0x1811c735c: xor rsi, rdx
    rsi = v5144;

    // 0x1811c7363: mov rcx, rsi
    rcx = v5155;

    // 0x1811c736a: mov r14, rsi
    r14 = v5155;

    // 0x1811c7395: mov rsi, r9
    rsi = v5083;

    // 0x1811c7398: xor rsi, rdx
    rsi = v5211;

    // 0x1811c739f: mov rcx, rsi
    rcx = v5222;

    // 0x1811c73a6: mov r14, rsi
    r14 = v5222;

    // 0x1811c73ce: mov r12, qword ptr [rbp - 0x30]
    r12 = v2952;

    // 0x1811c73d9: add rsi, r15
    rsi = v4640;

    // 0x1811c73e6: sub r8, rsi
    r8 = t61;

    // 0x1811c7406: mov rdx, r9
    rdx = v5083;

    // 0x1811c740d: xor rdx, r11
    rdx = v5339;

    // 0x1811c7414: mov rcx, rdx
    rcx = v5361;

    // 0x1811c741b: mov rax, rdx
    rax = v5361;

    // 0x1811c7422: shr rax, cl
    rax = v5376;

    // 0x1811c7449: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3781;

    // 0x1811c744d: mov r13, qword ptr [rax + rcx]
    r13 = v3310;

    // 0x1811c745f: mov r14, rcx
    r14 = v5437;

    // 0x1811c746c: xor r9, rax
    r9 = v5446;

    // 0x1811c7473: mov rcx, r9
    rcx = v5455;

    // 0x1811c747a: mov r11, r9
    r11 = v5455;

    // 0x1811c7492: mov rax, r11
    rax = v5495;

    // 0x1811c7495: sub rax, r15
    rax = t62;

    // 0x1811c7498: sub rax, rbx
    rax = v5515;

    // 0x1811c749b: sub rax, r10
    rax = v5523;

    // 0x1811c749e: sub rax, r8
    rax = v5531;

    // 0x1811c74ab: add rdx, rax
    rdx = t63;

    // 0x1811c74ae: add rsi, qword ptr [rbp - 0x68]
    rsi = t64;

    // 0x1811c74b2: add rsi, r8
    rsi = v5557;

    // 0x1811c74bf: add rax, rsi
    rax = t65;

    // 0x1811c74ca: add rax, rdx
    rax = v5575;

    // 0x1811c74cd: mov rdi, rax
    rdi = v5598;

    // 0x1811c74d7: mov rax, qword ptr [rbp - 0x60]
    rax = v3025;

    // 0x1811c74db: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2986;

    // 0x1811c74df: sub rax, rsi
    rax = t66;

    // 0x1811c74e7: add rsi, rax
    rsi = v5621;

    // 0x1811c74ea: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2820;

    // 0x1811c74f1: sub rcx, rsi
    rcx = t67;

    // 0x1811c74f4: mov r11, qword ptr [rbp - 0x78]
    r11 = v4494;

    // 0x1811c74f8: mov rdx, r11
    rdx = v5653;

    // 0x1811c74ff: sub r13, rsi
    r13 = t68;

    // 0x1811c7502: sub r13, rdx
    r13 = v5661;

    // 0x1811c7505: mov r12, qword ptr [rbp - 0x10]
    r12 = v4838;

    // 0x1811c750d: add r13, rdx
    r13 = v5657;

    // 0x1811c7510: add rsi, r13
    rsi = v5635;

    // 0x1811c7513: sub rcx, r13
    rcx = v5645;

    // 0x1811c7516: add r13, rax
    r13 = v5631;

    // 0x1811c7519: mov r15, qword ptr [rbp - 0x70]
    r15 = v5014;

    // 0x1811c751d: mov rax, r15
    rax = v5715;

    // 0x1811c7524: add rsi, rax
    rsi = v5691;

    // 0x1811c7527: add r13, rax
    r13 = v5719;

    // 0x1811c752a: sub rcx, rax
    rcx = v5699;

    // 0x1811c7530: mov r10, qword ptr [rbp - 0x18]
    r10 = v5313;

    // 0x1811c7538: add rsi, r13
    rsi = v5723;

    // 0x1811c753b: mov rax, rcx
    rax = v5739;

    // 0x1811c753e: sub rax, r13
    rax = v5769;

    // 0x1811c7545: add rax, rsi
    rax = v5761;

    // 0x1811c7548: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2792;

    // 0x1811c756b: mov rax, qword ptr [rbp - 0x58]
    rax = v2999;

    // 0x1811c7575: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2835;

    // 0x1811c757c: sub rcx, rax
    rcx = t69;

    // 0x1811c757f: sub rcx, rdx
    rcx = t70;

    // 0x1811c758c: add rax, rcx
    rax = t71;

    // 0x1811c758f: mov r14, r10
    r14 = v5755;

    // 0x1811c75af: or rsi, r11
    rsi = v5905;

    // 0x1811c75b2: or rsi, r15
    rsi = v5912;

    // 0x1811c75b5: mov r13, qword ptr [rbp - 0x20]
    r13 = v5444;

    // 0x1811c75b9: or rsi, r13
    rsi = v5919;

    // 0x1811c75bc: imul rax, rsi
    rax = v5864;

    // 0x1811c75c0: add rax, r8
    rax = t72;

    // 0x1811c75c7: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3038;

    // 0x1811c75ce: sub r8, r9
    r8 = t73;

    // 0x1811c75d1: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4357;

    // 0x1811c75d9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2958;

    // 0x1811c75e0: sub rcx, r9
    rcx = t74;

    // 0x1811c75e3: sub rcx, r8
    rcx = v5976;

    // 0x1811c75e6: mov rdi, r11
    rdi = v5653;

    // 0x1811c75ed: add r8, rdi
    r8 = v5994;

    // 0x1811c75f0: sub rcx, rdi
    rcx = v5984;

    // 0x1811c75f3: add r9, r8
    r9 = v5958;

    // 0x1811c75f9: mov rdi, r8
    rdi = v6022;

    // 0x1811c7600: add r9, rdi
    r9 = v6014;

    // 0x1811c7603: sub rcx, rdi
    rcx = v6006;

    // 0x1811c7606: sub r8, rdi
    r8 = v6022;

    // 0x1811c7609: mov rdi, r15
    rdi = v5715;

    // 0x1811c7610: add r9, rdi
    r9 = v6036;

    // 0x1811c7613: sub r8, rdi
    r8 = v6052;

    // 0x1811c7616: sub rcx, rdi
    rcx = v6044;

    // 0x1811c761d: add r9, r8
    r9 = v6066;

    // 0x1811c7620: sub rcx, r8
    rcx = v6082;

    // 0x1811c7627: add rcx, r9
    rcx = v6094;

    // 0x1811c762a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2792;

    // 0x1811c764a: mov r8, qword ptr [rbp - 0x58]
    r8 = v2999;

    // 0x1811c7651: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2984;

    // 0x1811c7658: sub rcx, r8
    rcx = t75;

    // 0x1811c765e: sub rcx, rax
    rcx = t76;

    // 0x1811c766b: add rax, rcx
    rax = t77;

    // 0x1811c766e: imul rax, rsi
    rax = v6184;

    // 0x1811c7672: add rax, rdi
    rax = t78;

    // 0x1811c7675: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5083;

    // 0x1811c7679: sub rdi, rcx
    rdi = v6166;

    // 0x1811c767c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3302;

    // 0x1811c7683: sub r9, rcx
    r9 = v6214;

    // 0x1811c768e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2971;

    // 0x1811c7695: sub rcx, rsi
    rcx = v6230;

    // 0x1811c7698: mov r8, r11
    r8 = v5653;

    // 0x1811c769f: sub r9, rdi
    r9 = v6216;

    // 0x1811c76a2: sub r9, r8
    r9 = v6246;

    // 0x1811c76a9: add r9, r8
    r9 = v6242;

    // 0x1811c76ac: add rsi, r9
    rsi = v6266;

    // 0x1811c76af: sub rcx, r9
    rcx = v6232;

    // 0x1811c76b2: add r9, rdi
    r9 = v6224;

    // 0x1811c76b5: mov r12, r15
    r12 = v5715;

    // 0x1811c76b8: mov rdi, r15
    rdi = v5715;

    // 0x1811c76bf: add rsi, rdi
    rsi = v6302;

    // 0x1811c76c2: add r9, rdi
    r9 = v6302;

    // 0x1811c76c5: sub rcx, rdi
    rcx = v6282;

    // 0x1811c76cf: add rsi, r9
    rsi = v6338;

    // 0x1811c76d2: sub rcx, r9
    rcx = v6322;

    // 0x1811c76d9: add rcx, rsi
    rcx = v6342;

    // 0x1811c76ea: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2807;

    // 0x1811c76f1: mov r13, qword ptr [rbp - 0x60]
    r13 = v3025;

    // 0x1811c76f5: sub r9, r13
    r9 = t79;

    // 0x1811c7706: mov r14, qword ptr [rbp - 0x98]
    r14 = v4146;

    // 0x1811c770d: imul rsi, r14
    rsi = t80;

    // 0x1811c771b: add rcx, rsi
    rcx = t81;

    // 0x1811c7722: sub rsi, rcx
    rsi = v6412;

    // 0x1811c772f: add rdi, rsi
    rdi = t82;

    // 0x1811c7736: add r13, r9
    r13 = v6394;

    // 0x1811c7739: mov rax, qword ptr [rbp - 0xf8]
    rax = v3012;

    // 0x1811c7740: sub rax, r13
    rax = t83;

    // 0x1811c7747: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4488;

    // 0x1811c7751: sub rbx, r11
    rbx = v6476;

    // 0x1811c7754: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4838;

    // 0x1811c775c: add rbx, r11
    rbx = v6470;

    // 0x1811c775f: add r13, rbx
    r13 = v6452;

    // 0x1811c7762: sub rax, rbx
    rax = v6462;

    // 0x1811c7765: add rbx, r9
    rbx = v6404;

    // 0x1811c7768: mov r15, rbx
    r15 = v6522;

    // 0x1811c776f: or r10, qword ptr [rbp - 0x100]
    r10 = v2930;

    // 0x1811c7776: sub rsi, rdi
    rsi = v6430;

    // 0x1811c7783: add r8, rsi
    r8 = t84;

    // 0x1811c778a: mov rbx, r12
    rbx = v6298;

    // 0x1811c778d: or r10, r12
    r10 = v6539;

    // 0x1811c7790: sub rsi, r8
    rsi = v6546;

    // 0x1811c779d: add r9, rsi
    r9 = t85;

    // 0x1811c77a8: add r13, rbx
    r13 = v6506;

    // 0x1811c77ab: add r15, rbx
    r15 = v6599;

    // 0x1811c77ae: sub rax, rbx
    rax = v6514;

    // 0x1811c77b4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5313;

    // 0x1811c77bc: add r13, r15
    r13 = v6603;

    // 0x1811c77bf: mov rbx, rax
    rbx = v6619;

    // 0x1811c77c2: sub rbx, r15
    rbx = v6649;

    // 0x1811c77c5: mov r11, qword ptr [rbp - 0x20]
    r11 = v5444;

    // 0x1811c77cd: add rbx, r13
    rbx = v6641;

    // 0x1811c77d0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x1811c77db: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5939;

    // 0x1811c77e6: or r10, r11
    r10 = v6570;

    // 0x1811c77e9: imul r10, qword ptr [rbp - 0xd0]
    r10 = v3554;

    // 0x1811c77ff: mov rax, qword ptr [rbp - 0x38]
    rax = v5045;

    // 0x1811c7803: mov r10, qword ptr [rbp - 0x30]
    r10 = v5495;

    // 0x1811c782c: add r10, rdx
    r10 = v6761;

    // 0x1811c7840: imul rdx, r14
    rdx = t86;

    // 0x1811c7844: sub rsi, r9
    rsi = v6577;

    // 0x1811c7851: add r10, rsi
    r10 = t87;

    // 0x1811c7858: sub rsi, r10
    rsi = v6798;

    // 0x1811c7865: add rbx, rsi
    rbx = t88;

    // 0x1811c786c: add rdx, qword ptr [rbp - 0xd8]
    rdx = t89;

    // 0x1811c7873: add rdx, rcx
    rdx = v6842;

    // 0x1811c7876: add rdx, rdi
    rdx = v6850;

    // 0x1811c7879: add rdx, r8
    rdx = v6858;

    // 0x1811c787c: add rdx, r9
    rdx = v6866;

    // 0x1811c787f: add rdx, r10
    rdx = v6874;

    // 0x1811c7882: add rdx, rbx
    rdx = v6882;

    // 0x1811c788f: add rax, rdx
    rax = t90;

    // 0x1811c7892: add rax, qword ptr [rbp - 0x90]
    rax = t91;

    // 0x1811c7899: mov r12, r15
    r12 = v6673;

    // 0x1811c78a3: pop rbp
    rbp = v2057;

    // 0x1803b5d5a: mov rsp, r12
    rsp = v6916;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5783;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6114;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6362;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6196;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6665;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6686;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6710;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6960;

    // 0x18014a178: mov rax, rcx
    rax = v6958;

    // 0x18014a185: mov rsi, rcx
    rsi = v6958;

    // 0x18014a188: imul rsi, r11
    rsi = t92;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7066;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t93;

    // 0x18014a193: mov rcx, rsi
    rcx = v7066;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t94;

    // 0x18014a19a: shr rdx, cl
    rdx = t95;

    // 0x18014a19d: xor rdx, rsi
    rdx = t96;

    // 0x18014a1a0: imul rdx, r11
    rdx = t97;

    // 0x18014a1a4: xor rdx, rax
    rdx = t98;

    // 0x18014a1b1: imul rax, rdx
    rax = t99;

    // 0x18014a1bf: xor rcx, rax
    rcx = t100;

    // 0x18014a1d1: imul rdx, rax
    rdx = t101;

    // 0x18014a1df: xor rsi, rdx
    rsi = t102;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7121;

    // 0x18014a1ea: mov rax, r11
    rax = v7151;

    // 0x18014a1f0: div r8
    rax = t103;
    rdx = t104;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t105;
    *(uint8_t*)0x7fff001fee4e = t106;
    *(uint8_t*)0x7fff001fee4d = t107;
    *(uint8_t*)0x7fff001fee4c = t108;
    *(uint8_t*)0x7fff001fee4b = t109;
    *(uint8_t*)0x7fff001fee4a = t110;
    *(uint8_t*)0x7fff001fee49 = t111;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t112;
    *(uint8_t*)0x7fff001fee7e = t113;
    *(uint8_t*)0x7fff001fee7d = t114;
    *(uint8_t*)0x7fff001fee7c = t115;
    *(uint8_t*)0x7fff001fee7b = t116;
    *(uint8_t*)0x7fff001fee7a = t117;
    *(uint8_t*)0x7fff001fee79 = t118;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t126;
    *(uint8_t*)0x7fff001feebe = t127;
    *(uint8_t*)0x7fff001feebd = t128;
    *(uint8_t*)0x7fff001feebc = t129;
    *(uint8_t*)0x7fff001feebb = t130;
    *(uint8_t*)0x7fff001feeba = t131;
    *(uint8_t*)0x7fff001feeb9 = t132;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t133;
    *(uint8_t*)0x7fff001feec6 = t134;
    *(uint8_t*)0x7fff001feec5 = t135;
    *(uint8_t*)0x7fff001feec4 = t136;
    *(uint8_t*)0x7fff001feec3 = t137;
    *(uint8_t*)0x7fff001feec2 = t138;
    *(uint8_t*)0x7fff001feec1 = t139;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t140;
    *(uint8_t*)0x7fff001feee6 = t141;
    *(uint8_t*)0x7fff001feee5 = t142;
    *(uint8_t*)0x7fff001feee4 = t143;
    *(uint8_t*)0x7fff001feee3 = t144;
    *(uint8_t*)0x7fff001feee2 = t145;
    *(uint8_t*)0x7fff001feee1 = t146;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t147;
    *(uint8_t*)0x7fff001feefe = t148;
    *(uint8_t*)0x7fff001feefd = t149;
    *(uint8_t*)0x7fff001feefc = t150;
    *(uint8_t*)0x7fff001feefb = t151;
    *(uint8_t*)0x7fff001feefa = t152;
    *(uint8_t*)0x7fff001feef9 = t153;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t154;
    *(uint8_t*)0x7fff001fef0e = t155;
    *(uint8_t*)0x7fff001fef0d = t156;
    *(uint8_t*)0x7fff001fef0c = t157;
    *(uint8_t*)0x7fff001fef0b = t158;
    *(uint8_t*)0x7fff001fef0a = t159;
    *(uint8_t*)0x7fff001fef09 = t160;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t161;
    *(uint8_t*)0x7fff001fef36 = t162;
    *(uint8_t*)0x7fff001fef35 = t163;
    *(uint8_t*)0x7fff001fef34 = t164;
    *(uint8_t*)0x7fff001fef33 = t165;
    *(uint8_t*)0x7fff001fef32 = t166;
    *(uint8_t*)0x7fff001fef31 = t167;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t168;
    *(uint8_t*)0x7fff001fef66 = t169;
    *(uint8_t*)0x7fff001fef65 = t170;
    *(uint8_t*)0x7fff001fef64 = t171;
    *(uint8_t*)0x7fff001fef63 = t172;
    *(uint8_t*)0x7fff001fef62 = t173;
    *(uint8_t*)0x7fff001fef61 = t174;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t175;
    *(uint8_t*)0x7fff001fef7e = t176;
    *(uint8_t*)0x7fff001fef7d = t177;
    *(uint8_t*)0x7fff001fef7c = t178;
    *(uint8_t*)0x7fff001fef7b = t179;
    *(uint8_t*)0x7fff001fef7a = t180;
    *(uint8_t*)0x7fff001fef79 = t181;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t182;
    *(uint8_t*)0x7fff001fefbe = t183;
    *(uint8_t*)0x7fff001fefbd = t184;
    *(uint8_t*)0x7fff001fefbc = t185;
    *(uint8_t*)0x7fff001fefbb = t186;
    *(uint8_t*)0x7fff001fefba = t187;
    *(uint8_t*)0x7fff001fefb9 = t188;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803aaa2d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e26c06: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e26c17: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811c6b53: push rbp
    *(uint8_t*)0x7fff001fee37 = t182;
    *(uint8_t*)0x7fff001fee36 = t183;
    *(uint8_t*)0x7fff001fee35 = t184;
    *(uint8_t*)0x7fff001fee34 = t185;
    *(uint8_t*)0x7fff001fee33 = t186;
    *(uint8_t*)0x7fff001fee32 = t187;
    *(uint8_t*)0x7fff001fee31 = t188;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811c6b65: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xa4;
    *(uint8_t*)0x7fff001fedce = 0x1e;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0x9a;
    *(uint8_t*)0x7fff001fedcb = 0xb6;
    *(uint8_t*)0x7fff001fedca = 0x6d;
    *(uint8_t*)0x7fff001fedc9 = 0x51;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1811c6b6e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t189;
    *(uint8_t*)0x7fff001fed46 = t190;
    *(uint8_t*)0x7fff001fed45 = t191;
    *(uint8_t*)0x7fff001fed44 = t192;
    *(uint8_t*)0x7fff001fed43 = t193;
    *(uint8_t*)0x7fff001fed42 = t194;
    *(uint8_t*)0x7fff001fed41 = t195;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x1811c6b7a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t196;
    *(uint8_t*)0x7fff001fed96 = t197;
    *(uint8_t*)0x7fff001fed95 = t198;
    *(uint8_t*)0x7fff001fed94 = t199;
    *(uint8_t*)0x7fff001fed93 = t200;
    *(uint8_t*)0x7fff001fed92 = t201;
    *(uint8_t*)0x7fff001fed91 = t202;
    *(uint64_t*)0x7fff001fed90 = v2820;

    // 0x1811c6ba3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t203;
    *(uint8_t*)0x7fff001fed86 = t204;
    *(uint8_t*)0x7fff001fed85 = t205;
    *(uint8_t*)0x7fff001fed84 = t206;
    *(uint8_t*)0x7fff001fed83 = t207;
    *(uint8_t*)0x7fff001fed82 = t208;
    *(uint8_t*)0x7fff001fed81 = t209;
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x1811c6bb6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5554a3c4699a0ef2;

    // 0x1811c6bcd: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa3f79a49bc6399d2;

    // 0x1811c6bd4: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2900;

    // 0x1811c6be4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa3f79a49bc6399d1;

    // 0x1811c6beb: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2930;

    // 0x1811c6c03: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t210;
    *(uint8_t*)0x7fff001fed56 = t211;
    *(uint8_t*)0x7fff001fed55 = t212;
    *(uint8_t*)0x7fff001fed54 = t213;
    *(uint8_t*)0x7fff001fed53 = t214;
    *(uint8_t*)0x7fff001fed52 = t215;
    *(uint8_t*)0x7fff001fed51 = t216;
    *(uint64_t*)0x7fff001fed50 = v2958;

    // 0x1811c6c11: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t217;
    *(uint8_t*)0x7fff001fed4e = t218;
    *(uint8_t*)0x7fff001fed4d = t219;
    *(uint8_t*)0x7fff001fed4c = t220;
    *(uint8_t*)0x7fff001fed4b = t221;
    *(uint8_t*)0x7fff001fed4a = t222;
    *(uint8_t*)0x7fff001fed49 = t223;
    *(uint64_t*)0x7fff001fed48 = v2971;

    // 0x1811c6c26: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v2986;

    // 0x1811c6c31: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2999;

    // 0x1811c6c3c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t231;
    *(uint8_t*)0x7fff001fed3e = t232;
    *(uint8_t*)0x7fff001fed3d = t233;
    *(uint8_t*)0x7fff001fed3c = t234;
    *(uint8_t*)0x7fff001fed3b = t235;
    *(uint8_t*)0x7fff001fed3a = t236;
    *(uint8_t*)0x7fff001fed39 = t237;
    *(uint64_t*)0x7fff001fed38 = v3012;

    // 0x1811c6c4a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3025;

    // 0x1811c6c55: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t238;
    *(uint8_t*)0x7fff001fed76 = t239;
    *(uint8_t*)0x7fff001fed75 = t240;
    *(uint8_t*)0x7fff001fed74 = t241;
    *(uint8_t*)0x7fff001fed73 = t242;
    *(uint8_t*)0x7fff001fed72 = t243;
    *(uint8_t*)0x7fff001fed71 = t244;
    *(uint64_t*)0x7fff001fed70 = v3038;

    // 0x1811c6c6a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
    *(uint64_t*)0x7fff001fee20 = v3053;

    // 0x1811c6c8d: cmp r8, rdi
    *(bytes<0>*)<sym> = v3081;

    // 0x1811c6cc1: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed28 = v3144;

    // 0x1811c6ce2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t252;
    *(uint8_t*)0x7fff001fed7e = t253;
    *(uint8_t*)0x7fff001fed7d = t254;
    *(uint8_t*)0x7fff001fed7c = t255;
    *(uint8_t*)0x7fff001fed7b = t256;
    *(uint8_t*)0x7fff001fed7a = t257;
    *(uint8_t*)0x7fff001fed79 = t258;
    *(uint64_t*)0x7fff001fed78 = v2984;

    // 0x1811c6cf0: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fed28 = v3188;

    // 0x1811c6d41: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x5a;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0x6b;
    *(uint8_t*)0x7fff001fed8b = 0x8e;
    *(uint8_t*)0x7fff001fed8a = 0xdb;
    *(uint8_t*)0x7fff001fed89 = 0x78;
    *(uint64_t*)0x7fff001fed88 = v3302;

    // 0x1811c6d5f: cmp r12, r8
    *(bytes<0>*)<sym> = 0xfce51e7640709555;

    // 0x1811c6d62: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1811c6d73: cmp r12, r11
    *(bytes<0>*)<sym> = 0xfce51e7640709556;

    // 0x1811c6d84: mov qword ptr [r11 + rdx], rbx
    *(uint8_t*)0x7fff001fed2f = 0x5a;
    *(uint8_t*)0x7fff001fed2e = 0xf0;
    *(uint8_t*)0x7fff001fed2d = 0xfc;
    *(uint8_t*)0x7fff001fed2c = 0x6b;
    *(uint8_t*)0x7fff001fed2b = 0x8e;
    *(uint8_t*)0x7fff001fed2a = 0xdb;
    *(uint8_t*)0x7fff001fed29 = 0x78;
    *(uint64_t*)0x7fff001fed28 = v3310;

    // 0x1811c6df0: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x1811c6dfa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2952;

    // 0x1811c6e25: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xa4;
    *(uint8_t*)0x7fff001fed66 = 0xf0;
    *(uint8_t*)0x7fff001fed65 = 0xfc;
    *(uint8_t*)0x7fff001fed64 = 0x6b;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0x32;
    *(uint8_t*)0x7fff001fed61 = 0xe1;
    *(uint64_t*)0x7fff001fed60 = v3554;

    // 0x1811c6e39: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x5b;
    *(uint8_t*)0x7fff001fed6e = 0xf;
    *(uint8_t*)0x7fff001fed6d = 0x3;
    *(uint8_t*)0x7fff001fed6c = 0x94;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0xcd;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v3575;

    // 0x1811c6e54: mov qword ptr [r11 + rdx], rdi
    *(uint8_t*)0x18031fc3f = 0x0;
    *(uint8_t*)0x18031fc3e = 0x0;
    *(uint8_t*)0x18031fc3d = 0x0;
    *(uint8_t*)0x18031fc3c = 0x0;
    *(uint8_t*)0x18031fc3b = 0x0;
    *(uint8_t*)0x18031fc3a = 0x0;
    *(uint8_t*)0x18031fc39 = 0x0;
    *(uint64_t*)0x18031fc38 = v3600;

    // 0x1811c6eb4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t259;
    *(uint8_t*)0x7fff001fedfe = t260;
    *(uint8_t*)0x7fff001fedfd = t261;
    *(uint8_t*)0x7fff001fedfc = t262;
    *(uint8_t*)0x7fff001fedfb = t263;
    *(uint8_t*)0x7fff001fedfa = t264;
    *(uint8_t*)0x7fff001fedf9 = t265;
    *(uint64_t*)0x7fff001fedf8 = v3727;

    // 0x1811c6edf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t266;
    *(uint8_t*)0x7fff001fee16 = t267;
    *(uint8_t*)0x7fff001fee15 = t268;
    *(uint8_t*)0x7fff001fee14 = t269;
    *(uint8_t*)0x7fff001fee13 = t270;
    *(uint8_t*)0x7fff001fee12 = t271;
    *(uint8_t*)0x7fff001fee11 = t272;
    *(uint64_t*)0x7fff001fee10 = v3781;

    // 0x1811c700b: cmp r15, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x1811c7016: and eax, ebx
    *(bytes<0>*)<sym> = t274;

    // 0x1811c701b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t275;
    *(uint8_t*)0x7fff001fed9e = t276;
    *(uint8_t*)0x7fff001fed9d = t277;
    *(uint8_t*)0x7fff001fed9c = t278;
    *(uint8_t*)0x7fff001fed9b = t279;
    *(uint8_t*)0x7fff001fed9a = t280;
    *(uint8_t*)0x7fff001fed99 = t281;
    *(uint64_t*)0x7fff001fed98 = v4146;

    // 0x1811c70d0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4357;

    // 0x1811c7129: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc9bfa0592e2cdc65;

    // 0x1811c7153: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4494;

    // 0x1811c7247: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x1811c724d: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x31;
    *(uint8_t*)0x7fff001fedee = 0xc4;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0x2d;
    *(uint8_t*)0x7fff001fedeb = 0xcd;
    *(uint8_t*)0x7fff001fedea = 0x76;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v2837;

    // 0x1811c7269: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x1811c7284: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x5a;
    *(uint8_t*)0x7fff001fedae = 0xf0;
    *(uint8_t*)0x7fff001fedad = 0xfc;
    *(uint8_t*)0x7fff001fedac = 0x6b;
    *(uint8_t*)0x7fff001fedab = 0x8e;
    *(uint8_t*)0x7fff001fedaa = 0xdb;
    *(uint8_t*)0x7fff001feda9 = 0x78;
    *(uint64_t*)0x7fff001feda8 = v4488;

    // 0x1811c72bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb421c5af5f7a1e6f;

    // 0x1811c72e1: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1811c72f8: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5014;

    // 0x1811c7306: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x37;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0xb3;
    *(uint8_t*)0x7fff001fedfc = 0xf5;
    *(uint8_t*)0x7fff001fedfb = 0x6b;
    *(uint8_t*)0x7fff001fedfa = 0x47;
    *(uint8_t*)0x7fff001fedf9 = 0x60;
    *(uint64_t*)0x7fff001fedf8 = v5045;

    // 0x1811c73ed: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5313;

    // 0x1811c7409: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5083;

    // 0x1811c743c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8b073033750474bd;

    // 0x1811c748e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x9d;
    *(uint8_t*)0x7fff001fee06 = 0xaa;
    *(uint8_t*)0x7fff001fee05 = 0x2e;
    *(uint8_t*)0x7fff001fee04 = 0x17;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0xfd;
    *(uint8_t*)0x7fff001fee01 = 0x8d;
    *(uint64_t*)0x7fff001fee00 = v5495;

    // 0x1811c74c2: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5444;

    // 0x1811c74d0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t282;
    *(uint8_t*)0x7fff001feda6 = t283;
    *(uint8_t*)0x7fff001feda5 = t284;
    *(uint8_t*)0x7fff001feda4 = t285;
    *(uint8_t*)0x7fff001feda3 = t286;
    *(uint8_t*)0x7fff001feda2 = t287;
    *(uint8_t*)0x7fff001feda1 = t288;
    *(uint64_t*)0x7fff001feda0 = v5598;

    // 0x1811c754c: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t289;
    *(uint8_t*)0x7fff001fee46 = t290;
    *(uint8_t*)0x7fff001fee45 = t291;
    *(uint8_t*)0x7fff001fee44 = t292;
    *(uint8_t*)0x7fff001fee43 = t293;
    *(uint8_t*)0x7fff001fee42 = t294;
    *(uint8_t*)0x7fff001fee41 = t295;
    *(uint64_t*)0x7fff001fee40 = v5606;

    // 0x1811c754f: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t296;
    *(uint8_t*)0x7fff001fee7e = t297;
    *(uint8_t*)0x7fff001fee7d = t298;
    *(uint8_t*)0x7fff001fee7c = t299;
    *(uint8_t*)0x7fff001fee7b = t300;
    *(uint8_t*)0x7fff001fee7a = t301;
    *(uint8_t*)0x7fff001fee79 = t302;
    *(uint64_t*)0x7fff001fee78 = v5783;

    // 0x1811c75c3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t303;
    *(uint8_t*)0x7fff001fee0e = t304;
    *(uint8_t*)0x7fff001fee0d = t305;
    *(uint8_t*)0x7fff001fee0c = t306;
    *(uint8_t*)0x7fff001fee0b = t307;
    *(uint8_t*)0x7fff001fee0a = t308;
    *(uint8_t*)0x7fff001fee09 = t309;
    *(uint64_t*)0x7fff001fee08 = v5939;

    // 0x1811c762e: mov qword ptr [rdx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t310;
    *(uint8_t*)0x7fff001feebe = t311;
    *(uint8_t*)0x7fff001feebd = t312;
    *(uint8_t*)0x7fff001feebc = t313;
    *(uint8_t*)0x7fff001feebb = t314;
    *(uint8_t*)0x7fff001feeba = t315;
    *(uint8_t*)0x7fff001feeb9 = t316;
    *(uint64_t*)0x7fff001feeb8 = v6114;

    // 0x1811c76dc: mov qword ptr [rdx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6362;

    // 0x1811c76e3: mov qword ptr [rdx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t317;
    *(uint8_t*)0x7fff001feee6 = t318;
    *(uint8_t*)0x7fff001feee5 = t319;
    *(uint8_t*)0x7fff001feee4 = t320;
    *(uint8_t*)0x7fff001feee3 = t321;
    *(uint8_t*)0x7fff001feee2 = t322;
    *(uint8_t*)0x7fff001feee1 = t323;
    *(uint64_t*)0x7fff001feee0 = v6196;

    // 0x1811c77d4: mov qword ptr [r15 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x60;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x4;
    *(uint64_t*)0x7fff001fef08 = v6665;

    // 0x1811c77df: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t324;
    *(uint8_t*)0x7fff001fef36 = t325;
    *(uint8_t*)0x7fff001fef35 = t326;
    *(uint8_t*)0x7fff001fef34 = t327;
    *(uint8_t*)0x7fff001fef33 = t328;
    *(uint8_t*)0x7fff001fef32 = t329;
    *(uint8_t*)0x7fff001fef31 = t330;
    *(uint64_t*)0x7fff001fef30 = v6686;

    // 0x1811c77f8: mov qword ptr [r15 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6710;

    // 0x1811c782f: mov qword ptr [r15 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xe5;
    *(uint8_t*)0x7fff001fefde = 0x1a;
    *(uint8_t*)0x7fff001fefdd = 0xe7;
    *(uint8_t*)0x7fff001fefdc = 0xb4;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0x6f;
    *(uint64_t*)0x7fff001fefd8 = v6773;

    // 0x1803b5d5d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5d62;

    // 0x1803b5d6a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5d6f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t331;
    *(uint8_t*)0x7fff001feff6 = t332;
    *(uint8_t*)0x7fff001feff5 = t333;
    *(uint8_t*)0x7fff001feff4 = t334;
    *(uint8_t*)0x7fff001feff3 = t335;
    *(uint8_t*)0x7fff001feff2 = t336;
    *(uint8_t*)0x7fff001feff1 = t337;
    *(uint64_t*)0x7fff001feff0 = v6986;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t338;
    *(uint8_t*)0x7fff001fefee = t339;
    *(uint8_t*)0x7fff001fefed = t340;
    *(uint8_t*)0x7fff001fefec = t341;
    *(uint8_t*)0x7fff001fefeb = t342;
    *(uint8_t*)0x7fff001fefea = t343;
    *(uint8_t*)0x7fff001fefe9 = t344;
    *(uint64_t*)0x7fff001fefe8 = v6944;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t345;
    *(uint8_t*)0x7fff001fefe6 = t346;
    *(uint8_t*)0x7fff001fefe5 = t347;
    *(uint8_t*)0x7fff001fefe4 = t348;
    *(uint8_t*)0x7fff001fefe3 = t349;
    *(uint8_t*)0x7fff001fefe2 = t350;
    *(uint8_t*)0x7fff001fefe1 = t351;
    *(uint64_t*)0x7fff001fefe0 = v6978;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6972;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t352;
```
