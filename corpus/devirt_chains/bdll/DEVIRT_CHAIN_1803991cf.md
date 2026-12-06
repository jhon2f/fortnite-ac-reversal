# Devirtualized pseudocode — chain bdll_1803991cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803991cf` |
| seed | `0x7b231febf20418f3` |
| insns_emulated | `978` |
| expected_insns | `886` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 865 |
| raw mem_writes | 1173 |
| stmts after lifting | 2038 |
| constant-only writes before fold | 1169 |
| constant-only writes after fold  | 1169 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x5ab57607d9adb990
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2870 - v2918)
    t2 = (v3001 + v3072)
    t3 = (v3003 + v3072)
    t4 = (v3016 + v3170)
    t5 = (v3332 - v3240)
    t6 = (v2997 - v3240)
    t7 = (v3807 + v3780)
    t8 = (v3822 + v3814)
    t9 = (v4731 ^ v4727)
   t10 = (v4733 * v4727)
   t11 = (v4744 >> 0x3c)
   t12 = (v4753 >> 0x20)
   t13 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
   t14 = (v4771 ^ v4769)
   t15 = (v4775 * v4769)
   t16 = (v4786 >> 0x3c)
   t17 = (v4795 >> 0x20)
   t18 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t19 = (v4762 ^ v4740)
   t20 = (v4811 * v4727)
   t21 = (v4804 ^ v4782)
   t22 = (v4822 * v4769)
   t23 = (v4818 ^ v4829)
   t24 = (v4840 ^ v4833)
   t25 = (v4851 ^ v4849)
   t26 = (v4853 * v4849)
   t27 = (v4864 >> 0x3c)
   t28 = (v4873 >> 0x20)
   t29 = (v4875 >> (zext<64>(extract<7:0>(v4866)) & 0x3f))
   t30 = (v4882 ^ v4860)
   t31 = (v4889 * v4849)
   t32 = (v4896 ^ v4829)
   t33 = (v4907 ^ v4900)
   t34 = (v4918 ^ v4916)
   t35 = (v4920 * v4916)
   t36 = (v4931 >> 0x3c)
   t37 = (v4940 >> 0x20)
   t38 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
   t39 = (v4909 | v4842)
   t40 = (v4949 ^ v4927)
   t41 = (v4963 * v4916)
   t42 = (v4970 ^ v4829)
   t43 = (v4981 ^ v4974)
   t44 = (v4983 | v4956)
   t45 = concat(0x0, ((v5046 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5052)
   t47 = (v5073 ^ v5071)
   t48 = (v5075 * v5071)
   t49 = (v5086 >> 0x3c)
   t50 = (v5095 >> 0x20)
   t51 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t52 = (v5104 ^ v5082)
   t53 = (v5111 * v5071)
   t54 = (v5118 ^ v4829)
   t55 = (v5140 - v4719)
   t56 = (v5142 - v5037)
   t57 = (v5158 + v5150)
   t58 = (v5160 * v5053)
   t59 = (v5037 + v5355)
   t60 = (v5370 + v4719)
   t61 = (v5380 - v5372)
   t62 = (v5595 - v5355)
   t63 = (v5603 - v5403)
   t64 = (v5619 + v5611)
   t65 = (v5372 + v2792)
   t66 = (v5629 + v5403)
   t67 = (v5645 + v5637)
   t68 = (v5693 - v5695)
   t69 = (v5721 - v5713)
   t70 = (v5697 - v5737)
   t71 = (v5733 + v5713)
   t72 = (v5769 - v5753)
   t73 = -(v5753)
   t74 = (v5801 - v5789)
   t75 = (v5745 - v5809)
   t76 = (v5753 + v5809)
   t77 = (v5841 * v5843)
   t78 = (v5817 - v5845)
   t79 = (v5825 - v5845)
   t80 = (v5833 + v5845)
   t81 = (v5857 - v5875)
   t82 = (v5865 + v5875)
   t83 = (v5973 + v5975)
   t84 = (v6003 - v5997)
   t85 = (v5975 - v6011)
   t86 = (v6056 + v6064)
   t87 = (v6072 + v6064)
   t88 = (v6080 - v6116)
   t89 = (v6104 - v6116)
   t90 = (v6096 + v6116)
   t91 = (v6120 + v6064)
   t92 = (v6152 * v5843)
   t93 = (v6128 - v6154)
   t94 = (v6144 - v6154)
   t95 = (v6136 + v6154)
   t96 = (v6188 - v6184)
   t97 = (v6174 + v6184)
   t98 = (v6274 - v6320)
   t99 = (v6344 - v6378)
  t100 = (v6396 * v5053)
  t101 = (v6380 - v6398)
  t102 = (v6412 + v6410)
  t103 = (v6388 - v6398)
  t104 = (v6467 - v6485)
  t105 = (v6475 + v6485)
  t106 = (v6294 + v2844)
  t107 = concat(extract<63:8>(v6528), 0x0)
  t108 = concat(extract<63:8>(v6528), 0xf4)
  t109 = (v6564 - v6562)
  t110 = (v6617 - v6598)
  t111 = (v6721 | v6728)
  t112 = (v6758 - v6774)
  t113 = (v6778 * v6796)
  t114 = (v6786 + v6803)
  t115 = (v6838 - v6830)
  t116 = (v6828 + v6598)
  t117 = (v6856 * v6728)
  t118 = (v6862 - v6848)
  t119 = (v6864 - v6858)
  t120 = (v6840 - v6858)
  t121 = (v6848 + v6858)
  t122 = (v6880 - v6896)
  t123 = (v6888 + v6896)
  t124 = (v6941 + v6943)
  t125 = (v6945 + v3072)
  t126 = (v6985 - v6981)
  t127 = (v6993 * v6796)
  t128 = (v7013 + v7001)
  t129 = concat(extract<63:8>(v6896), 0xf4)
  t130 = (v7112 + v5122)
  t131 = (v7149 * v6728)
  t132 = (v7139 - v7157)
  t133 = (v7169 + v7161)
  t134 = (v7161 - v7179)
  t135 = (v7191 + v7183)
  t136 = (v7229 + v7157)
  t137 = (v7237 + v7179)
  t138 = (v7261 + v7253)
  t139 = (v7263 + v5672)
  t140 = (v7427 * v7425)
  t141 = (v7433 >> 0x20)
  t142 = (v7442 >> 0x3c)
  t143 = (v7435 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t144 = (v7451 ^ v7429)
  t145 = (v7458 * v7425)
  t146 = (v7465 ^ v7423)
  t147 = (v7476 * v7469)
  t148 = (v7482 ^ v7478)
  t149 = (v7469 * v7499)
  t150 = (v7505 ^ v7501)
  t151 = (v7524 * v7421)
  t152 = extract<127:64>((zext<?>(v7524) * zext<?>(v7421)))
  t153 = extract<63:0>(bvudiv(concat(v7527, v7526), zext<?>(v7313)))
  t154 = extract<63:0>(bvurem(concat(v7527, v7526), zext<?>(v7313)))
  t155 = extract<63:56>(v2059)
  t156 = extract<55:48>(v2059)
  t157 = extract<47:40>(v2059)
  t158 = extract<39:32>(v2059)
  t159 = extract<31:24>(v2059)
  t160 = extract<23:16>(v2059)
  t161 = extract<15:8>(v2059)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2056)
  t170 = extract<55:48>(v2056)
  t171 = extract<47:40>(v2056)
  t172 = extract<39:32>(v2056)
  t173 = extract<31:24>(v2056)
  t174 = extract<23:16>(v2056)
  t175 = extract<15:8>(v2056)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2055)
  t191 = extract<55:48>(v2055)
  t192 = extract<47:40>(v2055)
  t193 = extract<39:32>(v2055)
  t194 = extract<31:24>(v2055)
  t195 = extract<23:16>(v2055)
  t196 = extract<15:8>(v2055)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2247)
  t212 = extract<55:48>(v2247)
  t213 = extract<47:40>(v2247)
  t214 = extract<39:32>(v2247)
  t215 = extract<31:24>(v2247)
  t216 = extract<23:16>(v2247)
  t217 = extract<15:8>(v2247)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2805)
  t240 = extract<55:48>(v2805)
  t241 = extract<47:40>(v2805)
  t242 = extract<39:32>(v2805)
  t243 = extract<31:24>(v2805)
  t244 = extract<23:16>(v2805)
  t245 = extract<15:8>(v2805)
  t246 = extract<63:56>(v2818)
  t247 = extract<55:48>(v2818)
  t248 = extract<47:40>(v2818)
  t249 = extract<39:32>(v2818)
  t250 = extract<31:24>(v2818)
  t251 = extract<23:16>(v2818)
  t252 = extract<15:8>(v2818)
  t253 = extract<63:56>(v2844)
  t254 = extract<55:48>(v2844)
  t255 = extract<47:40>(v2844)
  t256 = extract<39:32>(v2844)
  t257 = extract<31:24>(v2844)
  t258 = extract<23:16>(v2844)
  t259 = extract<15:8>(v2844)
  t260 = extract<63:56>(v2857)
  t261 = extract<55:48>(v2857)
  t262 = extract<47:40>(v2857)
  t263 = extract<39:32>(v2857)
  t264 = extract<31:24>(v2857)
  t265 = extract<23:16>(v2857)
  t266 = extract<15:8>(v2857)
  t267 = extract<63:56>(v2870)
  t268 = extract<55:48>(v2870)
  t269 = extract<47:40>(v2870)
  t270 = extract<39:32>(v2870)
  t271 = extract<31:24>(v2870)
  t272 = extract<23:16>(v2870)
  t273 = extract<15:8>(v2870)
  t274 = extract<63:56>(v2945)
  t275 = extract<55:48>(v2945)
  t276 = extract<47:40>(v2945)
  t277 = extract<39:32>(v2945)
  t278 = extract<31:24>(v2945)
  t279 = extract<23:16>(v2945)
  t280 = extract<15:8>(v2945)
  t281 = extract<63:56>(v2971)
  t282 = extract<55:48>(v2971)
  t283 = extract<47:40>(v2971)
  t284 = extract<39:32>(v2971)
  t285 = extract<31:24>(v2971)
  t286 = extract<23:16>(v2971)
  t287 = extract<15:8>(v2971)
  t288 = extract<63:56>(v3091)
  t289 = extract<55:48>(v3091)
  t290 = extract<47:40>(v3091)
  t291 = extract<39:32>(v3091)
  t292 = extract<31:24>(v3091)
  t293 = extract<23:16>(v3091)
  t294 = extract<15:8>(v3091)
  t295 = extract<63:56>(v3110)
  t296 = extract<55:48>(v3110)
  t297 = extract<47:40>(v3110)
  t298 = extract<39:32>(v3110)
  t299 = extract<31:24>(v3110)
  t300 = extract<23:16>(v3110)
  t301 = extract<15:8>(v3110)
  t302 = extract<63:56>(v3189)
  t303 = extract<55:48>(v3189)
  t304 = extract<47:40>(v3189)
  t305 = extract<39:32>(v3189)
  t306 = extract<31:24>(v3189)
  t307 = extract<23:16>(v3189)
  t308 = extract<15:8>(v3189)
  t309 = extract<63:56>(v3790)
  t310 = extract<55:48>(v3790)
  t311 = extract<47:40>(v3790)
  t312 = extract<39:32>(v3790)
  t313 = extract<31:24>(v3790)
  t314 = extract<23:16>(v3790)
  t315 = extract<15:8>(v3790)
  t316 = extract<63:56>(v4110)
  t317 = extract<55:48>(v4110)
  t318 = extract<47:40>(v4110)
  t319 = extract<39:32>(v4110)
  t320 = extract<31:24>(v4110)
  t321 = extract<23:16>(v4110)
  t322 = extract<15:8>(v4110)
  t323 = (extract<31:0>(v5050) & 0x1)
  t324 = extract<63:56>(v5053)
  t325 = extract<55:48>(v5053)
  t326 = extract<47:40>(v5053)
  t327 = extract<39:32>(v5053)
  t328 = extract<31:24>(v5052)
  t329 = extract<23:16>(v5052)
  t330 = extract<15:8>(v5052)
  t331 = extract<63:56>(v5122)
  t332 = extract<55:48>(v5122)
  t333 = extract<47:40>(v5122)
  t334 = extract<39:32>(v5122)
  t335 = extract<31:24>(v5122)
  t336 = extract<23:16>(v5122)
  t337 = extract<15:8>(v5122)
  t338 = extract<63:56>(v5672)
  t339 = extract<55:48>(v5672)
  t340 = extract<47:40>(v5672)
  t341 = extract<39:32>(v5672)
  t342 = extract<31:24>(v5672)
  t343 = extract<23:16>(v5672)
  t344 = extract<15:8>(v5672)
  t345 = extract<63:56>(v5680)
  t346 = extract<55:48>(v5680)
  t347 = extract<47:40>(v5680)
  t348 = extract<39:32>(v5680)
  t349 = extract<31:24>(v5680)
  t350 = extract<23:16>(v5680)
  t351 = extract<15:8>(v5680)
  t352 = extract<63:56>(v5899)
  t353 = extract<55:48>(v5899)
  t354 = extract<47:40>(v5899)
  t355 = extract<39:32>(v5899)
  t356 = extract<31:24>(v5899)
  t357 = extract<23:16>(v5899)
  t358 = extract<15:8>(v5899)
  t359 = extract<63:56>(v6212)
  t360 = extract<55:48>(v6212)
  t361 = extract<47:40>(v6212)
  t362 = extract<39:32>(v6212)
  t363 = extract<31:24>(v6212)
  t364 = extract<23:16>(v6212)
  t365 = extract<15:8>(v6212)
  t366 = extract<63:56>(v6509)
  t367 = extract<55:48>(v6509)
  t368 = extract<47:40>(v6509)
  t369 = extract<39:32>(v6509)
  t370 = extract<31:24>(v6509)
  t371 = extract<23:16>(v6509)
  t372 = extract<15:8>(v6509)
  t373 = extract<63:56>(v6566)
  t374 = extract<55:48>(v6566)
  t375 = extract<47:40>(v6566)
  t376 = extract<39:32>(v6566)
  t377 = extract<31:24>(v6566)
  t378 = extract<23:16>(v6566)
  t379 = extract<15:8>(v6566)
  t380 = extract<63:56>(v6598)
  t381 = extract<55:48>(v6598)
  t382 = extract<47:40>(v6598)
  t383 = extract<39:32>(v6598)
  t384 = extract<31:24>(v6598)
  t385 = extract<23:16>(v6598)
  t386 = extract<15:8>(v6598)
  t387 = extract<63:56>(v6629)
  t388 = extract<55:48>(v6629)
  t389 = extract<47:40>(v6629)
  t390 = extract<39:32>(v6629)
  t391 = extract<31:24>(v6629)
  t392 = extract<23:16>(v6629)
  t393 = extract<15:8>(v6629)
  t394 = extract<63:56>(v6807)
  t395 = extract<55:48>(v6807)
  t396 = extract<47:40>(v6807)
  t397 = extract<39:32>(v6807)
  t398 = extract<31:24>(v6807)
  t399 = extract<23:16>(v6807)
  t400 = extract<15:8>(v6807)
  t401 = extract<63:56>(v6922)
  t402 = extract<55:48>(v6922)
  t403 = extract<47:40>(v6922)
  t404 = extract<39:32>(v6922)
  t405 = extract<31:24>(v6922)
  t406 = extract<23:16>(v6922)
  t407 = extract<15:8>(v6922)
  t408 = extract<63:56>(v7021)
  t409 = extract<55:48>(v7021)
  t410 = extract<47:40>(v7021)
  t411 = extract<39:32>(v7021)
  t412 = extract<31:24>(v7021)
  t413 = extract<23:16>(v7021)
  t414 = extract<15:8>(v7021)
  t415 = extract<63:56>(v7120)
  t416 = extract<55:48>(v7120)
  t417 = extract<47:40>(v7120)
  t418 = extract<39:32>(v7120)
  t419 = extract<31:24>(v7120)
  t420 = extract<23:16>(v7120)
  t421 = extract<15:8>(v7120)
  t422 = extract<63:56>(v7349)
  t423 = extract<55:48>(v7349)
  t424 = extract<47:40>(v7349)
  t425 = extract<39:32>(v7349)
  t426 = extract<31:24>(v7349)
  t427 = extract<23:16>(v7349)
  t428 = extract<15:8>(v7349)
  t429 = extract<63:56>(v7307)
  t430 = extract<55:48>(v7307)
  t431 = extract<47:40>(v7307)
  t432 = extract<39:32>(v7307)
  t433 = extract<31:24>(v7307)
  t434 = extract<23:16>(v7307)
  t435 = extract<15:8>(v7307)
  t436 = extract<63:56>(v7341)
  t437 = extract<55:48>(v7341)
  t438 = extract<47:40>(v7341)
  t439 = extract<39:32>(v7341)
  t440 = extract<31:24>(v7341)
  t441 = extract<23:16>(v7341)
  t442 = extract<15:8>(v7341)
  t443 = (v7335 & v7484)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021133c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181789fbe: mov rbp, rsp
    rbp = v2770;

    // 0x181789fc8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181789fd3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181789fdc: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181789fe8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181789ff4: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18178a003: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18178a00f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18178a01e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18178a052: sub rcx, r11
    rcx = t1;

    // 0x18178a055: imul rcx, r14
    rcx = v2920;

    // 0x18178a059: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18178a065: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18178a080: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18178a08c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18178a09b: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18178a0a3: mov rdx, r12
    rdx = v2673;

    // 0x18178a0a6: mov r12, qword ptr [r12 + 0x78]
    r12 = v2048;

    // 0x18178a0ab: mov rbx, qword ptr [rdx + 0x138]
    rbx = v2053;

    // 0x18178a0b9: mov rdi, qword ptr [rdx + 0x80]
    rdi = v2049;

    // 0x18178a0f0: mov rdx, r8
    rdx = v3062;

    // 0x18178a0fd: add r12, rdx
    r12 = t2;

    // 0x18178a107: add rbx, rdx
    rbx = t3;

    // 0x18178a140: add rdi, rdx
    rdi = t4;

    // 0x18178a14a: mov rdx, r13
    rdx = v3018;

    // 0x18178a15c: mov r8, r11
    r8 = v2918;

    // 0x18178a162: add rcx, rdx
    rcx = v3242;

    // 0x18178a17c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2831;

    // 0x18178a196: mov rdi, r11
    rdi = v3269;

    // 0x18178a1ac: mov rdi, rsi
    rdi = v3316;

    // 0x18178a1af: mov r13, r14
    r13 = v2916;

    // 0x18178a1b2: imul rcx, r14
    rcx = v3250;

    // 0x18178a1b6: mov r12, r9
    r12 = v2844;

    // 0x18178a1b9: sub r12, r8
    r12 = t5;

    // 0x18178a1bc: imul r12, r14
    r12 = v3334;

    // 0x18178a1e8: imul rdi, r14
    rdi = v3324;

    // 0x18178a26b: imul r14, rdi
    r14 = v3526;

    // 0x18178a2b6: imul rsi, rdi
    rsi = v3607;

    // 0x18178a2e0: imul r10, r13
    r10 = v3646;

    // 0x18178a2f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2984;

    // 0x18178a2fb: sub rsi, rdi
    rsi = v3684;

    // 0x18178a31b: mov r10, r8
    r10 = v3240;

    // 0x18178a334: imul rcx, r11
    rcx = v3740;

    // 0x18178a33f: sub rax, r8
    rax = t6;

    // 0x18178a342: mov rcx, r13
    rcx = v3326;

    // 0x18178a345: imul rcx, rax
    rcx = v3780;

    // 0x18178a35a: add rcx, rax
    rcx = t7;

    // 0x18178a367: add r8, rcx
    r8 = t8;

    // 0x18178a374: mov r10, rdi
    r10 = v3691;

    // 0x18178a377: xor r10, rdx
    r10 = v3832;

    // 0x18178a37e: mov rcx, r10
    rcx = v3843;

    // 0x18178a385: mov rsi, r10
    rsi = v3843;

    // 0x18178a399: mov rax, rdi
    rax = v3691;

    // 0x18178a39c: xor rax, r11
    rax = v3872;

    // 0x18178a3a3: mov rcx, rax
    rcx = v3883;

    // 0x18178a3aa: mov rbx, rax
    rbx = v3883;

    // 0x18178a3dc: mov r10, rdi
    r10 = v3691;

    // 0x18178a3df: xor r10, rdx
    r10 = v3951;

    // 0x18178a3e6: mov rcx, r10
    rcx = v3962;

    // 0x18178a3ed: mov rbx, r10
    rbx = v3962;

    // 0x18178a418: mov r10, rdi
    r10 = v3691;

    // 0x18178a41b: xor r10, rdx
    r10 = v4018;

    // 0x18178a422: mov rcx, r10
    rcx = v4029;

    // 0x18178a429: mov rbx, r10
    rbx = v4029;

    // 0x18178a451: imul r9, r13
    r9 = v3703;

    // 0x18178a455: mov rbx, rdi
    rbx = v3691;

    // 0x18178a458: add r9, rdi
    r9 = v4096;

    // 0x18178a45b: imul r8, r13
    r8 = v3824;

    // 0x18178a46c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3368;

    // 0x18178a48c: xor rdi, rdx
    rdi = v4156;

    // 0x18178a493: mov rcx, rdi
    rcx = v4165;

    // 0x18178a49a: mov r11, rdi
    r11 = v4165;

    // 0x18178a4a4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3387;

    // 0x18178a4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v3424;

    // 0x18178a4cc: mov r8, rdx
    r8 = v4244;

    // 0x18178a4d9: mov rsi, rbx
    rsi = v4100;

    // 0x18178a4dc: xor rsi, rdx
    rsi = v4248;

    // 0x18178a4e3: mov rcx, rsi
    rcx = v4259;

    // 0x18178a4ea: mov rdi, rsi
    rdi = v4259;

    // 0x18178a4f7: mov r11, r8
    r11 = v4288;

    // 0x18178a512: mov r8, rbx
    r8 = v4100;

    // 0x18178a515: xor r8, rdx
    r8 = v4319;

    // 0x18178a51c: mov rcx, r8
    rcx = v4330;

    // 0x18178a523: mov rsi, r8
    rsi = v4330;

    // 0x18178a54e: mov rdi, rbx
    rdi = v4100;

    // 0x18178a551: xor rdi, rdx
    rdi = v4386;

    // 0x18178a558: mov rcx, rdi
    rcx = v4397;

    // 0x18178a55f: mov r10, rdi
    r10 = v4397;

    // 0x18178a590: mov r13, qword ptr [rbp - 0x28]
    r13 = v3483;

    // 0x18178a5a5: sub rdi, rax
    rdi = v4492;

    // 0x18178a5a8: imul rdi, rdx
    rdi = v4494;

    // 0x18178a5bc: mov r10, rbx
    r10 = v4100;

    // 0x18178a5bf: xor r10, r8
    r10 = v4515;

    // 0x18178a5c6: mov rcx, r10
    rcx = v4526;

    // 0x18178a5cd: mov r11, r10
    r11 = v4526;

    // 0x18178a5ec: mov r8, r13
    r8 = v4472;

    // 0x18178a610: mov r10, rdx
    r10 = v4611;

    // 0x18178a624: mov r8, rbx
    r8 = v4100;

    // 0x18178a627: xor r8, rdx
    r8 = v4631;

    // 0x18178a62e: mov rcx, r8
    rcx = v4642;

    // 0x18178a635: mov r9, r8
    r9 = v4642;

    // 0x18178a649: add rdi, rax
    rdi = v4502;

    // 0x18178a660: add r14, rdi
    r14 = v4689;

    // 0x18178a66d: mov rax, qword ptr [rbp - 0x30]
    rax = v2857;

    // 0x18178a671: mov rdi, rax
    rdi = v4729;

    // 0x18178a674: xor rdi, rdx
    rdi = t9;

    // 0x18178a677: imul rdi, rdx
    rdi = t10;

    // 0x18178a67b: mov rcx, rdi
    rcx = v4740;

    // 0x18178a67e: shr rcx, 0x3c
    rcx = t11;

    // 0x18178a682: mov rsi, rdi
    rsi = v4740;

    // 0x18178a685: shr rsi, 0x20
    rsi = t12;

    // 0x18178a689: shr rsi, cl
    rsi = t13;

    // 0x18178a696: mov r9, rax
    r9 = v4729;

    // 0x18178a699: mov r10, rax
    r10 = v4729;

    // 0x18178a69c: xor r9, r8
    r9 = t14;

    // 0x18178a69f: imul r9, r8
    r9 = t15;

    // 0x18178a6a3: mov rcx, r9
    rcx = v4782;

    // 0x18178a6a6: shr rcx, 0x3c
    rcx = t16;

    // 0x18178a6aa: mov rax, r9
    rax = v4782;

    // 0x18178a6ad: shr rax, 0x20
    rax = t17;

    // 0x18178a6b1: shr rax, cl
    rax = t18;

    // 0x18178a6b4: xor rsi, rdi
    rsi = t19;

    // 0x18178a6b7: imul rsi, rdx
    rsi = t20;

    // 0x18178a6bb: xor rax, r9
    rax = t21;

    // 0x18178a6be: imul rax, r8
    rax = t22;

    // 0x18178a6c2: xor rsi, rax
    rsi = t23;

    // 0x18178a6cf: xor rdx, rsi
    rdx = t24;

    // 0x18178a6dc: mov rdi, r10
    rdi = v4773;

    // 0x18178a6df: xor rdi, rsi
    rdi = t25;

    // 0x18178a6e2: imul rdi, rsi
    rdi = t26;

    // 0x18178a6e6: mov rcx, rdi
    rcx = v4860;

    // 0x18178a6e9: shr rcx, 0x3c
    rcx = t27;

    // 0x18178a6ed: mov r8, rdi
    r8 = v4860;

    // 0x18178a6f0: shr r8, 0x20
    r8 = t28;

    // 0x18178a6f4: shr r8, cl
    r8 = t29;

    // 0x18178a6f7: xor r8, rdi
    r8 = t30;

    // 0x18178a6fa: imul r8, rsi
    r8 = t31;

    // 0x18178a6fe: xor r8, rax
    r8 = t32;

    // 0x18178a70b: xor rsi, r8
    rsi = t33;

    // 0x18178a718: mov r8, r10
    r8 = v4773;

    // 0x18178a71b: xor r8, rdi
    r8 = t34;

    // 0x18178a71e: imul r8, rdi
    r8 = t35;

    // 0x18178a722: mov rcx, r8
    rcx = v4927;

    // 0x18178a725: shr rcx, 0x3c
    rcx = t36;

    // 0x18178a729: mov r9, r8
    r9 = v4927;

    // 0x18178a72c: shr r9, 0x20
    r9 = t37;

    // 0x18178a730: shr r9, cl
    r9 = t38;

    // 0x18178a733: or rsi, rdx
    rsi = t39;

    // 0x18178a736: xor r9, r8
    r9 = t40;

    // 0x18178a739: imul r9, rdi
    r9 = t41;

    // 0x18178a73d: xor r9, rax
    r9 = t42;

    // 0x18178a74a: xor rcx, r9
    rcx = t43;

    // 0x18178a74d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3567;

    // 0x18178a756: mov r13, r15
    r13 = v2883;

    // 0x18178a774: imul r11, rdx
    r11 = v5016;

    // 0x18178a778: or rcx, rsi
    rcx = t44;

    // 0x18178a781: sete r12b
    r12 = t45;

    // 0x18178a785: and r12d, edi
    r12 = t46;

    // 0x18178a796: mov rsi, r10
    rsi = v4773;

    // 0x18178a799: xor rsi, rdx
    rsi = t47;

    // 0x18178a79c: imul rsi, rdx
    rsi = t48;

    // 0x18178a7a0: mov rcx, rsi
    rcx = v5082;

    // 0x18178a7a3: shr rcx, 0x3c
    rcx = t49;

    // 0x18178a7a7: mov rdi, rsi
    rdi = v5082;

    // 0x18178a7aa: shr rdi, 0x20
    rdi = t50;

    // 0x18178a7ae: shr rdi, cl
    rdi = t51;

    // 0x18178a7b1: xor rdi, rsi
    rdi = t52;

    // 0x18178a7b4: imul rdi, rdx
    rdi = t53;

    // 0x18178a7b8: xor rdi, rax
    rdi = t54;

    // 0x18178a7c2: mov rax, rdi
    rax = v5122;

    // 0x18178a7c5: sub rax, r14
    rax = t55;

    // 0x18178a7c8: sub rax, r11
    rax = t56;

    // 0x18178a7d5: add r10, rax
    r10 = t57;

    // 0x18178a7e2: mov r15, qword ptr [rbp - 0x58]
    r15 = v3018;

    // 0x18178a7e6: mov rsi, r15
    rsi = v5170;

    // 0x18178a7e9: xor rsi, rax
    rsi = v5168;

    // 0x18178a7f0: mov rcx, rsi
    rcx = v5181;

    // 0x18178a7f7: mov r9, rsi
    r9 = v5181;

    // 0x18178a80b: mov r8, r15
    r8 = v5170;

    // 0x18178a80e: xor r8, rdi
    r8 = v5210;

    // 0x18178a815: mov rcx, r8
    rcx = v5221;

    // 0x18178a81c: mov rbx, r8
    rbx = v5221;

    // 0x18178a84e: mov rdi, r15
    rdi = v5170;

    // 0x18178a851: xor rdi, rsi
    rdi = v5288;

    // 0x18178a858: mov rcx, rdi
    rcx = v5299;

    // 0x18178a85f: mov r8, rdi
    r8 = v5299;

    // 0x18178a880: imul r10, r12
    r10 = t58;

    // 0x18178a887: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3326;

    // 0x18178a891: lea rsi, [r11 + r10]
    rsi = t59;

    // 0x18178a895: add rsi, r14
    rsi = t60;

    // 0x18178a8a2: sub rdi, rsi
    rdi = t61;

    // 0x18178a8ac: imul rdi, rdx
    rdi = v5382;

    // 0x18178a8c3: mov r13, r15
    r13 = v5170;

    // 0x18178a8c6: xor r13, rax
    r13 = v5423;

    // 0x18178a8cd: mov rcx, r13
    rcx = v5434;

    // 0x18178a8d4: mov r8, r13
    r8 = v5434;

    // 0x18178a8ff: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3761;

    // 0x18178a90e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3790;

    // 0x18178a912: mov rcx, qword ptr [rcx + rax]
    rcx = v4139;

    // 0x18178a91a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4110;

    // 0x18178a93f: xor r15, rbx
    r15 = v5531;

    // 0x18178a946: mov rcx, r15
    rcx = v5540;

    // 0x18178a94d: mov rax, r15
    rax = v5540;

    // 0x18178a967: sub rax, r10
    rax = t62;

    // 0x18178a96a: sub rax, rdi
    rax = t63;

    // 0x18178a977: add rcx, rax
    rcx = t64;

    // 0x18178a97a: add rsi, qword ptr [rbp - 0xb0]
    rsi = t65;

    // 0x18178a981: add rsi, rdi
    rsi = t66;

    // 0x18178a98e: add rax, rsi
    rax = t67;

    // 0x18178a991: mov rbx, r12
    rbx = v5524;

    // 0x18178a99c: add rax, rcx
    rax = v5647;

    // 0x18178a99f: mov r10, rax
    r10 = v5672;

    // 0x18178a9a6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2818;

    // 0x18178a9ad: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2958;

    // 0x18178a9b4: sub rsi, rdi
    rsi = t68;

    // 0x18178a9b7: mov r9, qword ptr [rbp - 0x88]
    r9 = v4288;

    // 0x18178a9be: mov rax, r9
    rax = v5705;

    // 0x18178a9c5: add rdi, rax
    rdi = v5695;

    // 0x18178a9c8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2971;

    // 0x18178a9cc: sub rcx, rdi
    rcx = t69;

    // 0x18178a9cf: mov r11, qword ptr [rbp - 0x10]
    r11 = v4474;

    // 0x18178a9d3: imul rcx, r11
    rcx = v5723;

    // 0x18178a9d7: add rax, rcx
    rax = v5733;

    // 0x18178a9da: sub rsi, rax
    rsi = t70;

    // 0x18178a9dd: add rcx, rdi
    rcx = t71;

    // 0x18178a9e0: mov rax, rsi
    rax = v5745;

    // 0x18178a9e3: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4611;

    // 0x18178a9ee: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2857;

    // 0x18178a9f2: sub rdi, rcx
    rdi = t72;

    // 0x18178a9f5: sub rdi, rax
    rdi = v5771;

    // 0x18178a9f8: mov r13, qword ptr [rbp - 0x28]
    r13 = v5024;

    // 0x18178a9fc: imul rdi, r13
    rdi = v5779;

    // 0x18178aa00: sub rdx, rcx
    rdx = t73;

    // 0x18178aa03: sub rdx, rax
    rdx = v5793;

    // 0x18178aa06: add rax, rdi
    rax = v5789;

    // 0x18178aa09: sub rdx, rdi
    rdx = t74;

    // 0x18178aa0c: sub rsi, rax
    rsi = t75;

    // 0x18178aa0f: add rcx, rax
    rcx = t76;

    // 0x18178aa12: mov rax, rsi
    rax = v5825;

    // 0x18178aa15: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5053;

    // 0x18178aa19: imul rax, rdi
    rax = t77;

    // 0x18178aa1d: sub rdx, rax
    rdx = t78;

    // 0x18178aa20: sub rsi, rax
    rsi = t79;

    // 0x18178aa23: add rcx, rax
    rcx = t80;

    // 0x18178aa26: mov r12, qword ptr [rbp - 0x80]
    r12 = v5390;

    // 0x18178aa2a: imul rdx, r12
    rdx = v5849;

    // 0x18178aa2e: sub rsi, rdx
    rsi = t81;

    // 0x18178aa31: add rcx, rdx
    rcx = t82;

    // 0x18178aa38: add rcx, rsi
    rcx = v5887;

    // 0x18178aa3b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2999;

    // 0x18178aa53: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2883;

    // 0x18178aa5d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3044;

    // 0x18178aa82: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3091;

    // 0x18178aa89: add rax, r14
    rax = t83;

    // 0x18178aa90: sub rcx, rax
    rcx = v5954;

    // 0x18178aa93: imul rcx, r11
    rcx = v5989;

    // 0x18178aa97: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3110;

    // 0x18178aa9b: sub rdx, rax
    rdx = v6001;

    // 0x18178aa9e: add rax, rcx
    rax = v5997;

    // 0x18178aaa1: sub rdx, rcx
    rdx = t84;

    // 0x18178aab9: sub r14, rax
    r14 = t85;

    // 0x18178aac6: lea rcx, [r14 + rsi]
    rcx = t86;

    // 0x18178aace: sub rdx, rcx
    rdx = v6019;

    // 0x18178aad1: sub r14, rcx
    r14 = v6056;

    // 0x18178aad7: add rax, rcx
    rax = v6088;

    // 0x18178aada: add rdx, rsi
    rdx = t87;

    // 0x18178aadd: mov rcx, rdx
    rcx = v6104;

    // 0x18178aae0: mov r11, r13
    r11 = v5787;

    // 0x18178aae3: imul rcx, r13
    rcx = v6112;

    // 0x18178aae7: sub r14, rcx
    r14 = t88;

    // 0x18178aaea: sub rdx, rcx
    rdx = t89;

    // 0x18178aaed: add rax, rcx
    rax = t90;

    // 0x18178aaf0: add r14, rsi
    r14 = t91;

    // 0x18178aaf3: mov rcx, r14
    rcx = v6144;

    // 0x18178aaf6: imul rcx, rdi
    rcx = t92;

    // 0x18178aafa: sub rdx, rcx
    rdx = t93;

    // 0x18178aafd: sub r14, rcx
    r14 = t94;

    // 0x18178ab00: add rax, rcx
    rax = t95;

    // 0x18178ab03: mov rcx, rdx
    rcx = v6158;

    // 0x18178ab06: imul rcx, r12
    rcx = v6182;

    // 0x18178ab0a: mov rdx, r14
    rdx = v6166;

    // 0x18178ab0d: sub rdx, rcx
    rdx = t96;

    // 0x18178ab10: add rax, rcx
    rax = t97;

    // 0x18178ab13: mov r12, qword ptr [rbp - 0x20]
    r12 = v5524;

    // 0x18178ab1b: add rax, rdx
    rax = v6198;

    // 0x18178ab2f: mov r14, qword ptr [rbp - 0x110]
    r14 = v3131;

    // 0x18178ab46: mov r10, qword ptr [rbp - 0x108]
    r10 = v3404;

    // 0x18178ab54: mov r13, qword ptr [rbp - 0x88]
    r13 = v4288;

    // 0x18178ab5b: mov rax, r13
    rax = v6270;

    // 0x18178ab5e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3189;

    // 0x18178ab69: mov rcx, r9
    rcx = v6252;

    // 0x18178ab6c: sub rcx, rax
    rcx = v6280;

    // 0x18178ab6f: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6282;

    // 0x18178ab74: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3170;

    // 0x18178ab7b: add r8, rdx
    r8 = v6294;

    // 0x18178ab7e: sub r8, rax
    r8 = v6296;

    // 0x18178ab81: sub r10, rax
    r10 = v6262;

    // 0x18178ab84: add rax, rcx
    rax = v6290;

    // 0x18178ab8d: sub rdi, rax
    rdi = t98;

    // 0x18178ab90: mov rcx, rdi
    rcx = v6344;

    // 0x18178ab97: sub r8, rcx
    r8 = v6328;

    // 0x18178ab9a: imul r8, r11
    r8 = v6358;

    // 0x18178ab9e: sub r10, rcx
    r10 = v6336;

    // 0x18178aba1: lea rsi, [rcx + r8]
    rsi = v6366;

    // 0x18178aba8: sub rdi, rsi
    rdi = t99;

    // 0x18178abab: mov r8, rdi
    r8 = v6388;

    // 0x18178abae: imul r8, qword ptr [rbp - 0x18]
    r8 = t100;

    // 0x18178abb3: sub r10, r8
    r10 = t101;

    // 0x18178abb6: mov rcx, r10
    rcx = v6402;

    // 0x18178abc3: add r10, rcx
    r10 = t102;

    // 0x18178abe1: sub rdi, r8
    rdi = t103;

    // 0x18178abe4: add rax, r8
    rax = v6398;

    // 0x18178abe7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5390;

    // 0x18178abeb: imul r10, rsi
    r10 = v6414;

    // 0x18178abef: sub rdi, r10
    rdi = t104;

    // 0x18178abf2: add rax, r10
    rax = t105;

    // 0x18178abf9: add rax, rdi
    rax = v6497;

    // 0x18178ac03: add rdx, qword ptr [rbp - 0x130]
    rdx = t106;

    // 0x18178ac0a: mov rax, rdx
    rax = v6528;

    // 0x18178ac0d: mov dl, byte ptr [rbp - 0x68]
    rdx = t107;

    // 0x18178ac10: or dl, byte ptr [rbp - 0x38]
    rdx = t108;

    // 0x18178ac28: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x18178ac2c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2945;

    // 0x18178ac30: sub rcx, rdi
    rcx = t109;

    // 0x18178ac37: mov r8, r15
    r8 = v5763;

    // 0x18178ac41: add rdi, r11
    rdi = v6562;

    // 0x18178ac48: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2971;

    // 0x18178ac4c: sub rcx, rdi
    rcx = t110;

    // 0x18178ac4f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5024;

    // 0x18178ac53: imul rcx, rdi
    rcx = v6619;

    // 0x18178ac65: add rdx, r10
    rdx = v6644;

    // 0x18178ac68: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4474;

    // 0x18178ac6c: imul rdx, rcx
    rdx = v6646;

    // 0x18178ac88: mov rbx, r8
    rbx = v6585;

    // 0x18178ac8b: sub r10, r15
    r10 = v6671;

    // 0x18178ac9b: mov r8, rdi
    r8 = v6627;

    // 0x18178ac9e: imul r14, rdi
    r14 = v6705;

    // 0x18178aca2: mov rdx, rsi
    rdx = v6483;

    // 0x18178aca8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5053;

    // 0x18178acac: or r8, rdi
    r8 = t111;

    // 0x18178acaf: or r8, rbx
    r8 = v6730;

    // 0x18178acb2: mov rbx, r13
    rbx = v6270;

    // 0x18178acb9: sub r9, rbx
    r9 = v6252;

    // 0x18178acbc: sub rax, rbx
    rax = v6536;

    // 0x18178acbf: add rbx, qword ptr [rbp - 0x40]
    rbx = v6432;

    // 0x18178acc3: imul r9, rcx
    r9 = v6750;

    // 0x18178acc7: sub rax, r9
    rax = t112;

    // 0x18178accd: mov r12, qword ptr [rbp - 0x20]
    r12 = v5524;

    // 0x18178acd1: or r8, r12
    r8 = v6737;

    // 0x18178acd4: imul rax, r8
    rax = t113;

    // 0x18178acd8: add rbx, rax
    rbx = t114;

    // 0x18178acdb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2999;

    // 0x18178ace9: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6629;

    // 0x18178aced: add r11, rbx
    r11 = v6828;

    // 0x18178acf0: mov r9, qword ptr [rbp - 0x70]
    r9 = v6566;

    // 0x18178acf4: sub r9, r11
    r9 = t115;

    // 0x18178acf7: add rbx, qword ptr [rbp - 0x78]
    rbx = t116;

    // 0x18178acfb: mov rcx, r9
    rcx = v6840;

    // 0x18178acfe: imul rcx, rdi
    rcx = t117;

    // 0x18178ad02: mov rax, qword ptr [rbp - 0x50]
    rax = v5501;

    // 0x18178ad06: sub rax, rbx
    rax = t118;

    // 0x18178ad09: sub rax, rcx
    rax = t119;

    // 0x18178ad0c: sub r9, rcx
    r9 = t120;

    // 0x18178ad0f: add rbx, rcx
    rbx = t121;

    // 0x18178ad12: imul rax, rdx
    rax = v6872;

    // 0x18178ad16: mov r11, rdx
    r11 = v6719;

    // 0x18178ad19: sub r9, rax
    r9 = t122;

    // 0x18178ad1c: add rbx, rax
    rbx = t123;

    // 0x18178ad23: add rbx, r9
    rbx = v6910;

    // 0x18178ad2d: mov r9, qword ptr [rbp - 0x148]
    r9 = v2870;

    // 0x18178ad3e: add r9, rcx
    r9 = t124;

    // 0x18178ad41: add r9, qword ptr [rbp - 0x140]
    r9 = t125;

    // 0x18178ad5a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5954;

    // 0x18178ad5e: sub rdx, r13
    rdx = v6971;

    // 0x18178ad61: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6973;

    // 0x18178ad66: sub r9, r13
    r9 = v6953;

    // 0x18178ad69: sub r9, rdx
    r9 = t126;

    // 0x18178ad6c: imul r9, r8
    r9 = t127;

    // 0x18178ad70: add r13, qword ptr [rbp - 0x60]
    r13 = v6037;

    // 0x18178ad77: add r13, r9
    r13 = t128;

    // 0x18178ad81: mov r8, rsi
    r8 = v6815;

    // 0x18178ad84: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2984;

    // 0x18178ad9f: mov al, byte ptr [rbp - 0x38]
    rax = t129;

    // 0x18178ada2: or al, byte ptr [rbp - 1]
    rax = t129;

    // 0x18178adab: or rsi, r12
    rsi = v6794;

    // 0x18178adb2: add rsi, qword ptr [rbp - 0xa8]
    rsi = v3368;

    // 0x18178add1: add rdx, qword ptr [rbp - 0xe8]
    rdx = t130;

    // 0x18178adef: imul rdx, rdi
    rdx = t131;

    // 0x18178adf3: sub r10, rdx
    r10 = t132;

    // 0x18178ae00: add rsi, r10
    rsi = t133;

    // 0x18178ae03: imul rsi, r11
    rsi = v7171;

    // 0x18178ae07: sub r10, rsi
    r10 = t134;

    // 0x18178ae14: add rdi, r10
    rdi = t135;

    // 0x18178ae1b: add rcx, qword ptr [rbp - 0xa0]
    rcx = v2831;

    // 0x18178ae26: add rcx, r15
    rcx = v7213;

    // 0x18178ae2c: add rcx, rdx
    rcx = t136;

    // 0x18178ae2f: add rcx, rsi
    rcx = t137;

    // 0x18178ae32: add rcx, rdi
    rcx = v7245;

    // 0x18178ae3f: add rax, rcx
    rax = t138;

    // 0x18178ae42: add rax, qword ptr [rbp - 0x58]
    rax = t139;

    // 0x18178ae46: mov r12, r8
    r12 = v7040;

    // 0x18178ae50: pop rbp
    rbp = v2057;

    // 0x18040a27b: mov rsp, r12
    rsp = v7279;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5899;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6212;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6509;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6807;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6922;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7021;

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
    rax = v7091;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7323;

    // 0x18014a178: mov rax, rcx
    rax = v7321;

    // 0x18014a185: mov rsi, rcx
    rsi = v7321;

    // 0x18014a188: imul rsi, r11
    rsi = t140;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7429;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t141;

    // 0x18014a193: mov rcx, rsi
    rcx = v7429;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t142;

    // 0x18014a19a: shr rdx, cl
    rdx = t143;

    // 0x18014a19d: xor rdx, rsi
    rdx = t144;

    // 0x18014a1a0: imul rdx, r11
    rdx = t145;

    // 0x18014a1a4: xor rdx, rax
    rdx = t146;

    // 0x18014a1b1: imul rax, rdx
    rax = t147;

    // 0x18014a1bf: xor rcx, rax
    rcx = t148;

    // 0x18014a1d1: imul rdx, rax
    rdx = t149;

    // 0x18014a1df: xor rsi, rdx
    rsi = t150;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7484;

    // 0x18014a1ea: mov rax, r11
    rax = v7514;

    // 0x18014a1ed: mul r10
    rax = t151;
    rdx = t152;

    // 0x18014a1f0: div r8
    rax = t153;
    rdx = t154;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee7f = t162;
    *(uint8_t*)0x7fff001fee7e = t163;
    *(uint8_t*)0x7fff001fee7d = t164;
    *(uint8_t*)0x7fff001fee7c = t165;
    *(uint8_t*)0x7fff001fee7b = t166;
    *(uint8_t*)0x7fff001fee7a = t167;
    *(uint8_t*)0x7fff001fee79 = t168;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t169;
    *(uint8_t*)0x7fff001fee26 = t170;
    *(uint8_t*)0x7fff001fee25 = t171;
    *(uint8_t*)0x7fff001fee24 = t172;
    *(uint8_t*)0x7fff001fee23 = t173;
    *(uint8_t*)0x7fff001fee22 = t174;
    *(uint8_t*)0x7fff001fee21 = t175;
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
    *(uint8_t*)0x7fff001feebf = t176;
    *(uint8_t*)0x7fff001feebe = t177;
    *(uint8_t*)0x7fff001feebd = t178;
    *(uint8_t*)0x7fff001feebc = t179;
    *(uint8_t*)0x7fff001feebb = t180;
    *(uint8_t*)0x7fff001feeba = t181;
    *(uint8_t*)0x7fff001feeb9 = t182;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t183;
    *(uint8_t*)0x7fff001feec6 = t184;
    *(uint8_t*)0x7fff001feec5 = t185;
    *(uint8_t*)0x7fff001feec4 = t186;
    *(uint8_t*)0x7fff001feec3 = t187;
    *(uint8_t*)0x7fff001feec2 = t188;
    *(uint8_t*)0x7fff001feec1 = t189;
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
    *(uint8_t*)0x7fff001feee7 = t190;
    *(uint8_t*)0x7fff001feee6 = t191;
    *(uint8_t*)0x7fff001feee5 = t192;
    *(uint8_t*)0x7fff001feee4 = t193;
    *(uint8_t*)0x7fff001feee3 = t194;
    *(uint8_t*)0x7fff001feee2 = t195;
    *(uint8_t*)0x7fff001feee1 = t196;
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
    *(uint8_t*)0x7fff001feeff = t197;
    *(uint8_t*)0x7fff001feefe = t198;
    *(uint8_t*)0x7fff001feefd = t199;
    *(uint8_t*)0x7fff001feefc = t200;
    *(uint8_t*)0x7fff001feefb = t201;
    *(uint8_t*)0x7fff001feefa = t202;
    *(uint8_t*)0x7fff001feef9 = t203;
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
    *(uint8_t*)0x7fff001fef0f = t204;
    *(uint8_t*)0x7fff001fef0e = t205;
    *(uint8_t*)0x7fff001fef0d = t206;
    *(uint8_t*)0x7fff001fef0c = t207;
    *(uint8_t*)0x7fff001fef0b = t208;
    *(uint8_t*)0x7fff001fef0a = t209;
    *(uint8_t*)0x7fff001fef09 = t210;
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
    *(uint8_t*)0x7fff001fef37 = t211;
    *(uint8_t*)0x7fff001fef36 = t212;
    *(uint8_t*)0x7fff001fef35 = t213;
    *(uint8_t*)0x7fff001fef34 = t214;
    *(uint8_t*)0x7fff001fef33 = t215;
    *(uint8_t*)0x7fff001fef32 = t216;
    *(uint8_t*)0x7fff001fef31 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef7f = t225;
    *(uint8_t*)0x7fff001fef7e = t226;
    *(uint8_t*)0x7fff001fef7d = t227;
    *(uint8_t*)0x7fff001fef7c = t228;
    *(uint8_t*)0x7fff001fef7b = t229;
    *(uint8_t*)0x7fff001fef7a = t230;
    *(uint8_t*)0x7fff001fef79 = t231;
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
    *(uint8_t*)0x7fff001fefbf = t232;
    *(uint8_t*)0x7fff001fefbe = t233;
    *(uint8_t*)0x7fff001fefbd = t234;
    *(uint8_t*)0x7fff001fefbc = t235;
    *(uint8_t*)0x7fff001fefbb = t236;
    *(uint8_t*)0x7fff001fefba = t237;
    *(uint8_t*)0x7fff001fefb9 = t238;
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

    // 0x1803991e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021134d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021135e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181789fbd: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181789fcc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xfd;
    *(uint8_t*)0x7fff001fed86 = 0x46;
    *(uint8_t*)0x7fff001fed85 = 0xcc;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0xbb;
    *(uint8_t*)0x7fff001fed82 = 0xa7;
    *(uint8_t*)0x7fff001fed81 = 0x98;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x181789fd8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x181789fe1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t246;
    *(uint8_t*)0x7fff001fed3e = t247;
    *(uint8_t*)0x7fff001fed3d = t248;
    *(uint8_t*)0x7fff001fed3c = t249;
    *(uint8_t*)0x7fff001fed3b = t250;
    *(uint8_t*)0x7fff001fed3a = t251;
    *(uint8_t*)0x7fff001fed39 = t252;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x181789fed: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x181789ffc: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t253;
    *(uint8_t*)0x7fff001fed06 = t254;
    *(uint8_t*)0x7fff001fed05 = t255;
    *(uint8_t*)0x7fff001fed04 = t256;
    *(uint8_t*)0x7fff001fed03 = t257;
    *(uint8_t*)0x7fff001fed02 = t258;
    *(uint8_t*)0x7fff001fed01 = t259;
    *(uint64_t*)0x7fff001fed00 = v2844;

    // 0x18178a00b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t260;
    *(uint8_t*)0x7fff001fee06 = t261;
    *(uint8_t*)0x7fff001fee05 = t262;
    *(uint8_t*)0x7fff001fee04 = t263;
    *(uint8_t*)0x7fff001fee03 = t264;
    *(uint8_t*)0x7fff001fee02 = t265;
    *(uint8_t*)0x7fff001fee01 = t266;
    *(uint64_t*)0x7fff001fee00 = v2857;

    // 0x18178a017: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t267;
    *(uint8_t*)0x7fff001fecee = t268;
    *(uint8_t*)0x7fff001feced = t269;
    *(uint8_t*)0x7fff001fecec = t270;
    *(uint8_t*)0x7fff001feceb = t271;
    *(uint8_t*)0x7fff001fecea = t272;
    *(uint8_t*)0x7fff001fece9 = t273;
    *(uint64_t*)0x7fff001fece8 = v2870;

    // 0x18178a030: cmp r15, rax
    *(bytes<0>*)<sym> = 0x16e175e8a22b0939;

    // 0x18178a033: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18178a044: cmp r15, rax
    *(bytes<0>*)<sym> = 0x16e175e8a22b093a;

    // 0x18178a061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2932;

    // 0x18178a06d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t274;
    *(uint8_t*)0x7fff001fedc6 = t275;
    *(uint8_t*)0x7fff001fedc5 = t276;
    *(uint8_t*)0x7fff001fedc4 = t277;
    *(uint8_t*)0x7fff001fedc3 = t278;
    *(uint8_t*)0x7fff001fedc2 = t279;
    *(uint8_t*)0x7fff001fedc1 = t280;
    *(uint64_t*)0x7fff001fedc0 = v2945;

    // 0x18178a079: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2958;

    // 0x18178a088: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t281;
    *(uint8_t*)0x7fff001fedee = t282;
    *(uint8_t*)0x7fff001feded = t283;
    *(uint8_t*)0x7fff001fedec = t284;
    *(uint8_t*)0x7fff001fedeb = t285;
    *(uint8_t*)0x7fff001fedea = t286;
    *(uint8_t*)0x7fff001fede9 = t287;
    *(uint64_t*)0x7fff001fede8 = v2971;

    // 0x18178a094: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2984;

    // 0x18178a0b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2999;

    // 0x18178a0c8: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x18178a0e6: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x94;
    *(uint8_t*)0x7fff001fed36 = 0x67;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0x6e;
    *(uint8_t*)0x7fff001fed33 = 0x79;
    *(uint8_t*)0x7fff001fed32 = 0x20;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3044;

    // 0x18178a0f6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x6b;
    *(uint8_t*)0x7fff001fecf6 = 0x97;
    *(uint8_t*)0x7fff001fecf5 = 0xa4;
    *(uint8_t*)0x7fff001fecf4 = 0x92;
    *(uint8_t*)0x7fff001fecf3 = 0x86;
    *(uint8_t*)0x7fff001fecf2 = 0xbf;
    *(uint8_t*)0x7fff001fecf1 = 0x1f;
    *(uint64_t*)0x7fff001fecf0 = v3072;

    // 0x18178a100: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t288;
    *(uint8_t*)0x7fff001fed56 = t289;
    *(uint8_t*)0x7fff001fed55 = t290;
    *(uint8_t*)0x7fff001fed54 = t291;
    *(uint8_t*)0x7fff001fed53 = t292;
    *(uint8_t*)0x7fff001fed52 = t293;
    *(uint8_t*)0x7fff001fed51 = t294;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x18178a10a: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t295;
    *(uint8_t*)0x7fff001fedd6 = t296;
    *(uint8_t*)0x7fff001fedd5 = t297;
    *(uint8_t*)0x7fff001fedd4 = t298;
    *(uint8_t*)0x7fff001fedd3 = t299;
    *(uint8_t*)0x7fff001fedd2 = t300;
    *(uint8_t*)0x7fff001fedd1 = t301;
    *(uint64_t*)0x7fff001fedd0 = v3110;

    // 0x18178a11b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x8f;
    *(uint8_t*)0x7fff001fed26 = 0x91;
    *(uint8_t*)0x7fff001fed25 = 0xf8;
    *(uint8_t*)0x7fff001fed24 = 0x5f;
    *(uint8_t*)0x7fff001fed23 = 0x32;
    *(uint8_t*)0x7fff001fed22 = 0x9d;
    *(uint8_t*)0x7fff001fed21 = 0x42;
    *(uint64_t*)0x7fff001fed20 = v3131;

    // 0x18178a125: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x70;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0x87;
    *(uint8_t*)0x7fff001fed1c = 0xa1;
    *(uint8_t*)0x7fff001fed1b = 0xcd;
    *(uint8_t*)0x7fff001fed1a = 0x42;
    *(uint8_t*)0x7fff001fed19 = 0xcd;
    *(uint64_t*)0x7fff001fed18 = v3149;

    // 0x18178a139: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x75;
    *(uint8_t*)0x7fff001fed0e = 0xb9;
    *(uint8_t*)0x7fff001fed0d = 0xcb;
    *(uint8_t*)0x7fff001fed0c = 0x87;
    *(uint8_t*)0x7fff001fed0b = 0xcb;
    *(uint8_t*)0x7fff001fed0a = 0x28;
    *(uint8_t*)0x7fff001fed09 = 0x77;
    *(uint64_t*)0x7fff001fed08 = v3170;

    // 0x18178a143: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t302;
    *(uint8_t*)0x7fff001fed16 = t303;
    *(uint8_t*)0x7fff001fed15 = t304;
    *(uint8_t*)0x7fff001fed14 = t305;
    *(uint8_t*)0x7fff001fed13 = t306;
    *(uint8_t*)0x7fff001fed12 = t307;
    *(uint8_t*)0x7fff001fed11 = t308;
    *(uint64_t*)0x7fff001fed10 = v3189;

    // 0x18178a151: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178a1cd: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xe3;
    *(uint8_t*)0x7fff001fecfe = 0x13;
    *(uint8_t*)0x7fff001fecfd = 0x1c;
    *(uint8_t*)0x7fff001fecfc = 0x12;
    *(uint8_t*)0x7fff001fecfb = 0x37;
    *(uint8_t*)0x7fff001fecfa = 0x24;
    *(uint8_t*)0x7fff001fecf9 = 0x1c;
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x18178a1e1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x9c;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0xd8;
    *(uint8_t*)0x7fff001fed8c = 0xec;
    *(uint8_t*)0x7fff001fed8b = 0x5a;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0x9c;
    *(uint64_t*)0x7fff001fed88 = v3368;

    // 0x18178a1ec: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3387;

    // 0x18178a1fd: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0x82;
    *(uint8_t*)0x7fff001fed2d = 0x18;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0xea;
    *(uint8_t*)0x7fff001fed2a = 0x11;
    *(uint8_t*)0x7fff001fed29 = 0x33;
    *(uint64_t*)0x7fff001fed28 = v3404;

    // 0x18178a211: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x58;
    *(uint8_t*)0x7fff001fedfa = 0xa8;
    *(uint8_t*)0x7fff001fedf9 = 0xdd;
    *(uint64_t*)0x7fff001fedf8 = v3424;

    // 0x18178a22c: cmp r15, r9
    *(bytes<0>*)<sym> = 0x5684e0752d7491b1;

    // 0x18178a23f: cmp r15, r10
    *(bytes<0>*)<sym> = 0x5684e0752d7491b2;

    // 0x18178a246: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3483;

    // 0x18178a24a: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3279;

    // 0x18178a279: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x420883b7b102aacb;

    // 0x18178a28b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x420883b7b102aacc;

    // 0x18178a292: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3567;

    // 0x18178a33b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3761;

    // 0x18178a349: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v3790;

    // 0x18178a44a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3326;

    // 0x18178a45f: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t316;
    *(uint8_t*)0x7fff001fed5e = t317;
    *(uint8_t*)0x7fff001fed5d = t318;
    *(uint8_t*)0x7fff001fed5c = t319;
    *(uint8_t*)0x7fff001fed5b = t320;
    *(uint8_t*)0x7fff001fed5a = t321;
    *(uint8_t*)0x7fff001fed59 = t322;
    *(uint64_t*)0x7fff001fed58 = v4110;

    // 0x18178a47a: mov qword ptr [r12 + r8], rcx
    *(uint8_t*)0x7 = 0x9c;
    *(uint8_t*)0x6 = 0xda;
    *(uint8_t*)0x5 = 0xd8;
    *(uint8_t*)0x4 = 0xec;
    *(uint8_t*)0x3 = 0x5a;
    *(uint8_t*)0x2 = 0x1b;
    *(uint8_t*)0x1 = 0x9c;
    *(uint64_t*)0x0 = v4139;

    // 0x18178a4ac: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x18031fc8f = 0x0;
    *(uint8_t*)0x18031fc8e = 0x0;
    *(uint8_t*)0x18031fc8d = 0x0;
    *(uint8_t*)0x18031fc8c = 0x0;
    *(uint8_t*)0x18031fc8b = 0x58;
    *(uint8_t*)0x18031fc8a = 0xa8;
    *(uint8_t*)0x18031fc89 = 0xdd;
    *(uint64_t*)0x18031fc88 = v4196;

    // 0x18178a4c6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb5fa415a09414150;

    // 0x18178a4fa: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4288;

    // 0x18178a597: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4474;

    // 0x18178a5e1: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x18031fc97 = 0x0;
    *(uint8_t*)0x18031fc96 = 0x0;
    *(uint8_t*)0x18031fc95 = 0x0;
    *(uint8_t*)0x18031fc94 = 0x0;
    *(uint8_t*)0x18031fc93 = 0x38;
    *(uint8_t*)0x18031fc92 = 0xd5;
    *(uint8_t*)0x18031fc91 = 0xe2;
    *(uint64_t*)0x18031fc90 = v4102;

    // 0x18178a5ff: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1814c82479936a23;

    // 0x18178a613: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4611;

    // 0x18178a759: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0xc5;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0xe9;
    *(uint8_t*)0x7fff001fed74 = 0x5f;
    *(uint8_t*)0x7fff001fed73 = 0x54;
    *(uint8_t*)0x7fff001fed72 = 0x40;
    *(uint8_t*)0x7fff001fed71 = 0x13;
    *(uint64_t*)0x7fff001fed70 = v2883;

    // 0x18178a770: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5024;

    // 0x18178a785: and r12d, edi
    *(bytes<0>*)<sym> = t323;

    // 0x18178a788: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t324;
    *(uint8_t*)0x7fff001fee1e = t325;
    *(uint8_t*)0x7fff001fee1d = t326;
    *(uint8_t*)0x7fff001fee1c = t327;
    *(uint8_t*)0x7fff001fee1b = t328;
    *(uint8_t*)0x7fff001fee1a = t329;
    *(uint8_t*)0x7fff001fee19 = t330;
    *(uint64_t*)0x7fff001fee18 = v5053;

    // 0x18178a7bb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t331;
    *(uint8_t*)0x7fff001fed4e = t332;
    *(uint8_t*)0x7fff001fed4d = t333;
    *(uint8_t*)0x7fff001fed4c = t334;
    *(uint8_t*)0x7fff001fed4b = t335;
    *(uint8_t*)0x7fff001fed4a = t336;
    *(uint8_t*)0x7fff001fed49 = t337;
    *(uint64_t*)0x7fff001fed48 = v5122;

    // 0x18178a8a8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5390;

    // 0x18178a8f2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd76a23e99d5f743b;

    // 0x18178a916: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x9c;
    *(uint8_t*)0x7fff001fede6 = 0xda;
    *(uint8_t*)0x7fff001fede5 = 0xd8;
    *(uint8_t*)0x7fff001fede4 = 0xec;
    *(uint8_t*)0x7fff001fede3 = 0x5a;
    *(uint8_t*)0x7fff001fede2 = 0x1b;
    *(uint8_t*)0x7fff001fede1 = 0x9c;
    *(uint64_t*)0x7fff001fede0 = v5501;

    // 0x18178a994: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5524;

    // 0x18178a9a2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t338;
    *(uint8_t*)0x7fff001fedde = t339;
    *(uint8_t*)0x7fff001feddd = t340;
    *(uint8_t*)0x7fff001feddc = t341;
    *(uint8_t*)0x7fff001feddb = t342;
    *(uint8_t*)0x7fff001fedda = t343;
    *(uint8_t*)0x7fff001fedd9 = t344;
    *(uint64_t*)0x7fff001fedd8 = v5672;

    // 0x18178aa42: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = t345;
    *(uint8_t*)0x7fff001fee46 = t346;
    *(uint8_t*)0x7fff001fee45 = t347;
    *(uint8_t*)0x7fff001fee44 = t348;
    *(uint8_t*)0x7fff001fee43 = t349;
    *(uint8_t*)0x7fff001fee42 = t350;
    *(uint8_t*)0x7fff001fee41 = t351;
    *(uint64_t*)0x7fff001fee40 = v5680;

    // 0x18178aa45: mov qword ptr [rbx + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t352;
    *(uint8_t*)0x7fff001fee7e = t353;
    *(uint8_t*)0x7fff001fee7d = t354;
    *(uint8_t*)0x7fff001fee7c = t355;
    *(uint8_t*)0x7fff001fee7b = t356;
    *(uint8_t*)0x7fff001fee7a = t357;
    *(uint8_t*)0x7fff001fee79 = t358;
    *(uint64_t*)0x7fff001fee78 = v5899;

    // 0x18178aa74: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x16;
    *(uint8_t*)0x7fff001fee06 = 0x62;
    *(uint8_t*)0x7fff001fee05 = 0x52;
    *(uint8_t*)0x7fff001fee04 = 0xe5;
    *(uint8_t*)0x7fff001fee03 = 0xe7;
    *(uint8_t*)0x7fff001fee02 = 0xaf;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v5954;

    // 0x18178aab5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x75;
    *(uint8_t*)0x7fff001fedd6 = 0xad;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0x98;
    *(uint8_t*)0x7fff001fedd3 = 0xc2;
    *(uint8_t*)0x7fff001fedd2 = 0xe8;
    *(uint8_t*)0x7fff001fedd1 = 0xc9;
    *(uint64_t*)0x7fff001fedd0 = v6037;

    // 0x18178ab1e: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t359;
    *(uint8_t*)0x7fff001feebe = t360;
    *(uint8_t*)0x7fff001feebd = t361;
    *(uint8_t*)0x7fff001feebc = t362;
    *(uint8_t*)0x7fff001feebb = t363;
    *(uint8_t*)0x7fff001feeba = t364;
    *(uint8_t*)0x7fff001feeb9 = t365;
    *(uint64_t*)0x7fff001feeb8 = v6212;

    // 0x18178abd7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x8a;
    *(uint8_t*)0x7fff001fedf6 = 0x46;
    *(uint8_t*)0x7fff001fedf5 = 0x34;
    *(uint8_t*)0x7fff001fedf4 = 0x78;
    *(uint8_t*)0x7fff001fedf3 = 0x34;
    *(uint8_t*)0x7fff001fedf2 = 0xd7;
    *(uint8_t*)0x7fff001fedf1 = 0x88;
    *(uint64_t*)0x7fff001fedf0 = v6432;

    // 0x18178abfc: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t366;
    *(uint8_t*)0x7fff001feec6 = t367;
    *(uint8_t*)0x7fff001feec5 = t368;
    *(uint8_t*)0x7fff001feec4 = t369;
    *(uint8_t*)0x7fff001feec3 = t370;
    *(uint8_t*)0x7fff001feec2 = t371;
    *(uint8_t*)0x7fff001feec1 = t372;
    *(uint64_t*)0x7fff001feec0 = v6509;

    // 0x18178ac33: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v6566;

    // 0x18178ac44: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t380;
    *(uint8_t*)0x7fff001fedbe = t381;
    *(uint8_t*)0x7fff001fedbd = t382;
    *(uint8_t*)0x7fff001fedbc = t383;
    *(uint8_t*)0x7fff001fedbb = t384;
    *(uint8_t*)0x7fff001fedba = t385;
    *(uint8_t*)0x7fff001fedb9 = t386;
    *(uint64_t*)0x7fff001fedb8 = v6598;

    // 0x18178ac57: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t387;
    *(uint8_t*)0x7fff001fedee = t388;
    *(uint8_t*)0x7fff001feded = t389;
    *(uint8_t*)0x7fff001fedec = t390;
    *(uint8_t*)0x7fff001fedeb = t391;
    *(uint8_t*)0x7fff001fedea = t392;
    *(uint8_t*)0x7fff001fede9 = t393;
    *(uint64_t*)0x7fff001fede8 = v6629;

    // 0x18178ac70: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x4d;
    *(uint8_t*)0x7fff001fedce = 0x8c;
    *(uint8_t*)0x7fff001fedcd = 0x9b;
    *(uint8_t*)0x7fff001fedcc = 0x9d;
    *(uint8_t*)0x7fff001fedcb = 0x4b;
    *(uint8_t*)0x7fff001fedca = 0x65;
    *(uint8_t*)0x7fff001fedc9 = 0xd7;
    *(uint64_t*)0x7fff001fedc8 = v6656;

    // 0x18178ace2: mov qword ptr [rsi + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t394;
    *(uint8_t*)0x7fff001feee6 = t395;
    *(uint8_t*)0x7fff001feee5 = t396;
    *(uint8_t*)0x7fff001feee4 = t397;
    *(uint8_t*)0x7fff001feee3 = t398;
    *(uint8_t*)0x7fff001feee2 = t399;
    *(uint8_t*)0x7fff001feee1 = t400;
    *(uint64_t*)0x7fff001feee0 = v6807;

    // 0x18178ad26: mov qword ptr [rsi + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t401;
    *(uint8_t*)0x7fff001fef0e = t402;
    *(uint8_t*)0x7fff001fef0d = t403;
    *(uint8_t*)0x7fff001fef0c = t404;
    *(uint8_t*)0x7fff001fef0b = t405;
    *(uint8_t*)0x7fff001fef0a = t406;
    *(uint8_t*)0x7fff001fef09 = t407;
    *(uint64_t*)0x7fff001fef08 = v6922;

    // 0x18178ad7a: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
    *(uint64_t*)0x7fff001fef30 = v7021;

    // 0x18178adb9: mov qword ptr [r8 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x9c;
    *(uint8_t*)0x7fff001fefb6 = 0xda;
    *(uint8_t*)0x7fff001fefb5 = 0xd8;
    *(uint8_t*)0x7fff001fefb4 = 0xec;
    *(uint8_t*)0x7fff001fefb3 = 0x5a;
    *(uint8_t*)0x7fff001fefb2 = 0x1b;
    *(uint8_t*)0x7fff001fefb1 = 0x9c;
    *(uint64_t*)0x7fff001fefb0 = v7091;

    // 0x18178add8: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t415;
    *(uint8_t*)0x7fff001fefde = t416;
    *(uint8_t*)0x7fff001fefdd = t417;
    *(uint8_t*)0x7fff001fefdc = t418;
    *(uint8_t*)0x7fff001fefdb = t419;
    *(uint8_t*)0x7fff001fefda = t420;
    *(uint8_t*)0x7fff001fefd9 = t421;
    *(uint64_t*)0x7fff001fefd8 = v7120;

    // 0x18040a27e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x18040a283;

    // 0x18040a28b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x18040a290;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t422;
    *(uint8_t*)0x7fff001feff6 = t423;
    *(uint8_t*)0x7fff001feff5 = t424;
    *(uint8_t*)0x7fff001feff4 = t425;
    *(uint8_t*)0x7fff001feff3 = t426;
    *(uint8_t*)0x7fff001feff2 = t427;
    *(uint8_t*)0x7fff001feff1 = t428;
    *(uint64_t*)0x7fff001feff0 = v7349;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t429;
    *(uint8_t*)0x7fff001fefee = t430;
    *(uint8_t*)0x7fff001fefed = t431;
    *(uint8_t*)0x7fff001fefec = t432;
    *(uint8_t*)0x7fff001fefeb = t433;
    *(uint8_t*)0x7fff001fefea = t434;
    *(uint8_t*)0x7fff001fefe9 = t435;
    *(uint64_t*)0x7fff001fefe8 = v7307;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v7341;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7335;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t443;
```
