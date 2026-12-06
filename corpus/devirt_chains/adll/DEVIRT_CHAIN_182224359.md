# Devirtualized pseudocode — chain adll_182224359

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182224359` |
| seed | `0xa7a92af148a689f4` |
| insns_emulated | `1044` |
| expected_insns | `953` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 915 |
| raw mem_writes | 1322 |
| stmts after lifting | 2237 |
| constant-only writes before fold | 1365 |
| constant-only writes after fold  | 1365 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x9c4c11a2ae073560
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2897 - v2835)
    t2 = (v3355 - v2805)
    t3 = (v3563 + v3570)
    t4 = (v3572 - v3543)
    t5 = (v3588 + v3580)
    t6 = (v3611 + v3617)
    t7 = (v3840 + v3570)
    t8 = (v3847 - v3831)
    t9 = (v3874 + v3866)
   t10 = (v3892 - v3884)
   t11 = (v3908 + v3900)
   t12 = (v3884 + v3831)
   t13 = (v3926 + v3918)
   t14 = (v2895 - v2833)
   t15 = (v4008 - v3974)
   t16 = (v4026 - v4022)
   t17 = (v4042 + v4034)
   t18 = (v3974 + v2833)
   t19 = (v4054 + v4022)
   t20 = (v4983 ^ v4979)
   t21 = (v4985 * v4979)
   t22 = (v4996 >> 0x3c)
   t23 = (v5005 >> 0x20)
   t24 = (v5007 >> (zext<64>(extract<7:0>(v4998)) & 0x3f))
   t25 = (v5014 ^ v4992)
   t26 = (v5033 * v4979)
   t27 = (v5046 ^ v5044)
   t28 = (v5048 * v5044)
   t29 = (v5059 >> 0x3c)
   t30 = (v5068 >> 0x20)
   t31 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
   t32 = (v5077 ^ v5055)
   t33 = (v5084 * v5044)
   t34 = (v5040 ^ v5091)
   t35 = (v5104 ^ v5102)
   t36 = (v5106 * v5102)
   t37 = (v5117 >> 0x3c)
   t38 = (v5126 >> 0x20)
   t39 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t40 = (v5142 ^ v5095)
   t41 = (v5135 ^ v5113)
   t42 = (v5151 * v5102)
   t43 = (v5158 ^ v5091)
   t44 = (v5169 ^ v5162)
   t45 = (v5171 | v5144)
   t46 = concat(0x0, ((v5219 == 1) ? 0x1 : 0x0))
   t47 = (v5232 ^ v5230)
   t48 = (v5234 * v5230)
   t49 = (v5245 >> 0x3c)
   t50 = (v5254 >> 0x20)
   t51 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t52 = (v5263 ^ v5241)
   t53 = (v5270 * v5230)
   t54 = (v5277 ^ v5091)
   t55 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
   t56 = (v5326 ^ v5324)
   t57 = (v5328 * v5324)
   t58 = (v5339 >> 0x3c)
   t59 = (v5348 >> 0x20)
   t60 = (v5350 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
   t61 = (v5357 ^ v5335)
   t62 = (v5364 * v5324)
   t63 = (v5371 ^ v5091)
   t64 = (v5382 - v5025)
   t65 = (v5400 + v5392)
   t66 = (v5972 - v2805)
   t67 = (v5982 + v5974)
   t68 = (v6035 - v6033)
   t69 = (v6045 + v6037)
   t70 = (v6047 - v6079)
   t71 = (v5964 - v6079)
   t72 = (v6136 - v6033)
   t73 = (v6160 + v6152)
   t74 = (v6378 - v6376)
   t75 = (v5375 - v6403)
   t76 = (v6430 + v6422)
   t77 = (v6451 - v6453)
   t78 = (v6469 - v6453)
   t79 = (v6539 - v2835)
   t80 = (v6565 + v6541)
   t81 = (v6696 - v6376)
   t82 = (v6698 - v6706)
   t83 = (v6694 + v6742)
   t84 = -(v6742)
   t85 = (v7009 - v7011)
   t86 = (v7031 + v7023)
   t87 = (v6541 + v7150)
   t88 = (v7001 - v7296)
   t89 = (v7298 - v3543)
   t90 = (v7344 + v7336)
   t91 = (v7296 + v3617)
   t92 = (v7484 - v7464)
   t93 = (v7516 + v7514)
   t94 = (v7537 - v7526)
   t95 = (v7557 + v7526)
   t96 = (v7956 * v7855)
   t97 = extract<127:64>((0x8b49c41cd1dd4635 * zext<?>(v7855)))
   t98 = extract<63:0>(bvudiv(concat(v7959, v7958), 0x0))
   t99 = extract<63:0>(bvurem(concat(v7959, v7958), 0x0))
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2050)
  t136 = extract<55:48>(v2050)
  t137 = extract<47:40>(v2050)
  t138 = extract<39:32>(v2050)
  t139 = extract<31:24>(v2050)
  t140 = extract<23:16>(v2050)
  t141 = extract<15:8>(v2050)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2058)
  t150 = extract<55:48>(v2058)
  t151 = extract<47:40>(v2058)
  t152 = extract<39:32>(v2058)
  t153 = extract<31:24>(v2058)
  t154 = extract<23:16>(v2058)
  t155 = extract<15:8>(v2058)
  t156 = extract<63:56>(v2057)
  t157 = extract<55:48>(v2057)
  t158 = extract<47:40>(v2057)
  t159 = extract<39:32>(v2057)
  t160 = extract<31:24>(v2057)
  t161 = extract<23:16>(v2057)
  t162 = extract<15:8>(v2057)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2820)
  t178 = extract<55:48>(v2820)
  t179 = extract<47:40>(v2820)
  t180 = extract<39:32>(v2820)
  t181 = extract<31:24>(v2820)
  t182 = extract<23:16>(v2820)
  t183 = extract<15:8>(v2820)
  t184 = extract<63:56>(v2835)
  t185 = extract<55:48>(v2835)
  t186 = extract<47:40>(v2835)
  t187 = extract<39:32>(v2835)
  t188 = extract<31:24>(v2835)
  t189 = extract<23:16>(v2835)
  t190 = extract<15:8>(v2835)
  t191 = extract<63:56>(v2848)
  t192 = extract<55:48>(v2848)
  t193 = extract<47:40>(v2848)
  t194 = extract<39:32>(v2848)
  t195 = extract<31:24>(v2848)
  t196 = extract<23:16>(v2848)
  t197 = extract<15:8>(v2848)
  t198 = extract<63:56>(v2861)
  t199 = extract<55:48>(v2861)
  t200 = extract<47:40>(v2861)
  t201 = extract<39:32>(v2861)
  t202 = extract<31:24>(v2861)
  t203 = extract<23:16>(v2861)
  t204 = extract<15:8>(v2861)
  t205 = extract<63:56>(v2911)
  t206 = extract<55:48>(v2911)
  t207 = extract<47:40>(v2911)
  t208 = extract<39:32>(v2911)
  t209 = extract<31:24>(v2911)
  t210 = extract<23:16>(v2911)
  t211 = extract<15:8>(v2911)
  t212 = extract<63:56>(v2937)
  t213 = extract<55:48>(v2937)
  t214 = extract<47:40>(v2937)
  t215 = extract<39:32>(v2937)
  t216 = extract<31:24>(v2937)
  t217 = extract<23:16>(v2937)
  t218 = extract<15:8>(v2937)
  t219 = extract<63:56>(v2950)
  t220 = extract<55:48>(v2950)
  t221 = extract<47:40>(v2950)
  t222 = extract<39:32>(v2950)
  t223 = extract<31:24>(v2950)
  t224 = extract<23:16>(v2950)
  t225 = extract<15:8>(v2950)
  t226 = extract<63:56>(v2805)
  t227 = extract<55:48>(v2805)
  t228 = extract<47:40>(v2805)
  t229 = extract<39:32>(v2805)
  t230 = extract<31:24>(v2805)
  t231 = extract<23:16>(v2805)
  t232 = extract<15:8>(v2805)
  t233 = extract<63:56>(v3590)
  t234 = extract<55:48>(v3590)
  t235 = extract<47:40>(v3590)
  t236 = extract<39:32>(v3590)
  t237 = extract<31:24>(v3590)
  t238 = extract<23:16>(v3590)
  t239 = extract<15:8>(v3590)
  t240 = extract<63:56>(v3636)
  t241 = extract<55:48>(v3636)
  t242 = extract<47:40>(v3636)
  t243 = extract<39:32>(v3636)
  t244 = extract<31:24>(v3636)
  t245 = extract<23:16>(v3636)
  t246 = extract<15:8>(v3636)
  t247 = extract<63:56>(v3847)
  t248 = extract<55:48>(v3847)
  t249 = extract<47:40>(v3847)
  t250 = extract<39:32>(v3847)
  t251 = extract<31:24>(v3847)
  t252 = extract<23:16>(v3847)
  t253 = extract<15:8>(v3847)
  t254 = extract<63:56>(v3940)
  t255 = extract<55:48>(v3940)
  t256 = extract<47:40>(v3940)
  t257 = extract<39:32>(v3940)
  t258 = extract<31:24>(v3940)
  t259 = extract<23:16>(v3940)
  t260 = extract<15:8>(v3940)
  t261 = extract<63:56>(v4118)
  t262 = extract<55:48>(v4118)
  t263 = extract<47:40>(v4118)
  t264 = extract<39:32>(v4118)
  t265 = extract<31:24>(v4118)
  t266 = extract<23:16>(v4118)
  t267 = extract<15:8>(v4118)
  t268 = (v5281 - v5288)
  t269 = extract<63:56>(v5984)
  t270 = extract<55:48>(v5984)
  t271 = extract<47:40>(v5984)
  t272 = extract<39:32>(v5984)
  t273 = extract<31:24>(v5984)
  t274 = extract<23:16>(v5984)
  t275 = extract<15:8>(v5984)
  t276 = extract<63:56>(v6079)
  t277 = extract<55:48>(v6079)
  t278 = extract<47:40>(v6079)
  t279 = extract<39:32>(v6079)
  t280 = extract<31:24>(v6079)
  t281 = extract<23:16>(v6079)
  t282 = extract<15:8>(v6079)
  t283 = extract<63:56>(v6098)
  t284 = extract<55:48>(v6098)
  t285 = extract<47:40>(v6098)
  t286 = extract<39:32>(v6098)
  t287 = extract<31:24>(v6098)
  t288 = extract<23:16>(v6098)
  t289 = extract<15:8>(v6098)
  t290 = extract<63:56>(v6162)
  t291 = extract<55:48>(v6162)
  t292 = extract<47:40>(v6162)
  t293 = extract<39:32>(v6162)
  t294 = extract<31:24>(v6162)
  t295 = extract<23:16>(v6162)
  t296 = extract<15:8>(v6162)
  t297 = extract<63:56>(v6388)
  t298 = extract<55:48>(v6388)
  t299 = extract<47:40>(v6388)
  t300 = extract<39:32>(v6388)
  t301 = extract<31:24>(v6388)
  t302 = extract<23:16>(v6388)
  t303 = extract<15:8>(v6388)
  t304 = extract<63:56>(v6432)
  t305 = extract<55:48>(v6432)
  t306 = extract<47:40>(v6432)
  t307 = extract<39:32>(v6432)
  t308 = extract<31:24>(v6432)
  t309 = extract<23:16>(v6432)
  t310 = extract<15:8>(v6432)
  t311 = extract<63:56>(v6479)
  t312 = extract<55:48>(v6479)
  t313 = extract<47:40>(v6479)
  t314 = extract<39:32>(v6479)
  t315 = extract<31:24>(v6479)
  t316 = extract<23:16>(v6479)
  t317 = extract<15:8>(v6479)
  t318 = extract<63:56>(v6567)
  t319 = extract<55:48>(v6567)
  t320 = extract<47:40>(v6567)
  t321 = extract<39:32>(v6567)
  t322 = extract<31:24>(v6567)
  t323 = extract<23:16>(v6567)
  t324 = extract<15:8>(v6567)
  t325 = extract<63:56>(v6708)
  t326 = extract<55:48>(v6708)
  t327 = extract<47:40>(v6708)
  t328 = extract<39:32>(v6708)
  t329 = extract<31:24>(v6708)
  t330 = extract<23:16>(v6708)
  t331 = extract<15:8>(v6708)
  t332 = extract<63:56>(v6750)
  t333 = extract<55:48>(v6750)
  t334 = extract<47:40>(v6750)
  t335 = extract<39:32>(v6750)
  t336 = extract<31:24>(v6750)
  t337 = extract<23:16>(v6750)
  t338 = extract<15:8>(v6750)
  t339 = extract<63:56>(v7045)
  t340 = extract<55:48>(v7045)
  t341 = extract<47:40>(v7045)
  t342 = extract<39:32>(v7045)
  t343 = extract<31:24>(v7045)
  t344 = extract<23:16>(v7045)
  t345 = extract<15:8>(v7045)
  t346 = extract<63:56>(v7194)
  t347 = extract<55:48>(v7194)
  t348 = extract<47:40>(v7194)
  t349 = extract<39:32>(v7194)
  t350 = extract<31:24>(v7194)
  t351 = extract<23:16>(v7194)
  t352 = extract<15:8>(v7194)
  t353 = extract<63:56>(v7390)
  t354 = extract<55:48>(v7390)
  t355 = extract<47:40>(v7390)
  t356 = extract<39:32>(v7390)
  t357 = extract<31:24>(v7390)
  t358 = extract<23:16>(v7390)
  t359 = extract<15:8>(v7390)
  t360 = extract<63:56>(v7443)
  t361 = extract<55:48>(v7443)
  t362 = extract<47:40>(v7443)
  t363 = extract<39:32>(v7443)
  t364 = extract<31:24>(v7443)
  t365 = extract<23:16>(v7443)
  t366 = extract<15:8>(v7443)
  t367 = extract<63:56>(v7573)
  t368 = extract<55:48>(v7573)
  t369 = extract<47:40>(v7573)
  t370 = extract<39:32>(v7573)
  t371 = extract<31:24>(v7573)
  t372 = extract<23:16>(v7573)
  t373 = extract<15:8>(v7573)
  t374 = extract<63:56>(v7785)
  t375 = extract<55:48>(v7785)
  t376 = extract<47:40>(v7785)
  t377 = extract<39:32>(v7785)
  t378 = extract<31:24>(v7785)
  t379 = extract<23:16>(v7785)
  t380 = extract<15:8>(v7785)
  t381 = extract<63:56>(v7775)
  t382 = extract<55:48>(v7775)
  t383 = extract<47:40>(v7775)
  t384 = extract<39:32>(v7775)
  t385 = extract<31:24>(v7775)
  t386 = extract<23:16>(v7775)
  t387 = extract<15:8>(v7775)
  t388 = extract<63:56>(v7741)
  t389 = extract<55:48>(v7741)
  t390 = extract<47:40>(v7741)
  t391 = extract<39:32>(v7741)
  t392 = extract<31:24>(v7741)
  t393 = extract<23:16>(v7741)
  t394 = extract<15:8>(v7741)
  t395 = (v7797 & v7916)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x180054672: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18226a198: mov rbp, rsp
    rbp = v2770;

    // 0x18226a1a2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18226a1ad: mov r15, qword ptr [r12 + 8]
    r15 = v2056;

    // 0x18226a1be: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18226a1ca: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x18226a1cf: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x18226a1db: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x18226a1e7: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x18226a1f3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x18226a214: mov rax, rsi
    rax = v2895;

    // 0x18226a217: sub rax, rdi
    rax = t1;

    // 0x18226a21e: mov r8, qword ptr [r12 + 0x130]
    r8 = v2057;

    // 0x18226a22a: mov r8, qword ptr [r12 + 0x148]
    r8 = v2484;

    // 0x18226a239: mov r8, qword ptr [r12 + 0x160]
    r8 = v2048;

    // 0x18226a245: mov r8, qword ptr [r12 + 0x168]
    r8 = v2051;

    // 0x18226a254: mov r8, qword ptr [r12 + 0x188]
    r8 = v2598;

    // 0x18226a263: mov r14, qword ptr [r12 + 0x190]
    r14 = v2652;

    // 0x18226a277: mov r8, rdi
    r8 = v2978;

    // 0x18226a289: mov r9, r8
    r9 = v3015;

    // 0x18226a290: or rax, r9
    rax = v2982;

    // 0x18226a293: mov r9, rdi
    r9 = v2978;

    // 0x18226a2bf: or r8, rax
    r8 = v3074;

    // 0x18226a2ef: mov r10, rdi
    r10 = v2978;

    // 0x18226a30a: or rdi, r11
    rdi = v3143;

    // 0x18226a314: mov r9, rsi
    r9 = v2895;

    // 0x18226a31a: add r8, rdi
    r8 = v3090;

    // 0x18226a31d: sub r9, rdi
    r9 = v3201;

    // 0x18226a35a: imul r11, rax
    r11 = v3253;

    // 0x18226a386: mov r10, r8
    r10 = v3308;

    // 0x18226a39d: mov rdi, rsi
    rdi = v2895;

    // 0x18226a3a7: sub rdi, r15
    rdi = t2;

    // 0x18226a3ae: imul r8, rax
    r8 = v3347;

    // 0x18226a3e7: mov rbx, rcx
    rbx = v2874;

    // 0x18226a3fa: imul r9, rax
    r9 = v3454;

    // 0x18226a3fe: mov r8, rsi
    r8 = v2895;

    // 0x18226a428: add rdi, r10
    rdi = v3521;

    // 0x18226a44c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2861;

    // 0x18226a450: add r8, r11
    r8 = t3;

    // 0x18226a453: sub r8, rcx
    r8 = t4;

    // 0x18226a460: add r9, r8
    r9 = t5;

    // 0x18226a46a: mov r8, r9
    r8 = v3590;

    // 0x18226a46d: imul r8, rax
    r8 = v3609;

    // 0x18226a485: add r8, r9
    r8 = t6;

    // 0x18226a4c0: imul rdi, rax
    rdi = v3685;

    // 0x18226a50e: sub r8, r9
    r8 = v3775;

    // 0x18226a521: add rdi, r9
    rdi = v3801;

    // 0x18226a528: add rdi, r10
    rdi = v3809;

    // 0x18226a545: add r9, r11
    r9 = t7;

    // 0x18226a54f: sub r9, r8
    r9 = t8;

    // 0x18226a55c: add r10, r9
    r10 = t9;

    // 0x18226a55f: imul r10, rax
    r10 = v3876;

    // 0x18226a563: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2963;

    // 0x18226a56a: mov r9, r15
    r9 = v3888;

    // 0x18226a570: sub r9, r10
    r9 = t10;

    // 0x18226a57d: add r11, r9
    r11 = t11;

    // 0x18226a580: add r10, r8
    r10 = t12;

    // 0x18226a58d: add r8, r10
    r8 = t13;

    // 0x18226a594: add r8, r11
    r8 = v3928;

    // 0x18226a5d3: sub rsi, r13
    rsi = t14;

    // 0x18226a5d6: mov r8, rdx
    r8 = v2893;

    // 0x18226a5dd: imul r9, rax
    r9 = v4000;

    // 0x18226a5e1: sub rsi, rdi
    rsi = t15;

    // 0x18226a5e4: sub rsi, r9
    rsi = t16;

    // 0x18226a5f1: add r10, rsi
    r10 = t17;

    // 0x18226a5f4: mov rcx, qword ptr [r8 + r13]
    rcx = v3405;

    // 0x18226a5f8: add rdi, r13
    rdi = t18;

    // 0x18226a5fb: add rdi, r9
    rdi = t19;

    // 0x18226a5fe: mov r11, rdi
    r11 = v4062;

    // 0x18226a60b: mov r9, rcx
    r9 = v4052;

    // 0x18226a60e: mov rdi, rcx
    rdi = v4052;

    // 0x18226a618: mov rcx, r9
    rcx = v4085;

    // 0x18226a61f: mov r8, r9
    r8 = v4085;

    // 0x18226a62d: add r11, r10
    r11 = v4070;

    // 0x18226a645: mov r9, rdi
    r9 = v4076;

    // 0x18226a64f: mov rcx, r9
    rcx = v4159;

    // 0x18226a656: mov r14, r9
    r14 = v4159;

    // 0x18226a66a: mov r11, rdi
    r11 = v4076;

    // 0x18226a674: mov rcx, r11
    rcx = v4199;

    // 0x18226a67b: mov rbx, r11
    rbx = v4199;

    // 0x18226a6d1: mov r11, rdi
    r11 = v4076;

    // 0x18226a6db: mov rcx, r11
    rcx = v4336;

    // 0x18226a6e2: mov rbx, r11
    rbx = v4336;

    // 0x18226a720: mov r10, rdi
    r10 = v4076;

    // 0x18226a72a: mov rcx, r10
    rcx = v4439;

    // 0x18226a731: mov r11, r10
    r11 = v4439;

    // 0x18226a738: shr r11, cl
    r11 = v4454;

    // 0x18226a76d: mov r10, r15
    r10 = v3888;

    // 0x18226a770: xor r10, r8
    r10 = v4525;

    // 0x18226a777: mov rcx, r10
    rcx = v4536;

    // 0x18226a77e: mov r9, r10
    r9 = v4536;

    // 0x18226a7a2: mov r11, r15
    r11 = v3888;

    // 0x18226a7a5: mov r14, r15
    r14 = v3888;

    // 0x18226a7a8: xor r11, r8
    r11 = v4594;

    // 0x18226a7af: mov rcx, r11
    rcx = v4607;

    // 0x18226a7b6: mov r10, r11
    r10 = v4607;

    // 0x18226a7bd: shr r10, cl
    r10 = v4622;

    // 0x18226a7e1: mov r11, r15
    r11 = v3888;

    // 0x18226a7e4: xor r11, r9
    r11 = v4663;

    // 0x18226a7eb: mov rcx, r11
    rcx = v4674;

    // 0x18226a7f2: mov rbx, r11
    rbx = v4674;

    // 0x18226a819: mov r15, qword ptr [rbp - 8]
    r15 = v3442;

    // 0x18226a82a: sub r11, rsi
    r11 = v4745;

    // 0x18226a834: imul r11, rdi
    r11 = v4747;

    // 0x18226a84a: mov r8, r14
    r8 = v4598;

    // 0x18226a84d: xor r8, rax
    r8 = v4788;

    // 0x18226a854: mov rcx, r8
    rcx = v4799;

    // 0x18226a85b: mov r9, r8
    r9 = v4799;

    // 0x18226a889: mov r8, rcx
    r8 = v4862;

    // 0x18226a89a: mov r9, r14
    r9 = v4598;

    // 0x18226a89d: xor r9, rax
    r9 = v4882;

    // 0x18226a8a4: mov rcx, r9
    rcx = v4893;

    // 0x18226a8ab: mov rdi, r9
    rdi = v4893;

    // 0x18226a8c3: add r11, rsi
    r11 = v4768;

    // 0x18226a8c6: mov rcx, rdi
    rcx = v4933;

    // 0x18226a8e3: mov rax, qword ptr [rbp - 0x40]
    rax = v2911;

    // 0x18226a8e7: mov r10, rax
    r10 = v4981;

    // 0x18226a8ea: xor r10, rsi
    r10 = t20;

    // 0x18226a8ed: imul r10, rsi
    r10 = t21;

    // 0x18226a8f1: mov rcx, r10
    rcx = v4992;

    // 0x18226a8f4: shr rcx, 0x3c
    rcx = t22;

    // 0x18226a8f8: mov r9, r10
    r9 = v4992;

    // 0x18226a8fb: shr r9, 0x20
    r9 = t23;

    // 0x18226a8ff: shr r9, cl
    r9 = t24;

    // 0x18226a906: add rdi, r11
    rdi = v4951;

    // 0x18226a909: xor r9, r10
    r9 = t25;

    // 0x18226a90c: imul r9, rsi
    r9 = t26;

    // 0x18226a91a: mov r11, rax
    r11 = v4981;

    // 0x18226a91d: xor r11, r10
    r11 = t27;

    // 0x18226a920: imul r11, r10
    r11 = t28;

    // 0x18226a924: mov rcx, r11
    rcx = v5055;

    // 0x18226a927: shr rcx, 0x3c
    rcx = t29;

    // 0x18226a92b: mov rsi, r11
    rsi = v5055;

    // 0x18226a92e: shr rsi, 0x20
    rsi = t30;

    // 0x18226a932: shr rsi, cl
    rsi = t31;

    // 0x18226a935: xor rsi, r11
    rsi = t32;

    // 0x18226a938: imul rsi, r10
    rsi = t33;

    // 0x18226a93c: xor r9, rsi
    r9 = t34;

    // 0x18226a949: mov r11, rax
    r11 = v4981;

    // 0x18226a94c: xor r11, r10
    r11 = t35;

    // 0x18226a94f: imul r11, r10
    r11 = t36;

    // 0x18226a953: mov rcx, r11
    rcx = v5113;

    // 0x18226a956: shr rcx, 0x3c
    rcx = t37;

    // 0x18226a95a: mov rbx, r11
    rbx = v5113;

    // 0x18226a95d: shr rbx, 0x20
    rbx = t38;

    // 0x18226a961: shr rbx, cl
    rbx = t39;

    // 0x18226a96e: xor rcx, r9
    rcx = t40;

    // 0x18226a971: xor rbx, r11
    rbx = t41;

    // 0x18226a974: imul rbx, r10
    rbx = t42;

    // 0x18226a978: xor rbx, rsi
    rbx = t43;

    // 0x18226a985: xor r9, rbx
    r9 = t44;

    // 0x18226a9a6: or r9, rcx
    r9 = t45;

    // 0x18226a9a9: sete bl
    rbx = t46;

    // 0x18226a9b8: mov r9, rax
    r9 = v4981;

    // 0x18226a9bb: xor r9, rdx
    r9 = t47;

    // 0x18226a9be: imul r9, rdx
    r9 = t48;

    // 0x18226a9c2: mov rcx, r9
    rcx = v5241;

    // 0x18226a9c5: shr rcx, 0x3c
    rcx = t49;

    // 0x18226a9c9: mov r10, r9
    r10 = v5241;

    // 0x18226a9cc: shr r10, 0x20
    r10 = t50;

    // 0x18226a9d0: shr r10, cl
    r10 = t51;

    // 0x18226a9d3: xor r10, r9
    r10 = t52;

    // 0x18226a9d6: imul r10, rdx
    r10 = t53;

    // 0x18226a9da: xor r10, rsi
    r10 = t54;

    // 0x18226a9ef: sete dl
    rdx = t55;

    // 0x18226a9f7: mov rbx, rdx
    rbx = v5304;

    // 0x18226aa08: mov r9, rax
    r9 = v4981;

    // 0x18226aa0b: xor r9, rdx
    r9 = t56;

    // 0x18226aa0e: imul r9, rdx
    r9 = t57;

    // 0x18226aa12: mov rcx, r9
    rcx = v5335;

    // 0x18226aa15: shr rcx, 0x3c
    rcx = t58;

    // 0x18226aa19: mov r15, r9
    r15 = v5335;

    // 0x18226aa1c: shr r15, 0x20
    r15 = t59;

    // 0x18226aa20: shr r15, cl
    r15 = t60;

    // 0x18226aa23: xor r15, r9
    r15 = t61;

    // 0x18226aa26: imul r15, rdx
    r15 = t62;

    // 0x18226aa2a: xor r15, rsi
    r15 = t63;

    // 0x18226aa2d: mov rcx, r15
    rcx = v5375;

    // 0x18226aa30: sub rcx, rdi
    rcx = t64;

    // 0x18226aa33: sub rcx, r11
    rcx = v5384;

    // 0x18226aa40: add rdx, rcx
    rdx = t65;

    // 0x18226aa4d: mov rax, r14
    rax = v4598;

    // 0x18226aa50: xor r14, r10
    r14 = v5410;

    // 0x18226aa57: mov rcx, r14
    rcx = v5421;

    // 0x18226aa5e: mov r9, r14
    r9 = v5421;

    // 0x18226aa79: mov r13, rax
    r13 = v5412;

    // 0x18226aa7c: xor r13, r12
    r13 = v5461;

    // 0x18226aa83: mov rcx, r13
    rcx = v5472;

    // 0x18226aa8a: mov rsi, r13
    rsi = v5472;

    // 0x18226aabc: mov r8, rax
    r8 = v5412;

    // 0x18226aabf: mov r10, rax
    r10 = v5412;

    // 0x18226aac2: xor r10, r9
    r10 = v5539;

    // 0x18226aac9: mov rcx, r10
    rcx = v5552;

    // 0x18226aad0: mov r12, r10
    r12 = v5552;

    // 0x18226aaf5: mov rbx, qword ptr [rbp - 8]
    rbx = v3442;

    // 0x18226aafc: mov rax, qword ptr [rbp - 0x20]
    rax = v3753;

    // 0x18226ab07: add r9, rdi
    r9 = v5025;

    // 0x18226ab3a: mov rax, r8
    rax = v5541;

    // 0x18226ab3d: xor rax, r12
    rax = v5678;

    // 0x18226ab44: mov rcx, rax
    rcx = v5689;

    // 0x18226ab4b: mov r13, rax
    r13 = v5689;

    // 0x18226ab76: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4118;

    // 0x18226ab93: mov r12, rcx
    r12 = v5769;

    // 0x18226aba7: mov r14, r8
    r14 = v5541;

    // 0x18226abaa: xor r14, rax
    r14 = v5789;

    // 0x18226abb1: mov rcx, r14
    rcx = v5800;

    // 0x18226abb8: mov r8, r14
    r8 = v5800;

    // 0x18226abd3: mov rax, r8
    rax = v5840;

    // 0x18226abd9: sub rax, r11
    rax = v5860;

    // 0x18226abdc: sub rax, rdx
    rax = v5868;

    // 0x18226abdf: sub rax, r10
    rax = v5876;

    // 0x18226abf6: add r9, r10
    r9 = v5902;

    // 0x18226ac0a: add rax, rcx
    rax = v5920;

    // 0x18226ac1e: mov rdi, rbx
    rdi = v5612;

    // 0x18226ac24: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2924;

    // 0x18226ac2e: mov rcx, rax
    rcx = v5964;

    // 0x18226ac31: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t66;

    // 0x18226ac42: add rdx, rcx
    rdx = t67;

    // 0x18226ac6a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3543;

    // 0x18226ac71: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2937;

    // 0x18226ac75: sub rcx, rsi
    rcx = t68;

    // 0x18226ac82: add r8, rcx
    r8 = t69;

    // 0x18226ac85: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4565;

    // 0x18226ac8c: mov rcx, r12
    rcx = v6055;

    // 0x18226ac93: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3590;

    // 0x18226ac9a: sub rdx, rcx
    rdx = v6063;

    // 0x18226ac9d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4755;

    // 0x18226aca1: imul rdx, rbx
    rdx = v6065;

    // 0x18226aca5: add rdx, rcx
    rdx = v6075;

    // 0x18226acaf: sub r8, rdx
    r8 = t70;

    // 0x18226acb6: mov rcx, r8
    rcx = v6098;

    // 0x18226acb9: mov r13, qword ptr [rbp - 0x50]
    r13 = v4862;

    // 0x18226acc8: sub rax, rdx
    rax = t71;

    // 0x18226accb: sub rax, rsi
    rax = t72;

    // 0x18226acce: sub rax, rcx
    rax = v6144;

    // 0x18226acdb: add rcx, rax
    rcx = t73;

    // 0x18226ace2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4301;

    // 0x18226acea: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4250;

    // 0x18226acf1: mov rax, qword ptr [rbp - 0x70]
    rax = v4933;

    // 0x18226ad0f: mov rax, rdi
    rax = v5953;

    // 0x18226ad2f: mov rax, r12
    rax = v6055;

    // 0x18226ad43: mov rcx, r13
    rcx = v6119;

    // 0x18226ad4d: mov rdi, r13
    rdi = v6119;

    // 0x18226ad5a: add rax, rsi
    rax = v6284;

    // 0x18226ad5d: imul rax, rbx
    rax = v6286;

    // 0x18226ad7d: or rdi, rbx
    rdi = v6073;

    // 0x18226ad84: mov rax, qword ptr [rbp - 0x28]
    rax = v4399;

    // 0x18226ad8b: or rax, r8
    rax = v6362;

    // 0x18226ad8e: mov r12, qword ptr [rbp - 0x98]
    r12 = v2950;

    // 0x18226ad95: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4076;

    // 0x18226ad99: sub rcx, r12
    rcx = t74;

    // 0x18226ad9c: imul rax, rcx
    rax = v6380;

    // 0x18226ada4: add r14, rdx
    r14 = v6190;

    // 0x18226adab: sub r15, r14
    r15 = t75;

    // 0x18226adb8: add rax, r15
    rax = t76;

    // 0x18226adbf: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2820;

    // 0x18226adc6: mov rax, qword ptr [rbp - 0xf0]
    rax = v2807;

    // 0x18226adcd: sub rcx, rax
    rcx = t77;

    // 0x18226add0: mov r14, r11
    r14 = v6271;

    // 0x18226add7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2861;

    // 0x18226addb: sub rbx, rax
    rbx = t78;

    // 0x18226adde: sub rbx, r14
    rbx = v6471;

    // 0x18226ade5: mov r15, qword ptr [rbp - 0x68]
    r15 = v5197;

    // 0x18226aded: sub rcx, r14
    rcx = v6455;

    // 0x18226adf0: sub rcx, rbx
    rcx = v6504;

    // 0x18226adf3: mov r13, qword ptr [rbp - 0x58]
    r13 = v5304;

    // 0x18226ae02: mov rdi, r9
    rdi = v5962;

    // 0x18226ae05: mov rcx, r9
    rcx = v5962;

    // 0x18226ae08: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t79;

    // 0x18226ae0f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2848;

    // 0x18226ae16: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5750;

    // 0x18226ae1d: sub rdx, r9
    rdx = v6549;

    // 0x18226ae24: mov rax, qword ptr [rbp - 0x20]
    rax = v6014;

    // 0x18226ae28: lea r8, [rax + rcx]
    r8 = t80;

    // 0x18226ae36: sub rax, r9
    rax = v6580;

    // 0x18226ae39: sub rax, r11
    rax = v6588;

    // 0x18226ae48: sub rdx, r9
    rdx = v6553;

    // 0x18226ae56: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6162;

    // 0x18226ae62: mov rax, qword ptr [rbp - 0x18]
    rax = v6098;

    // 0x18226ae66: sub rax, qword ptr [rbp - 0xb0]
    rax = v6661;

    // 0x18226ae6d: sub rax, rdx
    rax = v6663;

    // 0x18226ae78: mov rdx, r12
    rdx = v6376;

    // 0x18226ae7b: mov rax, qword ptr [rbp - 0x40]
    rax = v2911;

    // 0x18226ae7f: sub rax, r12
    rax = t81;

    // 0x18226ae82: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6388;

    // 0x18226ae86: sub rax, rdi
    rax = t82;

    // 0x18226ae95: add rdi, rax
    rdi = v6706;

    // 0x18226ae98: add rdx, rdi
    rdx = t83;

    // 0x18226aea2: neg rdi
    rdi = t84;

    // 0x18226aead: mov rax, qword ptr [rbp - 8]
    rax = v6432;

    // 0x18226aeb9: sub rsi, qword ptr [rbp - 0x38]
    rsi = v6309;

    // 0x18226aed5: sub rsi, rdx
    rsi = v6809;

    // 0x18226aeed: or r13, r15
    r13 = v6498;

    // 0x18226aef0: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5840;

    // 0x18226aefb: sub rdx, rax
    rdx = v6884;

    // 0x18226af0b: mov r8, rax
    r8 = v6902;

    // 0x18226af0e: sub rsi, rdi
    rsi = v6842;

    // 0x18226af1e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5645;

    // 0x18226af29: sub rsi, r15
    rsi = v6912;

    // 0x18226af39: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5769;

    // 0x18226af50: or rdx, rdi
    rdx = v6930;

    // 0x18226af53: mov r12, qword ptr [rbp - 0x110]
    r12 = v5984;

    // 0x18226af5e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2924;

    // 0x18226af68: mov r8, r10
    r8 = v7001;

    // 0x18226af6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v2805;

    // 0x18226af72: sub r8, rax
    r8 = t85;

    // 0x18226af75: lea rdi, [r12 + rax]
    rdi = v7011;

    // 0x18226af79: sub r8, r12
    r8 = v7013;

    // 0x18226af86: add rax, r8
    rax = t86;

    // 0x18226af8d: add rax, rdi
    rax = v7021;

    // 0x18226af90: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x18226af97: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5932;

    // 0x18226afa7: mov rax, qword ptr [rbp - 0xf0]
    rax = v2807;

    // 0x18226afae: add rax, r14
    rax = v7079;

    // 0x18226afb1: add rax, rbx
    rax = v7081;

    // 0x18226afb4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6479;

    // 0x18226afb8: sub rdi, rbx
    rdi = v7097;

    // 0x18226afbb: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6522;

    // 0x18226afc2: add rax, r8
    rax = v7089;

    // 0x18226afc5: sub rdi, r8
    rdi = v7099;

    // 0x18226afcc: add rdi, rax
    rdi = v7109;

    // 0x18226afe2: mov r8, qword ptr [rbp - 0x108]
    r8 = v6567;

    // 0x18226afed: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2835;

    // 0x18226aff4: add rdi, r8
    rdi = v7164;

    // 0x18226aff7: add rcx, rax
    rcx = t87;

    // 0x18226affa: sub rcx, r8
    rcx = v7174;

    // 0x18226b001: add rcx, rdi
    rcx = v7166;

    // 0x18226b00c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5750;

    // 0x18226b013: add r9, rcx
    r9 = v7221;

    // 0x18226b016: sub rax, rcx
    rax = v7213;

    // 0x18226b019: sub rax, r11
    rax = v7231;

    // 0x18226b01c: sub rax, qword ptr [rbp - 0x20]
    rax = v7239;

    // 0x18226b020: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6629;

    // 0x18226b027: add r9, rcx
    r9 = v7255;

    // 0x18226b02a: sub rax, rcx
    rax = v7247;

    // 0x18226b031: add rax, r9
    rax = v7257;

    // 0x18226b039: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6079;

    // 0x18226b040: sub r10, rcx
    r10 = t88;

    // 0x18226b043: sub r10, qword ptr [rbp - 0xd8]
    r10 = t89;

    // 0x18226b04a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6121;

    // 0x18226b051: sub r10, rsi
    r10 = v7306;

    // 0x18226b054: mov r8, qword ptr [rbp - 0x10]
    r8 = v6646;

    // 0x18226b058: sub r10, r8
    r10 = v7316;

    // 0x18226b05b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6679;

    // 0x18226b05f: sub r10, rdi
    r10 = v7326;

    // 0x18226b06c: add rax, r10
    rax = t90;

    // 0x18226b06f: add rcx, qword ptr [rbp - 0x148]
    rcx = t91;

    // 0x18226b076: add rcx, rsi
    rcx = v7354;

    // 0x18226b079: add rcx, r8
    rcx = v7362;

    // 0x18226b07c: add rcx, rdi
    rcx = v7370;

    // 0x18226b083: add rcx, rax
    rcx = v7378;

    // 0x18226b08e: mov rax, qword ptr [rbp - 0x40]
    rax = v6708;

    // 0x18226b092: sub rax, qword ptr [rbp - 0x50]
    rax = v7409;

    // 0x18226b096: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6750;

    // 0x18226b09d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6777;

    // 0x18226b0a1: add rcx, rsi
    rcx = v7419;

    // 0x18226b0a4: sub rax, rsi
    rax = v7411;

    // 0x18226b0ab: add rax, rcx
    rax = v7423;

    // 0x18226b0b6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2963;

    // 0x18226b0bd: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3308;

    // 0x18226b0d4: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3847;

    // 0x18226b0db: sub rdi, rsi
    rdi = t92;

    // 0x18226b0e8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4565;

    // 0x18226b0f7: sub rdi, rsi
    rdi = v7486;

    // 0x18226b0fa: mov r8, rdi
    r8 = v7506;

    // 0x18226b107: add rdi, r8
    rdi = t93;

    // 0x18226b10a: imul rdi, qword ptr [rbp - 0x70]
    rdi = v7518;

    // 0x18226b10f: or rdx, r13
    rdx = v6875;

    // 0x18226b112: sub rax, rsi
    rax = v7476;

    // 0x18226b115: sub rax, rdi
    rax = t94;

    // 0x18226b11c: add rsi, qword ptr [rbp - 0x158]
    rsi = v3386;

    // 0x18226b123: add rsi, rdi
    rsi = t95;

    // 0x18226b126: add rsi, rax
    rsi = v7565;

    // 0x18226b131: mov rax, qword ptr [rbp - 0x30]
    rax = v6403;

    // 0x18226b13c: add rax, qword ptr [rbp - 8]
    rax = v7594;

    // 0x18226b140: mov rdx, rax
    rdx = v7602;

    // 0x18226b150: add rax, qword ptr [rbp - 0x58]
    rax = v7614;

    // 0x18226b15c: add rcx, qword ptr [rbp - 0x140]
    rcx = v2976;

    // 0x18226b167: add rcx, qword ptr [rbp - 0x38]
    rcx = v7649;

    // 0x18226b16b: add rcx, qword ptr [rbp - 0x88]
    rcx = v7657;

    // 0x18226b172: add rcx, qword ptr [rbp - 0x60]
    rcx = v7665;

    // 0x18226b176: add rcx, r15
    rcx = v7673;

    // 0x18226b179: add rcx, qword ptr [rbp - 0x68]
    rcx = v7681;

    // 0x18226b198: pop rbp
    rbp = v2057;

    // 0x18221c01d: mov rsp, r12
    rsp = v7053;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7045;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7129;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7194;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7277;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7390;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7443;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7573;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7795;

    // 0x18005c632: mov rsi, rdx
    rsi = v7749;

    // 0x18005c639: mov rax, rsi
    rax = v7861;

    // 0x18005c640: mov rcx, rsi
    rcx = v7861;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7916;

    // 0x18005c697: mov rax, r11
    rax = v7946;

    // 0x18005c69a: mul r10
    rax = t96;
    rdx = t97;

    // 0x18005c69d: div r8
    rax = t98;
    rdx = t99;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t100;
    *(uint8_t*)0x7fff001fee4e = t101;
    *(uint8_t*)0x7fff001fee4d = t102;
    *(uint8_t*)0x7fff001fee4c = t103;
    *(uint8_t*)0x7fff001fee4b = t104;
    *(uint8_t*)0x7fff001fee4a = t105;
    *(uint8_t*)0x7fff001fee49 = t106;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t107;
    *(uint8_t*)0x7fff001fee6e = t108;
    *(uint8_t*)0x7fff001fee6d = t109;
    *(uint8_t*)0x7fff001fee6c = t110;
    *(uint8_t*)0x7fff001fee6b = t111;
    *(uint8_t*)0x7fff001fee6a = t112;
    *(uint8_t*)0x7fff001fee69 = t113;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t135;
    *(uint8_t*)0x7fff001feeae = t136;
    *(uint8_t*)0x7fff001feead = t137;
    *(uint8_t*)0x7fff001feeac = t138;
    *(uint8_t*)0x7fff001feeab = t139;
    *(uint8_t*)0x7fff001feeaa = t140;
    *(uint8_t*)0x7fff001feea9 = t141;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t142;
    *(uint8_t*)0x7fff001fef1e = t143;
    *(uint8_t*)0x7fff001fef1d = t144;
    *(uint8_t*)0x7fff001fef1c = t145;
    *(uint8_t*)0x7fff001fef1b = t146;
    *(uint8_t*)0x7fff001fef1a = t147;
    *(uint8_t*)0x7fff001fef19 = t148;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t149;
    *(uint8_t*)0x7fff001fef5e = t150;
    *(uint8_t*)0x7fff001fef5d = t151;
    *(uint8_t*)0x7fff001fef5c = t152;
    *(uint8_t*)0x7fff001fef5b = t153;
    *(uint8_t*)0x7fff001fef5a = t154;
    *(uint8_t*)0x7fff001fef59 = t155;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t156;
    *(uint8_t*)0x7fff001fef76 = t157;
    *(uint8_t*)0x7fff001fef75 = t158;
    *(uint8_t*)0x7fff001fef74 = t159;
    *(uint8_t*)0x7fff001fef73 = t160;
    *(uint8_t*)0x7fff001fef72 = t161;
    *(uint8_t*)0x7fff001fef71 = t162;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t163;
    *(uint8_t*)0x7fff001fefa6 = t164;
    *(uint8_t*)0x7fff001fefa5 = t165;
    *(uint8_t*)0x7fff001fefa4 = t166;
    *(uint8_t*)0x7fff001fefa3 = t167;
    *(uint8_t*)0x7fff001fefa2 = t168;
    *(uint8_t*)0x7fff001fefa1 = t169;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t170;
    *(uint8_t*)0x7fff001fefae = t171;
    *(uint8_t*)0x7fff001fefad = t172;
    *(uint8_t*)0x7fff001fefac = t173;
    *(uint8_t*)0x7fff001fefab = t174;
    *(uint8_t*)0x7fff001fefaa = t175;
    *(uint8_t*)0x7fff001fefa9 = t176;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182224370: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180054683: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180054694: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18226a197: push rbp
    *(uint8_t*)0x7fff001fee37 = t156;
    *(uint8_t*)0x7fff001fee36 = t157;
    *(uint8_t*)0x7fff001fee35 = t158;
    *(uint8_t*)0x7fff001fee34 = t159;
    *(uint8_t*)0x7fff001fee33 = t160;
    *(uint8_t*)0x7fff001fee32 = t161;
    *(uint8_t*)0x7fff001fee31 = t162;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18226a1a6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x62;
    *(uint8_t*)0x7fff001fed35 = 0xd6;
    *(uint8_t*)0x7fff001fed34 = 0xdb;
    *(uint8_t*)0x7fff001fed33 = 0x4c;
    *(uint8_t*)0x7fff001fed32 = 0x44;
    *(uint8_t*)0x7fff001fed31 = 0x2f;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x18226a1b7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x18226a1c3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t177;
    *(uint8_t*)0x7fff001fed96 = t178;
    *(uint8_t*)0x7fff001fed95 = t179;
    *(uint8_t*)0x7fff001fed94 = t180;
    *(uint8_t*)0x7fff001fed93 = t181;
    *(uint8_t*)0x7fff001fed92 = t182;
    *(uint8_t*)0x7fff001fed91 = t183;
    *(uint64_t*)0x7fff001fed90 = v2820;

    // 0x18226a1d4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t184;
    *(uint8_t*)0x7fff001fed3e = t185;
    *(uint8_t*)0x7fff001fed3d = t186;
    *(uint8_t*)0x7fff001fed3c = t187;
    *(uint8_t*)0x7fff001fed3b = t188;
    *(uint8_t*)0x7fff001fed3a = t189;
    *(uint8_t*)0x7fff001fed39 = t190;
    *(uint64_t*)0x7fff001fed38 = v2835;

    // 0x18226a1e0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t191;
    *(uint8_t*)0x7fff001fed8e = t192;
    *(uint8_t*)0x7fff001fed8d = t193;
    *(uint8_t*)0x7fff001fed8c = t194;
    *(uint8_t*)0x7fff001fed8b = t195;
    *(uint8_t*)0x7fff001fed8a = t196;
    *(uint8_t*)0x7fff001fed89 = t197;
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x18226a1ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t198;
    *(uint8_t*)0x7fff001fedee = t199;
    *(uint8_t*)0x7fff001feded = t200;
    *(uint8_t*)0x7fff001fedec = t201;
    *(uint8_t*)0x7fff001fedeb = t202;
    *(uint8_t*)0x7fff001fedea = t203;
    *(uint8_t*)0x7fff001fede9 = t204;
    *(uint64_t*)0x7fff001fede8 = v2861;

    // 0x18226a207: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xcbe7e9fd5dc46bf6;

    // 0x18226a226: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t205;
    *(uint8_t*)0x7fff001fedf6 = t206;
    *(uint8_t*)0x7fff001fedf5 = t207;
    *(uint8_t*)0x7fff001fedf4 = t208;
    *(uint8_t*)0x7fff001fedf3 = t209;
    *(uint8_t*)0x7fff001fedf2 = t210;
    *(uint8_t*)0x7fff001fedf1 = t211;
    *(uint64_t*)0x7fff001fedf0 = v2911;

    // 0x18226a232: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2924;

    // 0x18226a241: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t212;
    *(uint8_t*)0x7fff001fee1e = t213;
    *(uint8_t*)0x7fff001fee1d = t214;
    *(uint8_t*)0x7fff001fee1c = t215;
    *(uint8_t*)0x7fff001fee1b = t216;
    *(uint8_t*)0x7fff001fee1a = t217;
    *(uint8_t*)0x7fff001fee19 = t218;
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x18226a24d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t219;
    *(uint8_t*)0x7fff001fed9e = t220;
    *(uint8_t*)0x7fff001fed9d = t221;
    *(uint8_t*)0x7fff001fed9c = t222;
    *(uint8_t*)0x7fff001fed9b = t223;
    *(uint8_t*)0x7fff001fed9a = t224;
    *(uint8_t*)0x7fff001fed99 = t225;
    *(uint64_t*)0x7fff001fed98 = v2950;

    // 0x18226a25c: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2963;

    // 0x18226a280: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226a29a: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226a2cc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4655eca862f1cf;

    // 0x18226a2df: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x4655eca862f1d0;

    // 0x18226a300: cmp r11, r10
    *(bytes<0>*)<sym> = v3143;

    // 0x18226a365: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3283;

    // 0x18226a389: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x26;
    *(uint8_t*)0x7fff001fece6 = 0xd;
    *(uint8_t*)0x7fff001fece5 = 0xa6;
    *(uint8_t*)0x7fff001fece4 = 0xc0;
    *(uint8_t*)0x7fff001fece3 = 0x9d;
    *(uint8_t*)0x7fff001fece2 = 0xf1;
    *(uint8_t*)0x7fff001fece1 = 0xab;
    *(uint64_t*)0x7fff001fece0 = v3308;

    // 0x18226a3a0: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t226;
    *(uint8_t*)0x7fff001fed4e = t227;
    *(uint8_t*)0x7fff001fed4d = t228;
    *(uint8_t*)0x7fff001fed4c = t229;
    *(uint8_t*)0x7fff001fed4b = t230;
    *(uint8_t*)0x7fff001fed4a = t231;
    *(uint8_t*)0x7fff001fed49 = t232;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x18226a3bf: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x9e;
    *(uint8_t*)0x7fff001fecde = 0xf0;
    *(uint8_t*)0x7fff001fecdd = 0x63;
    *(uint8_t*)0x7fff001fecdc = 0x5b;
    *(uint8_t*)0x7fff001fecdb = 0x62;
    *(uint8_t*)0x7fff001fecda = 0x52;
    *(uint8_t*)0x7fff001fecd9 = 0x71;
    *(uint64_t*)0x7fff001fecd8 = v3386;

    // 0x18226a3c9: mov qword ptr [rdi + r15], r8
    *(uint8_t*)0x7 = 0x6d;
    *(uint8_t*)0x6 = 0x7;
    *(uint8_t*)0x5 = 0xb;
    *(uint8_t*)0x4 = 0x3a;
    *(uint8_t*)0x3 = 0x3c;
    *(uint8_t*)0x2 = 0x9e;
    *(uint8_t*)0x1 = 0x6a;
    *(uint64_t*)0x0 = v3405;

    // 0x18226a41a: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xbd;
    *(uint64_t*)0x7fff001fecf0 = v2976;

    // 0x18226a438: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x35;
    *(uint8_t*)0x7fff001fed5e = 0x30;
    *(uint8_t*)0x7fff001fed5d = 0x2c;
    *(uint8_t*)0x7fff001fed5c = 0x5c;
    *(uint8_t*)0x7fff001fed5b = 0x22;
    *(uint8_t*)0x7fff001fed5a = 0x92;
    *(uint8_t*)0x7fff001fed59 = 0x1d;
    *(uint64_t*)0x7fff001fed58 = v3543;

    // 0x18226a463: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t233;
    *(uint8_t*)0x7fff001feda6 = t234;
    *(uint8_t*)0x7fff001feda5 = t235;
    *(uint8_t*)0x7fff001feda4 = t236;
    *(uint8_t*)0x7fff001feda3 = t237;
    *(uint8_t*)0x7fff001feda2 = t238;
    *(uint8_t*)0x7fff001feda1 = t239;
    *(uint64_t*)0x7fff001feda0 = v3590;

    // 0x18226a47e: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x2d;
    *(uint8_t*)0x7fff001fecee = 0x21;
    *(uint8_t*)0x7fff001feced = 0x87;
    *(uint8_t*)0x7fff001fecec = 0x3e;
    *(uint8_t*)0x7fff001feceb = 0x8f;
    *(uint8_t*)0x7fff001fecea = 0x69;
    *(uint8_t*)0x7fff001fece9 = 0xb5;
    *(uint64_t*)0x7fff001fece8 = v3617;

    // 0x18226a492: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x1821d3cc7 = t240;
    *(uint8_t*)0x1821d3cc6 = t241;
    *(uint8_t*)0x1821d3cc5 = t242;
    *(uint8_t*)0x1821d3cc4 = t243;
    *(uint8_t*)0x1821d3cc3 = t244;
    *(uint8_t*)0x1821d3cc2 = t245;
    *(uint8_t*)0x1821d3cc1 = t246;
    *(uint64_t*)0x1821d3cc0 = v3636;

    // 0x18226a4f4: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x557c2d536bbd33cc;

    // 0x18226a4fa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3753;

    // 0x18226a548: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t247;
    *(uint8_t*)0x7fff001fecfe = t248;
    *(uint8_t*)0x7fff001fecfd = t249;
    *(uint8_t*)0x7fff001fecfc = t250;
    *(uint8_t*)0x7fff001fecfb = t251;
    *(uint8_t*)0x7fff001fecfa = t252;
    *(uint8_t*)0x7fff001fecf9 = t253;
    *(uint64_t*)0x7fff001fecf8 = v3847;

    // 0x18226a5a1: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x1821d3ccf = t254;
    *(uint8_t*)0x1821d3cce = t255;
    *(uint8_t*)0x1821d3ccd = t256;
    *(uint8_t*)0x1821d3ccc = t257;
    *(uint8_t*)0x1821d3ccb = t258;
    *(uint8_t*)0x1821d3cca = t259;
    *(uint8_t*)0x1821d3cc9 = t260;
    *(uint64_t*)0x1821d3cc8 = v3940;

    // 0x18226a5af: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3442;

    // 0x18226a630: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
    *(uint64_t*)0x7fff001fee20 = v4118;

    // 0x18226a696: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4250;

    // 0x18226a6bf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4301;

    // 0x18226a6cd: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4076;

    // 0x18226a70a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4399;

    // 0x18226a754: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24246bf763b47c9a;

    // 0x18226a75b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4510;

    // 0x18226a78a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4565;

    // 0x18226a830: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4755;

    // 0x18226a879: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfaa7a865d2292116;

    // 0x18226a88c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4862;

    // 0x18226a8bf: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4933;

    // 0x18226a99e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5197;

    // 0x18226a9e7: cmp r10, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x18226a9fa: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5304;

    // 0x18226aa68: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x18226ab1b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5645;

    // 0x18226ab69: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc31aff94cd0072e5;

    // 0x18226ab7e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5750;

    // 0x18226ab96: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5769;

    // 0x18226abcc: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x55;
    *(uint8_t*)0x7fff001fed16 = 0xcc;
    *(uint8_t*)0x7fff001fed15 = 0xb0;
    *(uint8_t*)0x7fff001fed14 = 0xf2;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0xd9;
    *(uint8_t*)0x7fff001fed11 = 0xc5;
    *(uint64_t*)0x7fff001fed10 = v5840;

    // 0x18226ac0d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x6f;
    *(uint8_t*)0x7fff001fed66 = 0x2c;
    *(uint8_t*)0x7fff001fed65 = 0x89;
    *(uint8_t*)0x7fff001fed64 = 0x4c;
    *(uint8_t*)0x7fff001fed63 = 0xce;
    *(uint8_t*)0x7fff001fed62 = 0x21;
    *(uint8_t*)0x7fff001fed61 = 0xda;
    *(uint64_t*)0x7fff001fed60 = v5932;

    // 0x18226ac45: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t269;
    *(uint8_t*)0x7fff001fed26 = t270;
    *(uint8_t*)0x7fff001fed25 = t271;
    *(uint8_t*)0x7fff001fed24 = t272;
    *(uint8_t*)0x7fff001fed23 = t273;
    *(uint8_t*)0x7fff001fed22 = t274;
    *(uint8_t*)0x7fff001fed21 = t275;
    *(uint64_t*)0x7fff001fed20 = v5984;

    // 0x18226ac66: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6014;

    // 0x18226aca8: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t276;
    *(uint8_t*)0x7fff001feda6 = t277;
    *(uint8_t*)0x7fff001feda5 = t278;
    *(uint8_t*)0x7fff001feda4 = t279;
    *(uint8_t*)0x7fff001feda3 = t280;
    *(uint8_t*)0x7fff001feda2 = t281;
    *(uint8_t*)0x7fff001feda1 = t282;
    *(uint64_t*)0x7fff001feda0 = v6079;

    // 0x18226acb2: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v6098;

    // 0x18226acc1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6121;

    // 0x18226acde: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v6162;

    // 0x18226ad22: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x38;
    *(uint8_t*)0x7fff001fedbe = 0xe4;
    *(uint8_t*)0x7fff001fedbd = 0xbb;
    *(uint8_t*)0x7fff001fedbc = 0x6;
    *(uint8_t*)0x7fff001fedbb = 0x45;
    *(uint8_t*)0x7fff001fedba = 0x27;
    *(uint8_t*)0x7fff001fedb9 = 0x48;
    *(uint64_t*)0x7fff001fedb8 = v6225;

    // 0x18226ad61: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xa6;
    *(uint8_t*)0x7fff001fedb6 = 0x16;
    *(uint8_t*)0x7fff001fedb5 = 0x8c;
    *(uint8_t*)0x7fff001fedb4 = 0x8b;
    *(uint8_t*)0x7fff001fedb3 = 0x66;
    *(uint8_t*)0x7fff001fedb2 = 0xc1;
    *(uint8_t*)0x7fff001fedb1 = 0x3c;
    *(uint64_t*)0x7fff001fedb0 = v6294;

    // 0x18226ad79: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6327;

    // 0x18226ad80: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6342;

    // 0x18226ada0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t297;
    *(uint8_t*)0x7fff001fee0e = t298;
    *(uint8_t*)0x7fff001fee0d = t299;
    *(uint8_t*)0x7fff001fee0c = t300;
    *(uint8_t*)0x7fff001fee0b = t301;
    *(uint8_t*)0x7fff001fee0a = t302;
    *(uint8_t*)0x7fff001fee09 = t303;
    *(uint64_t*)0x7fff001fee08 = v6388;

    // 0x18226ada7: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xe3;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x35;
    *(uint8_t*)0x7fff001fee04 = 0xdc;
    *(uint8_t*)0x7fff001fee03 = 0x4;
    *(uint8_t*)0x7fff001fee02 = 0xba;
    *(uint8_t*)0x7fff001fee01 = 0x5e;
    *(uint64_t*)0x7fff001fee00 = v6403;

    // 0x18226adbb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t304;
    *(uint8_t*)0x7fff001fee2e = t305;
    *(uint8_t*)0x7fff001fee2d = t306;
    *(uint8_t*)0x7fff001fee2c = t307;
    *(uint8_t*)0x7fff001fee2b = t308;
    *(uint8_t*)0x7fff001fee2a = t309;
    *(uint8_t*)0x7fff001fee29 = t310;
    *(uint64_t*)0x7fff001fee28 = v6432;

    // 0x18226ade1: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t311;
    *(uint8_t*)0x7fff001fedee = t312;
    *(uint8_t*)0x7fff001feded = t313;
    *(uint8_t*)0x7fff001fedec = t314;
    *(uint8_t*)0x7fff001fedeb = t315;
    *(uint8_t*)0x7fff001fedea = t316;
    *(uint8_t*)0x7fff001fede9 = t317;
    *(uint64_t*)0x7fff001fede8 = v6479;

    // 0x18226adfb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6522;

    // 0x18226ae2c: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t318;
    *(uint8_t*)0x7fff001fed2e = t319;
    *(uint8_t*)0x7fff001fed2d = t320;
    *(uint8_t*)0x7fff001fed2c = t321;
    *(uint8_t*)0x7fff001fed2b = t322;
    *(uint8_t*)0x7fff001fed2a = t323;
    *(uint8_t*)0x7fff001fed29 = t324;
    *(uint64_t*)0x7fff001fed28 = v6567;

    // 0x18226ae40: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6604;

    // 0x18226ae4f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6629;

    // 0x18226ae5e: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6646;

    // 0x18226ae74: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6679;

    // 0x18226ae89: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v6708;

    // 0x18226ae91: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6727;

    // 0x18226ae9b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t332;
    *(uint8_t*)0x7fff001fed9e = t333;
    *(uint8_t*)0x7fff001fed9d = t334;
    *(uint8_t*)0x7fff001fed9c = t335;
    *(uint8_t*)0x7fff001fed9b = t336;
    *(uint8_t*)0x7fff001fed9a = t337;
    *(uint8_t*)0x7fff001fed99 = t338;
    *(uint64_t*)0x7fff001fed98 = v6750;

    // 0x18226aea9: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6777;

    // 0x18226aeb5: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6794;

    // 0x18226aece: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6827;

    // 0x18226aee9: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6860;

    // 0x18226af44: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6956;

    // 0x18226af4c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6971;

    // 0x18226af9e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x6f;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0x89;
    *(uint8_t*)0x7fff001fee44 = 0x4c;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0xda;
    *(uint64_t*)0x7fff001fee40 = v7055;

    // 0x18226afa2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v7045;

    // 0x18226afcf: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7129;

    // 0x18226b004: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t346;
    *(uint8_t*)0x7fff001fee96 = t347;
    *(uint8_t*)0x7fff001fee95 = t348;
    *(uint8_t*)0x7fff001fee94 = t349;
    *(uint8_t*)0x7fff001fee93 = t350;
    *(uint8_t*)0x7fff001fee92 = t351;
    *(uint8_t*)0x7fff001fee91 = t352;
    *(uint64_t*)0x7fff001fee90 = v7194;

    // 0x18226b034: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7277;

    // 0x18226b086: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t353;
    *(uint8_t*)0x7fff001fefa6 = t354;
    *(uint8_t*)0x7fff001fefa5 = t355;
    *(uint8_t*)0x7fff001fefa4 = t356;
    *(uint8_t*)0x7fff001fefa3 = t357;
    *(uint8_t*)0x7fff001fefa2 = t358;
    *(uint8_t*)0x7fff001fefa1 = t359;
    *(uint64_t*)0x7fff001fefa0 = v7390;

    // 0x18226b0ae: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t360;
    *(uint8_t*)0x7fff001fefae = t361;
    *(uint8_t*)0x7fff001fefad = t362;
    *(uint8_t*)0x7fff001fefac = t363;
    *(uint8_t*)0x7fff001fefab = t364;
    *(uint8_t*)0x7fff001fefaa = t365;
    *(uint8_t*)0x7fff001fefa9 = t366;
    *(uint64_t*)0x7fff001fefa8 = v7443;

    // 0x18226b129: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = t367;
    *(uint8_t*)0x7fff001fefce = t368;
    *(uint8_t*)0x7fff001fefcd = t369;
    *(uint8_t*)0x7fff001fefcc = t370;
    *(uint8_t*)0x7fff001fefcb = t371;
    *(uint8_t*)0x7fff001fefca = t372;
    *(uint8_t*)0x7fff001fefc9 = t373;
    *(uint64_t*)0x7fff001fefc8 = v7573;

    // 0x18226b154: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x68;
    *(uint8_t*)0x7fff001fefde = 0x79;
    *(uint8_t*)0x7fff001fefdd = 0xc;
    *(uint8_t*)0x7fff001fefdc = 0xd9;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0x2c;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v7622;

    // 0x18221c020: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x18221c025;

    // 0x18221c02d: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x18221c032;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t374;
    *(uint8_t*)0x7fff001feff6 = t375;
    *(uint8_t*)0x7fff001feff5 = t376;
    *(uint8_t*)0x7fff001feff4 = t377;
    *(uint8_t*)0x7fff001feff3 = t378;
    *(uint8_t*)0x7fff001feff2 = t379;
    *(uint8_t*)0x7fff001feff1 = t380;
    *(uint64_t*)0x7fff001feff0 = v7785;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t381;
    *(uint8_t*)0x7fff001fefee = t382;
    *(uint8_t*)0x7fff001fefed = t383;
    *(uint8_t*)0x7fff001fefec = t384;
    *(uint8_t*)0x7fff001fefeb = t385;
    *(uint8_t*)0x7fff001fefea = t386;
    *(uint8_t*)0x7fff001fefe9 = t387;
    *(uint64_t*)0x7fff001fefe8 = v7775;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t388;
    *(uint8_t*)0x7fff001fefe6 = t389;
    *(uint8_t*)0x7fff001fefe5 = t390;
    *(uint8_t*)0x7fff001fefe4 = t391;
    *(uint8_t*)0x7fff001fefe3 = t392;
    *(uint8_t*)0x7fff001fefe2 = t393;
    *(uint8_t*)0x7fff001fefe1 = t394;
    *(uint64_t*)0x7fff001fefe0 = v7741;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7797;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t395;
```
