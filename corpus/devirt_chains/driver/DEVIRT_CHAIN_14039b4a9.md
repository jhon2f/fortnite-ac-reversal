# Devirtualized pseudocode — chain driver_14039b4a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039b4a9` |
| seed | `0x3f2b5956482dfda0` |
| insns_emulated | `1309` |
| expected_insns | `1165` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 1771 |
| stmts after lifting | 2891 |
| constant-only writes before fold | 1955 |
| constant-only writes after fold  | 1955 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1184 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v5878 ^ v5874)
    t2 = (v5880 * v5874)
    t3 = (v5891 >> 0x3c)
    t4 = (v5900 >> 0x20)
    t5 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
    t6 = (v5909 ^ v5887)
    t7 = (v5928 * v5874)
    t8 = (v5941 ^ v5939)
    t9 = (v5945 * v5939)
   t10 = (v5956 >> 0x3c)
   t11 = (v5965 >> 0x20)
   t12 = (v5967 >> (zext<64>(extract<7:0>(v5958)) & 0x3f))
   t13 = (v5974 ^ v5952)
   t14 = (v5981 * v5939)
   t15 = (v5935 ^ v5988)
   t16 = concat(0xd38b4207a5d0fc, ((v6045 == 1) ? 0x1 : 0x0))
   t17 = (v6055 ^ v6053)
   t18 = (v6059 * v6053)
   t19 = (v6070 >> 0x3c)
   t20 = (v6079 >> 0x20)
   t21 = (v6081 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t22 = (v6088 ^ v6066)
   t23 = (v6095 * v6053)
   t24 = (v6102 ^ v5988)
   t25 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v6132)
   t27 = (v6144 ^ v6142)
   t28 = (v6146 * v6142)
   t29 = (v6157 >> 0x3c)
   t30 = (v6166 >> 0x20)
   t31 = (v6168 >> (zext<64>(extract<7:0>(v6159)) & 0x3f))
   t32 = (v6175 ^ v6153)
   t33 = (v6182 * v6142)
   t34 = zext<?>(v6193)
   t35 = concat(extract<63:8>(v6194), (((v6045 == 1) ? 0x1 : 0x0) & ((v6128 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v6194), 0x0)
   t37 = (v6189 ^ v5988)
   t38 = concat(0x0, ((v6232 == 1) ? 0x1 : 0x0))
   t39 = (v6057 ^ v6236)
   t40 = (v6238 * v6236)
   t41 = (v6249 >> 0x3c)
   t42 = (v6258 >> 0x20)
   t43 = (v6260 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
   t44 = (v6267 ^ v6245)
   t45 = (v6274 * v6236)
   t46 = (v6281 ^ v5988)
   t47 = (v6321 + v6313)
   t48 = (v6903 * v6905)
   t49 = (v6907 - v6911)
   t50 = (v6944 * v6905)
   t51 = (v6946 - v6927)
   t52 = (v6905 - v6927)
   t53 = concat(0x0, (((v6232 == 1) ? 0x1 : 0x0) & ((v6045 == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v7097)
   t55 = (v7284 * v7286)
   t56 = (v7288 - v7292)
   t57 = (v7314 * v7286)
   t58 = (v7316 - v7306)
   t59 = (v7286 - v7306)
   t60 = (v7878 * v7880)
   t61 = (v7882 - v7886)
   t62 = (v8054 - v7886)
   t63 = (v8233 * v7880)
   t64 = (v8235 - v8225)
   t65 = (v7880 - v8225)
   t66 = (v8363 + v6285)
   t67 = (v8403 + v8395)
   t68 = (v8766 * v8981)
   t69 = (v8987 >> 0x20)
   t70 = (v8996 >> 0x3c)
   t71 = (v8989 >> (zext<64>(extract<7:0>(v8998)) & 0x3f))
   t72 = (v9005 ^ v8983)
   t73 = (v9014 * v8981)
   t74 = (v9021 ^ v8977)
   t75 = (v9032 * v9025)
   t76 = (v9038 ^ v9034)
   t77 = concat(extract<63:8>(v9040), 0x0)
   t78 = concat(extract<63:8>(v9040), 0x8)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2051)
  t115 = extract<55:48>(v2051)
  t116 = extract<47:40>(v2051)
  t117 = extract<39:32>(v2051)
  t118 = extract<31:24>(v2051)
  t119 = extract<23:16>(v2051)
  t120 = extract<15:8>(v2051)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2403)
  t143 = extract<55:48>(v2403)
  t144 = extract<47:40>(v2403)
  t145 = extract<39:32>(v2403)
  t146 = extract<31:24>(v2403)
  t147 = extract<23:16>(v2403)
  t148 = extract<15:8>(v2403)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v3251)
  t164 = extract<55:48>(v3251)
  t165 = extract<47:40>(v3251)
  t166 = extract<39:32>(v3251)
  t167 = extract<31:24>(v3251)
  t168 = extract<23:16>(v3251)
  t169 = extract<15:8>(v3251)
  t170 = extract<63:56>(v3290)
  t171 = extract<55:48>(v3290)
  t172 = extract<47:40>(v3290)
  t173 = extract<39:32>(v3290)
  t174 = extract<31:24>(v3290)
  t175 = extract<23:16>(v3290)
  t176 = extract<15:8>(v3290)
  t177 = extract<63:56>(v3316)
  t178 = extract<55:48>(v3316)
  t179 = extract<47:40>(v3316)
  t180 = extract<39:32>(v3316)
  t181 = extract<31:24>(v3316)
  t182 = extract<23:16>(v3316)
  t183 = extract<15:8>(v3316)
  t184 = extract<63:56>(v3355)
  t185 = extract<55:48>(v3355)
  t186 = extract<47:40>(v3355)
  t187 = extract<39:32>(v3355)
  t188 = extract<31:24>(v3355)
  t189 = extract<23:16>(v3355)
  t190 = extract<15:8>(v3355)
  t191 = extract<63:56>(v3420)
  t192 = extract<55:48>(v3420)
  t193 = extract<47:40>(v3420)
  t194 = extract<39:32>(v3420)
  t195 = extract<31:24>(v3420)
  t196 = extract<23:16>(v3420)
  t197 = extract<15:8>(v3420)
  t198 = extract<63:56>(v3446)
  t199 = extract<55:48>(v3446)
  t200 = extract<47:40>(v3446)
  t201 = extract<39:32>(v3446)
  t202 = extract<31:24>(v3446)
  t203 = extract<23:16>(v3446)
  t204 = extract<15:8>(v3446)
  t205 = extract<63:56>(v3459)
  t206 = extract<55:48>(v3459)
  t207 = extract<47:40>(v3459)
  t208 = extract<39:32>(v3459)
  t209 = extract<31:24>(v3459)
  t210 = extract<23:16>(v3459)
  t211 = extract<15:8>(v3459)
  t212 = extract<63:56>(v3472)
  t213 = extract<55:48>(v3472)
  t214 = extract<47:40>(v3472)
  t215 = extract<39:32>(v3472)
  t216 = extract<31:24>(v3472)
  t217 = extract<23:16>(v3472)
  t218 = extract<15:8>(v3472)
  t219 = extract<63:56>(v3498)
  t220 = extract<55:48>(v3498)
  t221 = extract<47:40>(v3498)
  t222 = extract<39:32>(v3498)
  t223 = extract<31:24>(v3498)
  t224 = extract<23:16>(v3498)
  t225 = extract<15:8>(v3498)
  t226 = extract<63:56>(v3511)
  t227 = extract<55:48>(v3511)
  t228 = extract<47:40>(v3511)
  t229 = extract<39:32>(v3511)
  t230 = extract<31:24>(v3511)
  t231 = extract<23:16>(v3511)
  t232 = extract<15:8>(v3511)
  t233 = extract<63:56>(v3524)
  t234 = extract<55:48>(v3524)
  t235 = extract<47:40>(v3524)
  t236 = extract<39:32>(v3524)
  t237 = extract<31:24>(v3524)
  t238 = extract<23:16>(v3524)
  t239 = extract<15:8>(v3524)
  t240 = (v6030 - v6037)
  t241 = ((v6045 == 1) ? 0x1 : 0x0)
  t242 = (v6106 - v6113)
  t243 = extract<31:0>(v6130)
  t244 = ((v6128 == 1) ? 0x1 : 0x0)
  t245 = extract<31:0>(v6047)
  t246 = (v6210 - v6217)
  t247 = extract<63:56>(v6285)
  t248 = extract<55:48>(v6285)
  t249 = extract<47:40>(v6285)
  t250 = extract<39:32>(v6285)
  t251 = extract<31:24>(v6285)
  t252 = extract<23:16>(v6285)
  t253 = extract<15:8>(v6285)
  t254 = extract<63:56>(v7028)
  t255 = extract<55:48>(v7028)
  t256 = extract<47:40>(v7028)
  t257 = extract<39:32>(v7028)
  t258 = extract<31:24>(v7028)
  t259 = extract<23:16>(v7028)
  t260 = extract<15:8>(v7028)
  t261 = extract<63:56>(v7362)
  t262 = extract<55:48>(v7362)
  t263 = extract<47:40>(v7362)
  t264 = extract<39:32>(v7362)
  t265 = extract<31:24>(v7362)
  t266 = extract<23:16>(v7362)
  t267 = extract<15:8>(v7362)
  t268 = extract<63:56>(v7447)
  t269 = extract<55:48>(v7447)
  t270 = extract<47:40>(v7447)
  t271 = extract<39:32>(v7447)
  t272 = extract<31:24>(v7447)
  t273 = extract<23:16>(v7447)
  t274 = extract<15:8>(v7447)
  t275 = extract<63:56>(v7574)
  t276 = extract<55:48>(v7574)
  t277 = extract<47:40>(v7574)
  t278 = extract<39:32>(v7574)
  t279 = extract<31:24>(v7574)
  t280 = extract<23:16>(v7574)
  t281 = extract<15:8>(v7574)
  t282 = extract<63:56>(v7863)
  t283 = extract<55:48>(v7863)
  t284 = extract<47:40>(v7863)
  t285 = extract<39:32>(v7863)
  t286 = extract<31:24>(v7863)
  t287 = extract<23:16>(v7863)
  t288 = extract<15:8>(v7863)
  t289 = extract<63:56>(v8015)
  t290 = extract<55:48>(v8015)
  t291 = extract<47:40>(v8015)
  t292 = extract<39:32>(v8015)
  t293 = extract<31:24>(v8015)
  t294 = extract<23:16>(v8015)
  t295 = extract<15:8>(v8015)
  t296 = extract<63:56>(v8068)
  t297 = extract<55:48>(v8068)
  t298 = extract<47:40>(v8068)
  t299 = extract<39:32>(v8068)
  t300 = extract<31:24>(v8068)
  t301 = extract<23:16>(v8068)
  t302 = extract<15:8>(v8068)
  t303 = extract<63:56>(v8105)
  t304 = extract<55:48>(v8105)
  t305 = extract<47:40>(v8105)
  t306 = extract<39:32>(v8105)
  t307 = extract<31:24>(v8105)
  t308 = extract<23:16>(v8105)
  t309 = extract<15:8>(v8105)
  t310 = extract<63:56>(v8171)
  t311 = extract<55:48>(v8171)
  t312 = extract<47:40>(v8171)
  t313 = extract<39:32>(v8171)
  t314 = extract<31:24>(v8171)
  t315 = extract<23:16>(v8171)
  t316 = extract<15:8>(v8171)
  t317 = extract<63:56>(v8206)
  t318 = extract<55:48>(v8206)
  t319 = extract<47:40>(v8206)
  t320 = extract<39:32>(v8206)
  t321 = extract<31:24>(v8206)
  t322 = extract<23:16>(v8206)
  t323 = extract<15:8>(v8206)
  t324 = extract<63:56>(v8281)
  t325 = extract<55:48>(v8281)
  t326 = extract<47:40>(v8281)
  t327 = extract<39:32>(v8281)
  t328 = extract<31:24>(v8281)
  t329 = extract<23:16>(v8281)
  t330 = extract<15:8>(v8281)
  t331 = extract<63:56>(v8746)
  t332 = extract<55:48>(v8746)
  t333 = extract<47:40>(v8746)
  t334 = extract<39:32>(v8746)
  t335 = extract<31:24>(v8746)
  t336 = extract<23:16>(v8746)
  t337 = extract<15:8>(v8746)
  t338 = extract<63:56>(v8722)
  t339 = extract<55:48>(v8722)
  t340 = extract<47:40>(v8722)
  t341 = extract<39:32>(v8722)
  t342 = extract<31:24>(v8722)
  t343 = extract<23:16>(v8722)
  t344 = extract<15:8>(v8722)
  t345 = extract<63:56>(v8744)
  t346 = extract<55:48>(v8744)
  t347 = extract<47:40>(v8744)
  t348 = extract<39:32>(v8744)
  t349 = extract<31:24>(v8744)
  t350 = extract<23:16>(v8744)
  t351 = extract<15:8>(v8744)
  t352 = extract<63:56>(v8730)
  t353 = extract<55:48>(v8730)
  t354 = extract<47:40>(v8730)
  t355 = extract<39:32>(v8730)
  t356 = extract<31:24>(v8730)
  t357 = extract<23:16>(v8730)
  t358 = extract<15:8>(v8730)
  t359 = extract<63:56>(v8762)
  t360 = extract<55:48>(v8762)
  t361 = extract<47:40>(v8762)
  t362 = extract<39:32>(v8762)
  t363 = extract<31:24>(v8762)
  t364 = extract<23:16>(v8762)
  t365 = extract<15:8>(v8762)
  t366 = extract<63:56>(v8760)
  t367 = extract<55:48>(v8760)
  t368 = extract<47:40>(v8760)
  t369 = extract<39:32>(v8760)
  t370 = extract<31:24>(v8760)
  t371 = extract<23:16>(v8760)
  t372 = extract<15:8>(v8760)
  t373 = (v9040 - 0x40)
  t374 = (v9040 - 0x320)
  t375 = extract<63:56>(v8979)
  t376 = extract<55:48>(v8979)
  t377 = extract<47:40>(v8979)
  t378 = extract<39:32>(v8979)
  t379 = extract<31:24>(v8979)
  t380 = extract<23:16>(v8979)
  t381 = extract<15:8>(v8979)
  t382 = extract<63:56>(v9040)
  t383 = extract<55:48>(v9040)
  t384 = extract<47:40>(v9040)
  t385 = extract<39:32>(v9040)
  t386 = extract<31:24>(v9040)
  t387 = extract<23:16>(v9040)
  t388 = extract<15:8>(v9040)
  t389 = extract<63:56>(v8977)
  t390 = extract<55:48>(v8977)
  t391 = extract<47:40>(v8977)
  t392 = extract<39:32>(v8977)
  t393 = extract<31:24>(v8977)
  t394 = extract<23:16>(v8977)
  t395 = extract<15:8>(v8977)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141204eeb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14067b5af: mov rbp, rsp
    rbp = v2783;

    // 0x14067b5b9: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14067b5c1: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14067b5fa: mov r15, rsi
    r15 = v2849;

    // 0x14067b623: mov r8, r11
    r8 = v2855;

    // 0x14067b63e: mov r9, rsi
    r9 = v2930;

    // 0x14067b648: mov r10, r11
    r10 = v2855;

    // 0x14067b6b9: sub rsi, rdx
    rsi = v3093;

    // 0x14067b6bf: add rax, rdx
    rax = v3109;

    // 0x14067b6cd: add rax, rsi
    rax = v3117;

    // 0x14067b6f1: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14067b724: add rdx, rdi
    rdx = v3218;

    // 0x14067b727: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14067b732: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14067b753: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14067b76b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14067b78f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14067b7da: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14067b7e9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14067b7f8: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14067b807: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14067b816: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14067b834: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14067b843: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14067b852: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14067b861: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x14067b895: mov rdi, rdx
    rdi = v3591;

    // 0x14067b8c7: mov rsi, rbx
    rsi = v3670;

    // 0x14067b8d1: imul rsi, r14
    rsi = v3674;

    // 0x14067b91a: mov rax, rbx
    rax = v3670;

    // 0x14067b920: imul rax, r14
    rax = v3798;

    // 0x14067b95a: mov r15, r13
    r15 = v2995;

    // 0x14067b964: mov rax, rbx
    rax = v3670;

    // 0x14067b96a: imul rax, r14
    rax = v3927;

    // 0x14067b988: mov rsi, rax
    rsi = v3978;

    // 0x14067b9b0: mov rax, rbx
    rax = v3670;

    // 0x14067b9b3: mov r9, rbx
    r9 = v3670;

    // 0x14067b9b9: imul rax, r14
    rax = v4063;

    // 0x14067b9d4: mov r13, r11
    r13 = v2855;

    // 0x14067b9e6: mov rsi, rax
    rsi = v4127;

    // 0x14067ba04: mov rdi, r15
    rdi = v3905;

    // 0x14067ba0d: mov rax, rbx
    rax = v3670;

    // 0x14067ba13: imul rax, r14
    rax = v4201;

    // 0x14067ba33: mov rsi, rax
    rsi = v4252;

    // 0x14067ba54: mov rbx, rdi
    rbx = v4183;

    // 0x14067ba5a: mov rsi, r9
    rsi = v4061;

    // 0x14067ba5d: mov rax, r9
    rax = v4061;

    // 0x14067ba63: imul rax, r14
    rax = v4328;

    // 0x14067baa3: mov rax, r9
    rax = v4061;

    // 0x14067baa9: imul rax, r14
    rax = v4452;

    // 0x14067bac9: mov rbx, rax
    rbx = v4503;

    // 0x14067baf6: mov rax, rsi
    rax = v4324;

    // 0x14067bafc: imul rax, r14
    rax = v4577;

    // 0x14067bb04: mov rdx, r13
    rdx = v4101;

    // 0x14067bb59: imul rax, r14
    rax = v4710;

    // 0x14067bb6b: mov rdx, rax
    rdx = v4735;

    // 0x14067bb92: mov r10, rdx
    r10 = v4813;

    // 0x14067bba3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3433;

    // 0x14067bbaa: mov r8, rdx
    r8 = v4835;

    // 0x14067bbad: xor r8, rax
    r8 = v4833;

    // 0x14067bbb4: mov rcx, r8
    rcx = v4846;

    // 0x14067bbbb: mov r13, r8
    r13 = v4846;

    // 0x14067bbcf: imul rcx, r14
    rcx = v4877;

    // 0x14067bbeb: mov r14, rdx
    r14 = v4835;

    // 0x14067bbee: mov r8, rdx
    r8 = v4835;

    // 0x14067bbf1: xor r14, rbx
    r14 = v4911;

    // 0x14067bbf8: mov rcx, r14
    rcx = v4924;

    // 0x14067bbff: mov r10, r14
    r10 = v4924;

    // 0x14067bc13: xor rdx, rdi
    rdx = v4953;

    // 0x14067bc1a: mov rcx, rdx
    rcx = v4962;

    // 0x14067bc21: mov rax, rdx
    rax = v4962;

    // 0x14067bc50: mov r13, rcx
    r13 = v5033;

    // 0x14067bc79: mov rdx, r8
    rdx = v4915;

    // 0x14067bc7c: xor rdx, rax
    rdx = v5079;

    // 0x14067bc83: mov rcx, rdx
    rcx = v5090;

    // 0x14067bc8a: mov r14, rdx
    r14 = v5090;

    // 0x14067bc94: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3778;

    // 0x14067bc98: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3806;

    // 0x14067bcd5: xor r8, rax
    r8 = v5188;

    // 0x14067bcdc: mov rcx, r8
    rcx = v5197;

    // 0x14067bce3: mov rdi, r8
    rdi = v5197;

    // 0x14067bd06: mov rax, qword ptr [rbp - 0x20]
    rax = v3907;

    // 0x14067bd0a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3935;

    // 0x14067bd19: mov rax, qword ptr [rbp - 0x38]
    rax = v4041;

    // 0x14067bd1d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4071;

    // 0x14067bd2f: mov rax, qword ptr [rbp - 0x80]
    rax = v4209;

    // 0x14067bd3e: mov rax, qword ptr [rbp - 0x78]
    rax = v4336;

    // 0x14067bd4d: mov rax, qword ptr [rbp - 0x70]
    rax = v4460;

    // 0x14067bd5c: mov rax, qword ptr [rbp - 0x68]
    rax = v4585;

    // 0x14067bd68: mov rax, qword ptr [rbp - 0x58]
    rax = v4718;

    // 0x14067bd82: mov r8, rax
    r8 = v5376;

    // 0x14067bd93: mov rdi, rdx
    rdi = v5357;

    // 0x14067bd96: xor rdi, rax
    rdi = v5396;

    // 0x14067bd9d: mov rcx, rdi
    rcx = v5407;

    // 0x14067bda4: mov rsi, rdi
    rsi = v5407;

    // 0x14067bdb8: mov r10, rdx
    r10 = v5357;

    // 0x14067bdbb: mov r11, rdx
    r11 = v5357;

    // 0x14067bdbe: xor r10, r9
    r10 = v5436;

    // 0x14067bdc5: mov rcx, r10
    rcx = v5449;

    // 0x14067bdcc: mov rdx, r10
    rdx = v5449;

    // 0x14067bde4: mov r14, r13
    r14 = v5041;

    // 0x14067bdeb: mov rax, qword ptr [rbp - 0x90]
    rax = v2807;

    // 0x14067bdfc: mov r12, rax
    r12 = v5506;

    // 0x14067bdff: mov r8, qword ptr [rbp - 0x28]
    r8 = v2851;

    // 0x14067be14: sub rax, r14
    rax = v5545;

    // 0x14067be39: mov r9, r11
    r9 = v5440;

    // 0x14067be3c: xor r9, rsi
    r9 = v5579;

    // 0x14067be43: mov rcx, r9
    rcx = v5590;

    // 0x14067be4a: mov r10, r9
    r10 = v5590;

    // 0x14067be83: mov rdi, r11
    rdi = v5440;

    // 0x14067be86: xor rdi, rsi
    rdi = v5659;

    // 0x14067be8d: mov rcx, rdi
    rcx = v5681;

    // 0x14067be94: mov r9, rdi
    r9 = v5681;

    // 0x14067bea5: mov rdi, r8
    rdi = v5525;

    // 0x14067bece: mov r9, rsi
    r9 = v5757;

    // 0x14067bedf: mov rdi, r11
    rdi = v5440;

    // 0x14067bee2: xor rdi, rsi
    rdi = v5777;

    // 0x14067bee9: mov rcx, rdi
    rcx = v5788;

    // 0x14067bef0: mov r8, rdi
    r8 = v5788;

    // 0x14067bf08: add rax, r14
    rax = v5502;

    // 0x14067bf0b: mov rcx, r8
    rcx = v5828;

    // 0x14067bf0e: sub rcx, rax
    rcx = v5854;

    // 0x14067bf28: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3524;

    // 0x14067bf2f: mov r8, rdi
    r8 = v5876;

    // 0x14067bf32: xor r8, rsi
    r8 = t1;

    // 0x14067bf35: imul r8, rsi
    r8 = t2;

    // 0x14067bf39: mov rcx, r8
    rcx = v5887;

    // 0x14067bf3c: shr rcx, 0x3c
    rcx = t3;

    // 0x14067bf40: mov rdx, r8
    rdx = v5887;

    // 0x14067bf43: shr rdx, 0x20
    rdx = t4;

    // 0x14067bf47: shr rdx, cl
    rdx = t5;

    // 0x14067bf4e: add r10, rax
    r10 = v5846;

    // 0x14067bf51: xor rdx, r8
    rdx = t6;

    // 0x14067bf54: imul rdx, rsi
    rdx = t7;

    // 0x14067bf62: mov r8, rdi
    r8 = v5876;

    // 0x14067bf65: mov r9, rdi
    r9 = v5876;

    // 0x14067bf68: xor r8, rsi
    r8 = t8;

    // 0x14067bf6b: imul r8, rsi
    r8 = t9;

    // 0x14067bf6f: mov rcx, r8
    rcx = v5952;

    // 0x14067bf72: shr rcx, 0x3c
    rcx = t10;

    // 0x14067bf76: mov rax, r8
    rax = v5952;

    // 0x14067bf79: shr rax, 0x20
    rax = t11;

    // 0x14067bf7d: shr rax, cl
    rax = t12;

    // 0x14067bf80: xor rax, r8
    rax = t13;

    // 0x14067bf83: imul rax, rsi
    rax = t14;

    // 0x14067bf8a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3081;

    // 0x14067bf9e: sub r8, r10
    r8 = v6003;

    // 0x14067bfac: xor rdx, rax
    rdx = t15;

    // 0x14067bfbc: sete bl
    rbx = t16;

    // 0x14067bfcc: mov rsi, r9
    rsi = v5943;

    // 0x14067bfcf: mov r11, r9
    r11 = v5943;

    // 0x14067bfd2: xor rsi, rdx
    rsi = t17;

    // 0x14067bfd5: imul rsi, rdx
    rsi = t18;

    // 0x14067bfd9: mov rcx, rsi
    rcx = v6066;

    // 0x14067bfdc: shr rcx, 0x3c
    rcx = t19;

    // 0x14067bfe0: mov r9, rsi
    r9 = v6066;

    // 0x14067bfe3: shr r9, 0x20
    r9 = t20;

    // 0x14067bfe7: shr r9, cl
    r9 = t21;

    // 0x14067bfea: xor r9, rsi
    r9 = t22;

    // 0x14067bfed: imul r9, rdx
    r9 = t23;

    // 0x14067bff1: xor r9, rax
    r9 = t24;

    // 0x14067c003: sete dl
    rdx = t25;

    // 0x14067c006: mov r14d, edx
    r14 = t26;

    // 0x14067c019: mov rsi, r11
    rsi = v6057;

    // 0x14067c01c: xor rsi, rdx
    rsi = t27;

    // 0x14067c01f: imul rsi, rdx
    rsi = t28;

    // 0x14067c023: mov rcx, rsi
    rcx = v6153;

    // 0x14067c026: shr rcx, 0x3c
    rcx = t29;

    // 0x14067c02a: mov r9, rsi
    r9 = v6153;

    // 0x14067c02d: shr r9, 0x20
    r9 = t30;

    // 0x14067c031: shr r9, cl
    r9 = t31;

    // 0x14067c034: xor r9, rsi
    r9 = t32;

    // 0x14067c037: imul r9, rdx
    r9 = t33;

    // 0x14067c03b: mov edx, ebx
    rdx = t34;

    // 0x14067c03d: and dl, r14b
    rdx = t35;

    // 0x14067c040: and dl, dil
    rdx = t36;

    // 0x14067c043: xor r9, rax
    r9 = t37;

    // 0x14067c056: sete r14b
    r14 = t38;

    // 0x14067c064: xor r11, r9
    r11 = t39;

    // 0x14067c067: imul r11, r9
    r11 = t40;

    // 0x14067c06b: mov rcx, r11
    rcx = v6245;

    // 0x14067c06e: shr rcx, 0x3c
    rcx = t41;

    // 0x14067c072: mov rsi, r11
    rsi = v6245;

    // 0x14067c075: shr rsi, 0x20
    rsi = t42;

    // 0x14067c079: shr rsi, cl
    rsi = t43;

    // 0x14067c07c: xor rsi, r11
    rsi = t44;

    // 0x14067c07f: imul rsi, r9
    rsi = t45;

    // 0x14067c083: xor rsi, rax
    rsi = t46;

    // 0x14067c08a: mov rax, rsi
    rax = v6285;

    // 0x14067c08d: sub rax, r10
    rax = v6303;

    // 0x14067c090: sub rax, r8
    rax = v6305;

    // 0x14067c09d: add r15, rax
    r15 = t47;

    // 0x14067c0bb: mov rsi, r12
    rsi = v5523;

    // 0x14067c0cf: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2805;

    // 0x14067c0d6: mov rbx, rdx
    rbx = v6378;

    // 0x14067c0e0: mov rcx, rbx
    rcx = v6389;

    // 0x14067c0e7: mov r11, rbx
    r11 = v6389;

    // 0x14067c0fb: mov r13, rdx
    r13 = v6378;

    // 0x14067c0fe: mov rdi, rdx
    rdi = v6378;

    // 0x14067c108: mov rcx, r13
    rcx = v6431;

    // 0x14067c10f: mov rdx, r13
    rdx = v6431;

    // 0x14067c116: shr rdx, cl
    rdx = v6446;

    // 0x14067c137: add r13, r10
    r13 = v5920;

    // 0x14067c144: sub rsi, r13
    rsi = v6514;

    // 0x14067c169: mov rbx, rdi
    rbx = v6422;

    // 0x14067c173: mov rcx, rbx
    rcx = v6560;

    // 0x14067c17a: mov r12, rbx
    r12 = v6560;

    // 0x14067c1a9: mov rax, rdi
    rax = v6422;

    // 0x14067c1ac: mov r11, rdi
    r11 = v6422;

    // 0x14067c1b6: mov rcx, rax
    rcx = v6634;

    // 0x14067c1bd: mov r12, rax
    r12 = v6634;

    // 0x14067c1eb: mov rax, r11
    rax = v6625;

    // 0x14067c1f5: mov rcx, rax
    rcx = v6704;

    // 0x14067c1fc: mov r12, rax
    r12 = v6704;

    // 0x14067c206: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4813;

    // 0x14067c20a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4885;

    // 0x14067c223: sub r12, r10
    r12 = v6761;

    // 0x14067c226: sub r12, r8
    r12 = v6768;

    // 0x14067c229: sub r12, r15
    r12 = v6776;

    // 0x14067c22c: sub r12, rsi
    r12 = v6784;

    // 0x14067c23c: add r13, qword ptr [rbp - 0xd0]
    r13 = v3238;

    // 0x14067c243: add r13, rsi
    r13 = v6810;

    // 0x14067c26d: mov rdi, rdx
    rdi = v6858;

    // 0x14067c274: add rcx, rax
    rcx = v6828;

    // 0x14067c277: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x14067c28c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3251;

    // 0x14067c290: imul rax, rdx
    rax = t48;

    // 0x14067c294: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3511;

    // 0x14067c29b: sub rax, rcx
    rax = t49;

    // 0x14067c29e: mov r11, qword ptr [rbp - 0x38]
    r11 = v5376;

    // 0x14067c2a6: add rax, rcx
    rax = v6911;

    // 0x14067c2a9: mov r13, qword ptr [rbp - 0x10]
    r13 = v5757;

    // 0x14067c2ad: or r13, qword ptr [rbp - 0x48]
    r13 = v5527;

    // 0x14067c2bb: imul rcx, rdx
    rcx = t50;

    // 0x14067c2bf: sub rcx, rax
    rcx = t51;

    // 0x14067c2c6: sub rdx, rax
    rdx = t52;

    // 0x14067c2c9: add rax, rcx
    rax = v6927;

    // 0x14067c2cc: sub rdx, rcx
    rdx = v6962;

    // 0x14067c2cf: mov rcx, rdx
    rcx = v6978;

    // 0x14067c2d2: mov r15, qword ptr [rbp - 0x50]
    r15 = v6013;

    // 0x14067c2d6: or r15, qword ptr [rbp - 0x40]
    r15 = v6491;

    // 0x14067c2da: or r15, rdi
    r15 = v6869;

    // 0x14067c2dd: mov rdx, r15
    rdx = v6997;

    // 0x14067c2e0: or rdx, qword ptr [rbp - 0x20]
    rdx = v6333;

    // 0x14067c2ec: add rcx, rax
    rcx = v6970;

    // 0x14067c303: and r14b, byte ptr [rbp - 4]
    r14 = t53;

    // 0x14067c307: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3081;

    // 0x14067c317: mov esi, dword ptr [rbp - 0x94]
    rsi = t54;

    // 0x14067c346: or rcx, rbx
    rcx = v7173;

    // 0x14067c353: imul r9, rcx
    r9 = v7182;

    // 0x14067c361: mov rax, rcx
    rax = v7175;

    // 0x14067c364: mul rdx
    rax = v7188;

    // 0x14067c367: mov rsi, rax
    rsi = v7192;

    // 0x14067c36a: add rdx, r9
    rdx = v7184;

    // 0x14067c387: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3277;

    // 0x14067c392: mov rax, rsi
    rax = v7209;

    // 0x14067c398: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3264;

    // 0x14067c3a3: add rdx, rdi
    rdx = v7242;

    // 0x14067c3a6: add rdx, r9
    rdx = v7229;

    // 0x14067c3bd: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3290;

    // 0x14067c3c4: imul rax, rsi
    rax = t55;

    // 0x14067c3c8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3472;

    // 0x14067c3cf: sub rax, rdx
    rax = t56;

    // 0x14067c3d6: add rax, rdx
    rax = v7292;

    // 0x14067c3e3: imul rdx, rsi
    rdx = t57;

    // 0x14067c3e7: sub rdx, rax
    rdx = t58;

    // 0x14067c3ee: sub rsi, rax
    rsi = t59;

    // 0x14067c3f1: add rax, rdx
    rax = v7306;

    // 0x14067c3f4: sub rsi, rdx
    rsi = v7332;

    // 0x14067c3f7: mov r11, qword ptr [rbp - 0x30]
    r11 = v7006;

    // 0x14067c3ff: add rsi, rax
    rsi = v7340;

    // 0x14067c407: mov rax, qword ptr [rbp - 0x148]
    rax = v3303;

    // 0x14067c40e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5327;

    // 0x14067c415: sub rax, rdx
    rax = v7381;

    // 0x14067c418: or rbx, r11
    rbx = v7173;

    // 0x14067c41b: imul rax, rbx
    rax = v7385;

    // 0x14067c41f: add rax, rdx
    rax = v7400;

    // 0x14067c427: mov rax, qword ptr [rbp - 0x150]
    rax = v3316;

    // 0x14067c42e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5440;

    // 0x14067c432: sub rax, rdx
    rax = v7423;

    // 0x14067c435: imul rax, rbx
    rax = v7427;

    // 0x14067c439: add rax, rdx
    rax = v7435;

    // 0x14067c43c: mov r9, rax
    r9 = v7439;

    // 0x14067c449: imul rsi, rcx
    rsi = v7449;

    // 0x14067c457: mov rax, rcx
    rax = v7175;

    // 0x14067c45a: mul rdx
    rax = v7455;

    // 0x14067c45d: add rdx, rsi
    rdx = v7451;

    // 0x14067c47f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3342;

    // 0x14067c48a: mov r9, qword ptr [rbp - 0x160]
    r9 = v3329;

    // 0x14067c498: add rdx, r9
    rdx = v7511;

    // 0x14067c49b: add rdx, rsi
    rdx = v7505;

    // 0x14067c4a8: mov rax, qword ptr [rbp - 0x168]
    rax = v3355;

    // 0x14067c4af: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5312;

    // 0x14067c4b6: sub rax, rdx
    rax = v7558;

    // 0x14067c4b9: imul rax, rbx
    rax = v7562;

    // 0x14067c4bd: add rax, rdx
    rax = v7570;

    // 0x14067c4da: imul rsi, rbx
    rsi = v7595;

    // 0x14067c4ef: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3381;

    // 0x14067c4f6: sub rdx, r9
    rdx = v7615;

    // 0x14067c4fe: mov rax, qword ptr [rbp - 0x178]
    rax = v3368;

    // 0x14067c505: sbb rax, r10
    rax = v7627;

    // 0x14067c50c: mov r11, rax
    r11 = v7637;

    // 0x14067c50f: mov rax, rcx
    rax = v7175;

    // 0x14067c515: add rdx, r11
    rdx = v7641;

    // 0x14067c518: add rax, r9
    rax = v7613;

    // 0x14067c538: mov r11, qword ptr [rbp - 0x180]
    r11 = v3407;

    // 0x14067c53f: sub r11, rsi
    r11 = v7700;

    // 0x14067c547: mov r10, qword ptr [rbp - 0x188]
    r10 = v3394;

    // 0x14067c54e: sbb r10, r9
    r10 = v7712;

    // 0x14067c559: mov rax, rcx
    rax = v7175;

    // 0x14067c563: add rdx, r10
    rdx = v7740;

    // 0x14067c566: add rax, rsi
    rax = v7698;

    // 0x14067c57c: mov rax, qword ptr [rbp - 0x70]
    rax = v5359;

    // 0x14067c587: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5159;

    // 0x14067c58e: or rcx, qword ptr [rbp - 0x48]
    rcx = v7801;

    // 0x14067c592: or rcx, qword ptr [rbp - 0x20]
    rcx = v7808;

    // 0x14067c596: or rcx, r15
    rcx = v7815;

    // 0x14067c599: or rcx, qword ptr [rbp - 0x10]
    rcx = v7822;

    // 0x14067c5ab: imul rax, rcx
    rax = v7847;

    // 0x14067c5bc: imul rcx, qword ptr [rbp - 0x190]
    rcx = v3420;

    // 0x14067c5d6: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3524;

    // 0x14067c5dd: imul rax, r14
    rax = t60;

    // 0x14067c5e1: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3459;

    // 0x14067c5e8: sub rax, rdi
    rax = t61;

    // 0x14067c5eb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5376;

    // 0x14067c60f: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3433;

    // 0x14067c628: add r9, r11
    r9 = v7914;

    // 0x14067c647: add r10, r11
    r10 = v7942;

    // 0x14067c64e: add r9, r10
    r9 = v7954;

    // 0x14067c651: sub r11, r10
    r11 = v7942;

    // 0x14067c654: mov r8, qword ptr [rbp - 0x30]
    r8 = v7006;

    // 0x14067c65c: add r11, r9
    r11 = v7958;

    // 0x14067c667: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3446;

    // 0x14067c66e: mov r9, qword ptr [rbp - 0x80]
    r9 = v5342;

    // 0x14067c672: sub rsi, r9
    rsi = v7999;

    // 0x14067c675: imul rsi, rbx
    rsi = v8003;

    // 0x14067c679: add rsi, r9
    rsi = v8011;

    // 0x14067c684: mov r10, qword ptr [rbp - 0x28]
    r10 = v6858;

    // 0x14067c688: or r10, qword ptr [rbp - 0x40]
    r10 = v6491;

    // 0x14067c690: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3537;

    // 0x14067c697: sub r9, rdi
    r9 = t62;

    // 0x14067c69e: add r9, rdi
    r9 = v7886;

    // 0x14067c6a1: mov r10, rdi
    r10 = v7886;

    // 0x14067c6ac: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3472;

    // 0x14067c6b3: mov r9, qword ptr [rbp - 0x118]
    r9 = v5282;

    // 0x14067c6ba: sub rsi, r9
    rsi = v8089;

    // 0x14067c6bd: imul rsi, rbx
    rsi = v8093;

    // 0x14067c6c1: add rsi, r9
    rsi = v8101;

    // 0x14067c6d6: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8124;

    // 0x14067c6f8: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3498;

    // 0x14067c6ff: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5265;

    // 0x14067c706: sub rsi, rdi
    rsi = v8155;

    // 0x14067c709: imul rsi, rbx
    rsi = v8159;

    // 0x14067c70d: add rsi, rdi
    rsi = v8167;

    // 0x14067c718: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3511;

    // 0x14067c71f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5297;

    // 0x14067c726: sub rsi, rdi
    rsi = v8190;

    // 0x14067c729: imul rsi, rbx
    rsi = v8194;

    // 0x14067c72d: add rsi, rdi
    rsi = v8202;

    // 0x14067c738: add rax, r10
    rax = v8076;

    // 0x14067c745: imul rsi, r14
    rsi = t63;

    // 0x14067c749: sub rsi, rax
    rsi = t64;

    // 0x14067c74c: mov rdx, r13
    rdx = v6937;

    // 0x14067c753: sub r14, rax
    r14 = t65;

    // 0x14067c756: add rax, rsi
    rax = v8225;

    // 0x14067c759: sub r14, rsi
    r14 = v8253;

    // 0x14067c760: add r14, rax
    r14 = v8261;

    // 0x14067c76b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3238;

    // 0x14067c772: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5013;

    // 0x14067c77c: mov r8, qword ptr [rbp - 0x60]
    r8 = v6737;

    // 0x14067c79a: mov r14, qword ptr [rbp - 0x90]
    r14 = v2807;

    // 0x14067c7a4: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3177;

    // 0x14067c7cb: add rax, qword ptr [rbp - 0x68]
    rax = t66;

    // 0x14067c7cf: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6013;

    // 0x14067c7d7: sub rax, r10
    rax = v8381;

    // 0x14067c7e4: add r11, rax
    r11 = t67;

    // 0x14067c7e7: mov rax, qword ptr [rbp - 0x20]
    rax = v6333;

    // 0x14067c7ef: or rax, rbx
    rax = v8389;

    // 0x14067c806: sub rbx, r9
    rbx = v8439;

    // 0x14067c816: add r9, rdi
    r9 = v8304;

    // 0x14067c82a: add rbx, r14
    rbx = v8475;

    // 0x14067c835: add r10, r8
    r10 = v8336;

    // 0x14067c845: add r8, r11
    r8 = v8516;

    // 0x14067c863: add rsi, r8
    rsi = v8355;

    // 0x14067c878: add rsi, r15
    rsi = v8576;

    // 0x14067c87f: sub r15, rsi
    r15 = v7910;

    // 0x14067c88c: add r8, r15
    r8 = v8598;

    // 0x14067c893: sub r15, r8
    r15 = v8590;

    // 0x14067c8a0: add rax, r15
    rax = v8620;

    // 0x14067c8a8: add rcx, r13
    rcx = v8343;

    // 0x14067c8ab: add rcx, rsi
    rcx = v8634;

    // 0x14067c8ae: add rcx, r8
    rcx = v8642;

    // 0x14067c8b1: add rcx, rax
    rcx = v8650;

    // 0x14067c8cc: pop rbp
    rbp = v2057;

    // 0x14046c5aa: mov rsp, r12
    rsp = v6890;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7028;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7362;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7404;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7447;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7574;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7863;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7980;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8015;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8068;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8105;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8140;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8171;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8206;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8281;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8716;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8766;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8710;

    // 0x14001ac3d: imul rdx, rax
    rdx = t68;

    // 0x14001ac41: mov r15, rdx
    r15 = v8983;

    // 0x14001ac44: shr r15, 0x20
    r15 = t69;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8983;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t70;

    // 0x14001ac4f: shr r15, cl
    r15 = t71;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t72;

    // 0x14001ac5f: imul r15, rax
    r15 = t73;

    // 0x14001ac63: xor r15, rbx
    r15 = t74;

    // 0x14001ac70: imul rax, r15
    rax = t75;

    // 0x14001ac7e: xor r8, rax
    r8 = t76;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9054;

    // 0x14027c200: mov rax, rcx
    rax = v9056;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t77;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t78;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t86;
    *(uint8_t*)0x7fff001fee76 = t87;
    *(uint8_t*)0x7fff001fee75 = t88;
    *(uint8_t*)0x7fff001fee74 = t89;
    *(uint8_t*)0x7fff001fee73 = t90;
    *(uint8_t*)0x7fff001fee72 = t91;
    *(uint8_t*)0x7fff001fee71 = t92;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t93;
    *(uint8_t*)0x7fff001fee96 = t94;
    *(uint8_t*)0x7fff001fee95 = t95;
    *(uint8_t*)0x7fff001fee94 = t96;
    *(uint8_t*)0x7fff001fee93 = t97;
    *(uint8_t*)0x7fff001fee92 = t98;
    *(uint8_t*)0x7fff001fee91 = t99;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t100;
    *(uint8_t*)0x7fff001feece = t101;
    *(uint8_t*)0x7fff001feecd = t102;
    *(uint8_t*)0x7fff001feecc = t103;
    *(uint8_t*)0x7fff001feecb = t104;
    *(uint8_t*)0x7fff001feeca = t105;
    *(uint8_t*)0x7fff001feec9 = t106;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t114;
    *(uint8_t*)0x7fff001fef2e = t115;
    *(uint8_t*)0x7fff001fef2d = t116;
    *(uint8_t*)0x7fff001fef2c = t117;
    *(uint8_t*)0x7fff001fef2b = t118;
    *(uint8_t*)0x7fff001fef2a = t119;
    *(uint8_t*)0x7fff001fef29 = t120;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t121;
    *(uint8_t*)0x7fff001fef3e = t122;
    *(uint8_t*)0x7fff001fef3d = t123;
    *(uint8_t*)0x7fff001fef3c = t124;
    *(uint8_t*)0x7fff001fef3b = t125;
    *(uint8_t*)0x7fff001fef3a = t126;
    *(uint8_t*)0x7fff001fef39 = t127;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t128;
    *(uint8_t*)0x7fff001fef46 = t129;
    *(uint8_t*)0x7fff001fef45 = t130;
    *(uint8_t*)0x7fff001fef44 = t131;
    *(uint8_t*)0x7fff001fef43 = t132;
    *(uint8_t*)0x7fff001fef42 = t133;
    *(uint8_t*)0x7fff001fef41 = t134;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t142;
    *(uint8_t*)0x7fff001fef96 = t143;
    *(uint8_t*)0x7fff001fef95 = t144;
    *(uint8_t*)0x7fff001fef94 = t145;
    *(uint8_t*)0x7fff001fef93 = t146;
    *(uint8_t*)0x7fff001fef92 = t147;
    *(uint8_t*)0x7fff001fef91 = t148;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t149;
    *(uint8_t*)0x7fff001fef9e = t150;
    *(uint8_t*)0x7fff001fef9d = t151;
    *(uint8_t*)0x7fff001fef9c = t152;
    *(uint8_t*)0x7fff001fef9b = t153;
    *(uint8_t*)0x7fff001fef9a = t154;
    *(uint8_t*)0x7fff001fef99 = t155;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t156;
    *(uint8_t*)0x7fff001fefb6 = t157;
    *(uint8_t*)0x7fff001fefb5 = t158;
    *(uint8_t*)0x7fff001fefb4 = t159;
    *(uint8_t*)0x7fff001fefb3 = t160;
    *(uint8_t*)0x7fff001fefb2 = t161;
    *(uint8_t*)0x7fff001fefb1 = t162;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039b4c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141204efc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141204f0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141204f1f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14067b5ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14067b5e0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfdaa30a4065ba6cd;

    // 0x14067b5f3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfdaa30a4065ba6ce;

    // 0x14067b62f: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x14f7dd6;

    // 0x14067b634: cmp edx, esi
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067b652: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067b67d: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x14067b690: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14067b6a5: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb822f4ad14f3ff0c;

    // 0x14067b6c6: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3081;

    // 0x14067b6da: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0xe;
    *(uint8_t*)0x7fff001feda6 = 0xe2;
    *(uint8_t*)0x7fff001feda5 = 0x84;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0xc6;
    *(uint8_t*)0x7fff001feda2 = 0xdd;
    *(uint8_t*)0x7fff001feda1 = 0x99;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x14067b6f9: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v3177;

    // 0x14067b72b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0xa8;
    *(uint8_t*)0x7fff001fed63 = 0x2d;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x5d;
    *(uint64_t*)0x7fff001fed60 = v3238;

    // 0x14067b737: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t163;
    *(uint8_t*)0x7fff001fee06 = t164;
    *(uint8_t*)0x7fff001fee05 = t165;
    *(uint8_t*)0x7fff001fee04 = t166;
    *(uint8_t*)0x7fff001fee03 = t167;
    *(uint8_t*)0x7fff001fee02 = t168;
    *(uint8_t*)0x7fff001fee01 = t169;
    *(uint64_t*)0x7fff001fee00 = v3251;

    // 0x14067b740: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3264;

    // 0x14067b74c: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3277;

    // 0x14067b758: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t170;
    *(uint8_t*)0x7fff001fecf6 = t171;
    *(uint8_t*)0x7fff001fecf5 = t172;
    *(uint8_t*)0x7fff001fecf4 = t173;
    *(uint8_t*)0x7fff001fecf3 = t174;
    *(uint8_t*)0x7fff001fecf2 = t175;
    *(uint8_t*)0x7fff001fecf1 = t176;
    *(uint64_t*)0x7fff001fecf0 = v3290;

    // 0x14067b764: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3303;

    // 0x14067b770: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t177;
    *(uint8_t*)0x7fff001fece6 = t178;
    *(uint8_t*)0x7fff001fece5 = t179;
    *(uint8_t*)0x7fff001fece4 = t180;
    *(uint8_t*)0x7fff001fece3 = t181;
    *(uint8_t*)0x7fff001fece2 = t182;
    *(uint8_t*)0x7fff001fece1 = t183;
    *(uint64_t*)0x7fff001fece0 = v3316;

    // 0x14067b77c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3329;

    // 0x14067b788: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3342;

    // 0x14067b797: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t184;
    *(uint8_t*)0x7fff001fecce = t185;
    *(uint8_t*)0x7fff001feccd = t186;
    *(uint8_t*)0x7fff001feccc = t187;
    *(uint8_t*)0x7fff001feccb = t188;
    *(uint8_t*)0x7fff001fecca = t189;
    *(uint8_t*)0x7fff001fecc9 = t190;
    *(uint64_t*)0x7fff001fecc8 = v3355;

    // 0x14067b7a6: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3368;

    // 0x14067b7b5: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3381;

    // 0x14067b7c4: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3394;

    // 0x14067b7d3: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3407;

    // 0x14067b7e2: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t191;
    *(uint8_t*)0x7fff001feca6 = t192;
    *(uint8_t*)0x7fff001feca5 = t193;
    *(uint8_t*)0x7fff001feca4 = t194;
    *(uint8_t*)0x7fff001feca3 = t195;
    *(uint8_t*)0x7fff001feca2 = t196;
    *(uint8_t*)0x7fff001feca1 = t197;
    *(uint64_t*)0x7fff001feca0 = v3420;

    // 0x14067b7f1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3433;

    // 0x14067b800: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t198;
    *(uint8_t*)0x7fff001fec8e = t199;
    *(uint8_t*)0x7fff001fec8d = t200;
    *(uint8_t*)0x7fff001fec8c = t201;
    *(uint8_t*)0x7fff001fec8b = t202;
    *(uint8_t*)0x7fff001fec8a = t203;
    *(uint8_t*)0x7fff001fec89 = t204;
    *(uint64_t*)0x7fff001fec88 = v3446;

    // 0x14067b80f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t205;
    *(uint8_t*)0x7fff001fec9e = t206;
    *(uint8_t*)0x7fff001fec9d = t207;
    *(uint8_t*)0x7fff001fec9c = t208;
    *(uint8_t*)0x7fff001fec9b = t209;
    *(uint8_t*)0x7fff001fec9a = t210;
    *(uint8_t*)0x7fff001fec99 = t211;
    *(uint64_t*)0x7fff001fec98 = v3459;

    // 0x14067b81e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t212;
    *(uint8_t*)0x7fff001fed6e = t213;
    *(uint8_t*)0x7fff001fed6d = t214;
    *(uint8_t*)0x7fff001fed6c = t215;
    *(uint8_t*)0x7fff001fed6b = t216;
    *(uint8_t*)0x7fff001fed6a = t217;
    *(uint8_t*)0x7fff001fed69 = t218;
    *(uint64_t*)0x7fff001fed68 = v3472;

    // 0x14067b82d: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3485;

    // 0x14067b83c: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t219;
    *(uint8_t*)0x7fff001fec7e = t220;
    *(uint8_t*)0x7fff001fec7d = t221;
    *(uint8_t*)0x7fff001fec7c = t222;
    *(uint8_t*)0x7fff001fec7b = t223;
    *(uint8_t*)0x7fff001fec7a = t224;
    *(uint8_t*)0x7fff001fec79 = t225;
    *(uint64_t*)0x7fff001fec78 = v3498;

    // 0x14067b84b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t226;
    *(uint8_t*)0x7fff001fed76 = t227;
    *(uint8_t*)0x7fff001fed75 = t228;
    *(uint8_t*)0x7fff001fed74 = t229;
    *(uint8_t*)0x7fff001fed73 = t230;
    *(uint8_t*)0x7fff001fed72 = t231;
    *(uint8_t*)0x7fff001fed71 = t232;
    *(uint64_t*)0x7fff001fed70 = v3511;

    // 0x14067b85a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t233;
    *(uint8_t*)0x7fff001fed8e = t234;
    *(uint8_t*)0x7fff001fed8d = t235;
    *(uint8_t*)0x7fff001fed8c = t236;
    *(uint8_t*)0x7fff001fed8b = t237;
    *(uint8_t*)0x7fff001fed8a = t238;
    *(uint8_t*)0x7fff001fed89 = t239;
    *(uint64_t*)0x7fff001fed88 = v3524;

    // 0x14067b869: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xcc;
    *(uint8_t*)0x7fff001fec96 = 0x22;
    *(uint8_t*)0x7fff001fec95 = 0xa6;
    *(uint8_t*)0x7fff001fec94 = 0xb7;
    *(uint8_t*)0x7fff001fec93 = 0x32;
    *(uint8_t*)0x7fff001fec92 = 0x12;
    *(uint8_t*)0x7fff001fec91 = 0x7d;
    *(uint64_t*)0x7fff001fec90 = v3537;

    // 0x14067b87a: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v3230;

    // 0x14067b88b: cmp eax, edx
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067b8a1: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067b8e7: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x100;

    // 0x14067b8ff: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067b916: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3778;

    // 0x14067b924: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3806;

    // 0x14067b932: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x118;

    // 0x14067b946: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067b960: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3907;

    // 0x14067b96e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3935;

    // 0x14067b97f: cmp edi, eax
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067b994: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067b9ac: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4041;

    // 0x14067b9bd: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4071;

    // 0x14067b9c9: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14067b9dc: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067b9f2: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067ba17: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4209;

    // 0x14067ba29: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067ba3f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067ba67: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4336;

    // 0x14067ba78: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x138;

    // 0x14067ba8c: cmp edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067baad: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4460;

    // 0x14067babf: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x24ef000;

    // 0x14067bad5: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x14f7dd6;

    // 0x14067bb00: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4585;

    // 0x14067bb07: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x2c;
    *(uint8_t*)0x7fff001fed26 = 0x75;
    *(uint8_t*)0x7fff001fed25 = 0x3d;
    *(uint8_t*)0x7fff001fed24 = 0xf7;
    *(uint8_t*)0x7fff001fed23 = 0x5a;
    *(uint8_t*)0x7fff001fed22 = 0x4e;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v4101;

    // 0x14067bb17: cmp esi, edi
    *(bytes<0>*)<sym> = 0x148;

    // 0x14067bb2e: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067bb5d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4718;

    // 0x14067bb69: cmp eax, edi
    *(bytes<0>*)<sym> = 0x150;

    // 0x14067bb7c: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14067bb95: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4813;

    // 0x14067bbd3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xd3;
    *(uint8_t*)0x7fff001fed4e = 0x8b;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0xd0;
    *(uint8_t*)0x7fff001fed49 = 0xfc;
    *(uint64_t*)0x7fff001fed48 = v4885;

    // 0x14067bc3c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0xf4;
    *(uint8_t*)0x7fff001fed0e = 0xb4;
    *(uint8_t*)0x7fff001fed0d = 0x6;
    *(uint8_t*)0x7fff001fed0c = 0x2a;
    *(uint8_t*)0x7fff001fed0b = 0x8b;
    *(uint8_t*)0x7fff001fed0a = 0xbd;
    *(uint8_t*)0x7fff001fed09 = 0xe5;
    *(uint64_t*)0x7fff001fed08 = v5013;

    // 0x14067bc68: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5066;

    // 0x14067bcbd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5159;

    // 0x14067bd03: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcc12538ac34a9de1;

    // 0x14067bd12: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5265;

    // 0x14067bd28: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5282;

    // 0x14067bd37: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5297;

    // 0x14067bd46: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5312;

    // 0x14067bd55: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5327;

    // 0x14067bd64: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5342;

    // 0x14067bd73: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5359;

    // 0x14067bd85: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5376;

    // 0x14067be06: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5527;

    // 0x14067be7f: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5440;

    // 0x14067beb8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6e0f4378e186151;

    // 0x14067bed1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5757;

    // 0x14067bf04: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xa3;
    *(uint8_t*)0x7fff001fedbe = 0x60;
    *(uint8_t*)0x7fff001fedbd = 0x52;
    *(uint8_t*)0x7fff001fedbc = 0x96;
    *(uint8_t*)0x7fff001fedbb = 0x30;
    *(uint8_t*)0x7fff001fedba = 0xde;
    *(uint8_t*)0x7fff001fedb9 = 0x1b;
    *(uint64_t*)0x7fff001fedb8 = v5828;

    // 0x14067bfa4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6013;

    // 0x14067bfb9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x14067bfbf: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t241;
    *(uint8_t*)0x7fff001fee2c = t241;

    // 0x14067c000: cmp r9, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x14067c006: mov r14d, edx
    *(bytes<0>*)<sym> = t243;

    // 0x14067c009: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t244;
    *(uint32_t*)0x7fff001fed9c = t243;

    // 0x14067c03b: mov edx, ebx
    *(bytes<0>*)<sym> = t245;

    // 0x14067c053: cmp r9, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x14067c086: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v6285;

    // 0x14067c0a6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6333;

    // 0x14067c0be: cmp r12, rax
    *(bytes<0>*)<sym> = 0x69ca2cb69e4dbda8;

    // 0x14067c12f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6491;

    // 0x14067c158: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59d3ef40da890ae5;

    // 0x14067c198: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe5df3918be1dc61a;

    // 0x14067c1db: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcc2ec5b98d2c3455;

    // 0x14067c215: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6737;

    // 0x14067c270: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6858;

    // 0x14067c27e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x76;
    *(uint8_t*)0x7fff001fee46 = 0xf8;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0x59;
    *(uint64_t*)0x7fff001fee40 = v6882;

    // 0x14067c2e4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7006;

    // 0x14067c2ef: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v7028;

    // 0x14067c317: mov esi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t243;

    // 0x14067c3a9: mov qword ptr [r12 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v7235;

    // 0x14067c3ae: mov qword ptr [r12 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v7254;

    // 0x14067c402: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v7362;

    // 0x14067c422: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7404;

    // 0x14067c47a: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v7447;

    // 0x14067c49e: mov qword ptr [r12 + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v7515;

    // 0x14067c4a3: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7528;

    // 0x14067c4c0: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
    *(uint64_t*)0x7fff001feec8 = v7574;

    // 0x14067c51e: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7603;

    // 0x14067c526: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7658;

    // 0x14067c551: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7666;

    // 0x14067c56c: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7752;

    // 0x14067c574: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7760;

    // 0x14067c59d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7829;

    // 0x14067c5c4: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v7863;

    // 0x14067c65f: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7980;

    // 0x14067c67c: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v8015;

    // 0x14067c68c: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8036;

    // 0x14067c6a4: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
    *(uint64_t*)0x7fff001fef40 = v8068;

    // 0x14067c6c4: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
    *(uint64_t*)0x7fff001fef60 = v8105;

    // 0x14067c6f0: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8140;

    // 0x14067c710: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v8171;

    // 0x14067c730: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v8206;

    // 0x14067c763: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
    *(uint64_t*)0x7fff001fefb0 = v8281;

    // 0x14067c82d: mov qword ptr [r12 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v8487;

    // 0x14067c848: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v8524;

    // 0x14067c866: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v8557;

    // 0x14046c5ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x14046c5b2;

    // 0x14046c5ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x14046c5be;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t331;
    *(uint8_t*)0x7fff001feff6 = t332;
    *(uint8_t*)0x7fff001feff5 = t333;
    *(uint8_t*)0x7fff001feff4 = t334;
    *(uint8_t*)0x7fff001feff3 = t335;
    *(uint8_t*)0x7fff001feff2 = t336;
    *(uint8_t*)0x7fff001feff1 = t337;
    *(uint64_t*)0x7fff001feff0 = v8746;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t338;
    *(uint8_t*)0x7fff001fefee = t339;
    *(uint8_t*)0x7fff001fefed = t340;
    *(uint8_t*)0x7fff001fefec = t341;
    *(uint8_t*)0x7fff001fefeb = t342;
    *(uint8_t*)0x7fff001fefea = t343;
    *(uint8_t*)0x7fff001fefe9 = t344;
    *(uint64_t*)0x7fff001fefe8 = v8722;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t345;
    *(uint8_t*)0x7fff001fefe6 = t346;
    *(uint8_t*)0x7fff001fefe5 = t347;
    *(uint8_t*)0x7fff001fefe4 = t348;
    *(uint8_t*)0x7fff001fefe3 = t349;
    *(uint8_t*)0x7fff001fefe2 = t350;
    *(uint8_t*)0x7fff001fefe1 = t351;
    *(uint64_t*)0x7fff001fefe0 = v8744;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8720;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t352;
    *(uint8_t*)0x7fff001fefd6 = t353;
    *(uint8_t*)0x7fff001fefd5 = t354;
    *(uint8_t*)0x7fff001fefd4 = t355;
    *(uint8_t*)0x7fff001fefd3 = t356;
    *(uint8_t*)0x7fff001fefd2 = t357;
    *(uint8_t*)0x7fff001fefd1 = t358;
    *(uint64_t*)0x7fff001fefd0 = v8730;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t359;
    *(uint8_t*)0x7fff001fefce = t360;
    *(uint8_t*)0x7fff001fefcd = t361;
    *(uint8_t*)0x7fff001fefcc = t362;
    *(uint8_t*)0x7fff001fefcb = t363;
    *(uint8_t*)0x7fff001fefca = t364;
    *(uint8_t*)0x7fff001fefc9 = t365;
    *(uint64_t*)0x7fff001fefc8 = v8762;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t366;
    *(uint8_t*)0x7fff001fefc6 = t367;
    *(uint8_t*)0x7fff001fefc5 = t368;
    *(uint8_t*)0x7fff001fefc4 = t369;
    *(uint8_t*)0x7fff001fefc3 = t370;
    *(uint8_t*)0x7fff001fefc2 = t371;
    *(uint8_t*)0x7fff001fefc1 = t372;
    *(uint64_t*)0x7fff001fefc0 = v8760;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t373;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t374;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
    *(uint64_t*)0x7fff001fee90 = v8979;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v9081;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t382;
    *(uint8_t*)0x7fff001fee7e = t383;
    *(uint8_t*)0x7fff001fee7d = t384;
    *(uint8_t*)0x7fff001fee7c = t385;
    *(uint8_t*)0x7fff001fee7b = t386;
    *(uint8_t*)0x7fff001fee7a = t387;
    *(uint8_t*)0x7fff001fee79 = t388;
    *(uint64_t*)0x7fff001fee78 = v9040;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9083;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9056;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9077;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v8977;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
