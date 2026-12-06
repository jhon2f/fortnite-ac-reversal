# Devirtualized pseudocode — chain driver_1403dedec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dedec` |
| seed | `0x15508c0017eb5683` |
| insns_emulated | `3670` |
| expected_insns | `1078` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735472` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6215 |
| stmts after lifting | 2263 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 769 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735474
```

## CSE common sub-expressions

```
    t1 = (v3886 - v3810)
    t2 = (v3898 - v3879)
    t3 = (v3908 + v3900)
    t4 = concat(extract<63:8>(v3900), 0x0)
    t5 = concat(extract<63:8>(v3900), 0x1)
    t6 = (v3879 + v3888)
    t7 = (v3933 + v3929)
    t8 = (v4024 - v4017)
    t9 = (v4034 + v4026)
   t10 = (v4017 + v3941)
   t11 = (v4048 + v4044)
   t12 = (v4147 - v4140)
   t13 = (v4157 + v4149)
   t14 = (v4140 + v3941)
   t15 = (v4171 + v4167)
   t16 = (v4270 - v4263)
   t17 = (v4280 + v4272)
   t18 = (v4263 + v3941)
   t19 = (v4294 + v4290)
   t20 = (v4391 - v4384)
   t21 = (v4401 + v4393)
   t22 = (v4384 + v3941)
   t23 = (v4415 + v4411)
   t24 = (v4512 - v4505)
   t25 = (v4522 + v4514)
   t26 = (v4505 + v3941)
   t27 = (v4536 + v4532)
   t28 = (v4635 - v4628)
   t29 = (v4645 + v4637)
   t30 = (v4628 + v3941)
   t31 = (v4659 + v4655)
   t32 = (v3890 - v4764)
   t33 = (v4779 + v4771)
   t34 = (v4798 - v3941)
   t35 = (v4811 + v4791)
   t36 = (v4819 - v4764)
   t37 = (v4831 - v4827)
   t38 = (v4847 + v4839)
   t39 = (v4764 + v3941)
   t40 = (v4857 + v4827)
   t41 = (v5090 ^ v5088)
   t42 = (v5092 * v5088)
   t43 = (v5103 >> 0x3c)
   t44 = (v5112 >> 0x20)
   t45 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
   t46 = (v5130 ^ v5128)
   t47 = (v5132 * v5128)
   t48 = (v5143 >> 0x3c)
   t49 = (v5152 >> 0x20)
   t50 = (v5154 >> (zext<64>(extract<7:0>(v5145)) & 0x3f))
   t51 = (v5121 ^ v5099)
   t52 = (v5168 * v5088)
   t53 = (v5161 ^ v5139)
   t54 = (v5179 * v5128)
   t55 = (v5175 ^ v5186)
   t56 = (v5197 + v5190)
   t57 = (v5209 ^ v5207)
   t58 = (v5211 * v5207)
   t59 = (v5222 >> 0x3c)
   t60 = (v5231 >> 0x20)
   t61 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
   t62 = (v5240 ^ v5218)
   t63 = (v5247 * v5207)
   t64 = (v5254 ^ v5186)
   t65 = (v5265 ^ v5258)
   t66 = (v5276 ^ v5274)
   t67 = (v5278 * v5274)
   t68 = (v5289 >> 0x3c)
   t69 = (v5298 >> 0x20)
   t70 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
   t71 = (v5307 ^ v5285)
   t72 = (v5314 * v5274)
   t73 = (v5321 ^ v5186)
   t74 = (v5332 ^ v5325)
   t75 = (v5334 | v5267)
   t76 = concat(0x0, ((v5353 == 1) ? 0x1 : 0x0))
   t77 = (v3806 ^ v5357)
   t78 = (v5359 * v5357)
   t79 = (v5370 >> 0x3c)
   t80 = (v5379 >> 0x20)
   t81 = (v5381 >> (zext<64>(extract<7:0>(v5372)) & 0x3f))
   t82 = (v5388 ^ v5366)
   t83 = (v5395 * v5357)
   t84 = (v5402 ^ v5186)
   t85 = concat(0x0, ((v5421 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5427)
   t87 = (v5199 * v5435)
   t88 = (v5576 - v5550)
   t89 = (v5578 + 0x2028e)
   t90 = (v5594 + v5550)
   t91 = (v5873 - v5880)
   t92 = (v5896 + v5888)
   t93 = (v6064 - v5972)
   t94 = concat(extract<63:8>(v3941), 0x0)
   t95 = concat(extract<63:8>(v5550), 0x0)
   t96 = (v6329 - v5972)
   t97 = (v6331 - v6091)
   t98 = (v6364 ^ v6360)
   t99 = (v6366 * v6360)
  t100 = (v6377 >> 0x3c)
  t101 = (v6386 >> 0x20)
  t102 = (v6388 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
  t103 = (v6402 + v6352)
  t104 = (v6395 ^ v6373)
  t105 = (v6412 * v6360)
  t106 = (v6425 ^ v6423)
  t107 = (v6427 * v6423)
  t108 = (v6438 >> 0x3c)
  t109 = (v6447 >> 0x20)
  t110 = (v6449 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
  t111 = (v6456 ^ v6434)
  t112 = (v6463 * v6423)
  t113 = (v6523 + v5972)
  t114 = (v6533 - v6525)
  t115 = (v6419 ^ v6470)
  t116 = concat(0x0, ((v6582 == 1) ? 0x1 : 0x0))
  t117 = (v6607 ^ v6605)
  t118 = (v6609 * v6605)
  t119 = (v6620 >> 0x3c)
  t120 = (v6629 >> 0x20)
  t121 = (v6631 >> (zext<64>(extract<7:0>(v6622)) & 0x3f))
  t122 = (v6638 ^ v6616)
  t123 = (v6668 * v6605)
  t124 = (v6675 ^ v6470)
  t125 = concat(extract<63:8>(v3941), ((v6694 == 1) ? 0x1 : 0x0))
  t126 = (v6704 ^ v6702)
  t127 = (v6706 * v6702)
  t128 = (v6717 >> 0x3c)
  t129 = (v6726 >> 0x20)
  t130 = (v6728 >> (zext<64>(extract<7:0>(v6719)) & 0x3f))
  t131 = (v6735 ^ v6713)
  t132 = (v6748 * v6702)
  t133 = zext<?>(v6759)
  t134 = concat(extract<63:8>(v6760), (((v6582 == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v6760), 0x0)
  t136 = (v6755 ^ v6470)
  t137 = concat(0x0, ((v6798 == 1) ? 0x1 : 0x0))
  t138 = (v6804 ^ v6802)
  t139 = (v6806 * v6802)
  t140 = (v6817 >> 0x3c)
  t141 = (v6826 >> 0x20)
  t142 = (v6828 >> (zext<64>(extract<7:0>(v6819)) & 0x3f))
  t143 = (v6835 ^ v6813)
  t144 = (v6842 * v6802)
  t145 = (v6849 ^ v6470)
  t146 = (v6860 - v5972)
  t147 = (v6862 - v6091)
  t148 = (v6894 + v6886)
  t149 = (v6525 + v3778)
  t150 = (v6920 + v6912)
  t151 = (v7002 * v7004)
  t152 = (v7004 + v6994)
  t153 = (v7018 + v6994)
  t154 = (v7006 + v6994)
  t155 = (v7038 | v7040)
  t156 = (v7051 * v7010)
  t157 = (v7020 - v7058)
  t158 = (v7010 - v7058)
  t159 = (v7028 - v7058)
  t160 = (v7058 + v6984)
  t161 = (v7070 - v7096)
  t162 = (v7078 - v7096)
  t163 = (v7086 + v7096)
  t164 = (v7146 + v7138)
  t165 = (v7267 * v7259)
  t166 = (v7273 - v7269)
  t167 = (v7289 + v7269)
  t168 = (v7257 + v7293)
  t169 = (v7259 - v7293)
  t170 = (v7317 - v7293)
  t171 = (v7333 + v7357)
  t172 = (v7349 - v7357)
  t173 = (v7413 - v7420)
  t174 = (v7430 + v7422)
  t175 = (v7444 * v7420)
  t176 = concat(0x0, (((v6798 == 1) ? 0x1 : 0x0) & ((v6694 == 1) ? 0x1 : 0x0)))
  t177 = (v7921 * v7923)
  t178 = (v7990 + v6853)
  t179 = (v8028 + v8020)
  t180 = (v8228 + v6956)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v3791)
  t266 = extract<55:48>(v3791)
  t267 = extract<47:40>(v3791)
  t268 = extract<39:32>(v3791)
  t269 = extract<31:24>(v3791)
  t270 = extract<23:16>(v3791)
  t271 = extract<15:8>(v3791)
  t272 = extract<63:56>(v3812)
  t273 = extract<55:48>(v3812)
  t274 = extract<47:40>(v3812)
  t275 = extract<39:32>(v3812)
  t276 = extract<31:24>(v3812)
  t277 = extract<23:16>(v3812)
  t278 = extract<15:8>(v3812)
  t279 = extract<63:56>(v3851)
  t280 = extract<55:48>(v3851)
  t281 = extract<47:40>(v3851)
  t282 = extract<39:32>(v3851)
  t283 = extract<31:24>(v3851)
  t284 = extract<23:16>(v3851)
  t285 = extract<15:8>(v3851)
  t286 = extract<63:56>(v3941)
  t287 = extract<55:48>(v3941)
  t288 = extract<47:40>(v3941)
  t289 = extract<39:32>(v3941)
  t290 = extract<31:24>(v3941)
  t291 = extract<23:16>(v3941)
  t292 = extract<15:8>(v3941)
  t293 = extract<63:56>(v4879)
  t294 = extract<55:48>(v4879)
  t295 = extract<47:40>(v4879)
  t296 = extract<39:32>(v4879)
  t297 = extract<31:24>(v4879)
  t298 = extract<23:16>(v4879)
  t299 = extract<15:8>(v4879)
  t300 = (v5406 - v5413)
  t301 = (extract<31:0>(v5425) & extract<31:0>(v5355))
  t302 = extract<63:56>(v5428)
  t303 = extract<55:48>(v5428)
  t304 = extract<47:40>(v5428)
  t305 = extract<39:32>(v5428)
  t306 = extract<31:24>(v5427)
  t307 = extract<23:16>(v5427)
  t308 = extract<15:8>(v5427)
  t309 = extract<63:56>(v6091)
  t310 = extract<55:48>(v6091)
  t311 = extract<47:40>(v6091)
  t312 = extract<39:32>(v6091)
  t313 = extract<31:24>(v6091)
  t314 = extract<23:16>(v6091)
  t315 = extract<15:8>(v6091)
  t316 = (v6560 - v6567)
  t317 = (v6679 - v6686)
  t318 = extract<31:0>(v6592)
  t319 = (v6776 - v6783)
  t320 = extract<63:56>(v6956)
  t321 = extract<55:48>(v6956)
  t322 = extract<47:40>(v6956)
  t323 = extract<39:32>(v6956)
  t324 = extract<31:24>(v6956)
  t325 = extract<23:16>(v6956)
  t326 = extract<15:8>(v6956)
  t327 = extract<63:56>(v7171)
  t328 = extract<55:48>(v7171)
  t329 = extract<47:40>(v7171)
  t330 = extract<39:32>(v7171)
  t331 = extract<31:24>(v7171)
  t332 = extract<23:16>(v7171)
  t333 = extract<15:8>(v7171)
  t334 = extract<63:56>(v7390)
  t335 = extract<55:48>(v7390)
  t336 = extract<47:40>(v7390)
  t337 = extract<39:32>(v7390)
  t338 = extract<31:24>(v7390)
  t339 = extract<23:16>(v7390)
  t340 = extract<15:8>(v7390)
  t341 = extract<63:56>(v7470)
  t342 = extract<55:48>(v7470)
  t343 = extract<47:40>(v7470)
  t344 = extract<39:32>(v7470)
  t345 = extract<31:24>(v7470)
  t346 = extract<23:16>(v7470)
  t347 = extract<15:8>(v7470)
  t348 = extract<63:56>(v7935)
  t349 = extract<55:48>(v7935)
  t350 = extract<47:40>(v7935)
  t351 = extract<39:32>(v7935)
  t352 = extract<31:24>(v7935)
  t353 = extract<23:16>(v7935)
  t354 = extract<15:8>(v7935)
  t355 = extract<7:0>(v8302)
  t356 = (0x2 * extract<7:0>(v8302))
  t357 = (0x3 * extract<7:0>(v8302))
  t358 = (0x4 * extract<7:0>(v8302))
  t359 = (0x5 * extract<7:0>(v8302))
  t360 = (0x6 * extract<7:0>(v8302))
  t361 = (0x7 * extract<7:0>(v8302))
  t362 = (0x8 * extract<7:0>(v8302))
  t363 = (0x9 * extract<7:0>(v8302))
  t364 = (0xa * extract<7:0>(v8302))
  t365 = (0xb * extract<7:0>(v8302))
  t366 = (0xc * extract<7:0>(v8302))
  t367 = (0xd * extract<7:0>(v8302))
  t368 = (0xe * extract<7:0>(v8302))
  t369 = (0xf * extract<7:0>(v8302))
  t370 = (0x10 * extract<7:0>(v8302))
  t371 = (0x11 * extract<7:0>(v8302))
  t372 = (0x12 * extract<7:0>(v8302))
  t373 = (0x13 * extract<7:0>(v8302))
  t374 = (0x14 * extract<7:0>(v8302))
  t375 = (0x15 * extract<7:0>(v8302))
  t376 = (0x16 * extract<7:0>(v8302))
  t377 = (0x17 * extract<7:0>(v8302))
  t378 = (0x18 * extract<7:0>(v8302))
  t379 = (0x19 * extract<7:0>(v8302))
  t380 = (0x1a * extract<7:0>(v8302))
  t381 = (0x1b * extract<7:0>(v8302))
  t382 = (0x1c * extract<7:0>(v8302))
  t383 = (0x1d * extract<7:0>(v8302))
  t384 = (0x1e * extract<7:0>(v8302))
  t385 = (0x1f * extract<7:0>(v8302))
  t386 = (0x20 * extract<7:0>(v8302))
  t387 = (0x21 * extract<7:0>(v8302))
  t388 = (0x22 * extract<7:0>(v8302))
  t389 = (0x23 * extract<7:0>(v8302))
  t390 = (0x24 * extract<7:0>(v8302))
  t391 = (0x25 * extract<7:0>(v8302))
  t392 = (0x26 * extract<7:0>(v8302))
  t393 = (0x27 * extract<7:0>(v8302))
  t394 = (0x28 * extract<7:0>(v8302))
  t395 = (0x29 * extract<7:0>(v8302))
  t396 = (0x2a * extract<7:0>(v8302))
  t397 = (0x2b * extract<7:0>(v8302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c6f6e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f7dd2b: mov rbp, rsp
    rbp = v2770;

    // 0x141f7dd35: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141f7dd74: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141f7dd8a: mov rax, r10
    rax = v2851;

    // 0x141f7dd9d: mov rax, rdi
    rax = v2882;

    // 0x141f7dda0: imul rax, rdx
    rax = v2890;

    // 0x141f7ddb6: mov rsi, rdx
    rsi = v2913;

    // 0x141f7dddd: imul rdx, rsi
    rdx = v2955;

    // 0x141f7de01: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141f7de13: mov rsi, r13
    rsi = v3021;

    // 0x141f7de24: mov rax, rsi
    rax = v3045;

    // 0x141f7de2a: mov rcx, rax
    rcx = v3056;

    // 0x141f7de2d: add rbx, rdi
    rbx = v3035;

    // 0x141f7de5d: add rax, rcx
    rax = v3061;

    // 0x141f7de95: mov rcx, rax
    rcx = v3124;

    // 0x141f7dea1: mov r14, rax
    r14 = v3124;

    // 0x141f7ded7: mov r9, rax
    r9 = v3124;

    // 0x141f7df3a: mov rcx, r13
    rcx = v3021;

    // 0x141f7df4b: mov rax, rcx
    rax = v3492;

    // 0x141f7df51: mov rsi, rax
    rsi = v3503;

    // 0x141f7df54: mov rdi, rdx
    rdi = v3504;

    // 0x141f7df6c: mov r15, r13
    r15 = v3021;

    // 0x141f7df83: add rax, rsi
    rax = v3508;

    // 0x141f7df92: mov r8, rax
    r8 = v3553;

    // 0x141f7df98: add r8, r8
    r8 = v3573;

    // 0x141f7df9b: lea rcx, [rax + rsi]
    rcx = v3569;

    // 0x141f7df9f: mov rdi, rcx
    rdi = v3588;

    // 0x141f7dfa2: sub rcx, r8
    rcx = v3588;

    // 0x141f7dfab: mov r8, rax
    r8 = v3553;

    // 0x141f7e001: mov rcx, r8
    rcx = v3741;

    // 0x141f7e004: mov r8, qword ptr [rbp - 0x38]
    r8 = v2913;

    // 0x141f7e008: imul rcx, r8
    rcx = v3760;

    // 0x141f7e00f: mov r9, qword ptr [rbp - 0x40]
    r9 = v2673;

    // 0x141f7e013: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x141f7e01d: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x141f7e029: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x141f7e02d: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x141f7e034: mov rdi, qword ptr [r9 + 0x150]
    rdi = v2403;

    // 0x141f7e03b: mov rsi, qword ptr [r9 + 0x158]
    rsi = v2059;

    // 0x141f7e065: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x141f7e095: mov rbx, rdi
    rbx = v3810;

    // 0x141f7e098: sub r9, rdi
    r9 = t1;

    // 0x141f7e09b: mov rcx, r9
    rcx = v3890;

    // 0x141f7e09e: sub rcx, rsi
    rcx = t2;

    // 0x141f7e0ab: add rdi, rcx
    rdi = t3;

    // 0x141f7e0ae: mov cl, byte ptr [rbp - 2]
    rcx = t4;

    // 0x141f7e0b1: or cl, r8b
    rcx = t5;

    // 0x141f7e0b7: imul rdi, rcx
    rdi = v3910;

    // 0x141f7e0bb: add rsi, rbx
    rsi = t6;

    // 0x141f7e0be: mov r13, rbx
    r13 = v3888;

    // 0x141f7e0c1: add rsi, rdi
    rsi = t7;

    // 0x141f7e0df: mov rdi, r10
    rdi = v2851;

    // 0x141f7e0f2: imul rbx, rcx
    rbx = v3981;

    // 0x141f7e0f6: mov r8, qword ptr [rbp - 0x80]
    r8 = v2847;

    // 0x141f7e11b: mov rdi, r9
    rdi = v3890;

    // 0x141f7e11e: sub rdi, rsi
    rdi = t8;

    // 0x141f7e12b: add rbx, rdi
    rbx = t9;

    // 0x141f7e12e: imul rbx, rcx
    rbx = v4036;

    // 0x141f7e132: add rsi, r13
    rsi = t10;

    // 0x141f7e135: add rsi, rbx
    rsi = t11;

    // 0x141f7e153: mov rdi, r10
    rdi = v2851;

    // 0x141f7e166: imul rbx, rcx
    rbx = v4106;

    // 0x141f7e18b: mov rdi, r9
    rdi = v3890;

    // 0x141f7e18e: sub rdi, rsi
    rdi = t12;

    // 0x141f7e19b: add rbx, rdi
    rbx = t13;

    // 0x141f7e19e: imul rbx, rcx
    rbx = v4159;

    // 0x141f7e1a2: add rsi, r13
    rsi = t14;

    // 0x141f7e1a5: add rsi, rbx
    rsi = t15;

    // 0x141f7e1c3: mov rdi, r10
    rdi = v2851;

    // 0x141f7e1d6: imul rbx, rcx
    rbx = v4229;

    // 0x141f7e1fb: mov rdi, r9
    rdi = v3890;

    // 0x141f7e1fe: sub rdi, rsi
    rdi = t16;

    // 0x141f7e20b: add rbx, rdi
    rbx = t17;

    // 0x141f7e20e: imul rbx, rcx
    rbx = v4282;

    // 0x141f7e212: add rsi, r13
    rsi = t18;

    // 0x141f7e215: add rsi, rbx
    rsi = t19;

    // 0x141f7e243: imul rdi, rcx
    rdi = v4350;

    // 0x141f7e268: mov rdi, r9
    rdi = v3890;

    // 0x141f7e26b: sub rdi, rsi
    rdi = t20;

    // 0x141f7e278: add r10, rdi
    r10 = t21;

    // 0x141f7e27b: imul r10, rcx
    r10 = v4403;

    // 0x141f7e27f: add rsi, r13
    rsi = t22;

    // 0x141f7e282: add rsi, r10
    rsi = t23;

    // 0x141f7e2aa: mov rdi, rbx
    rdi = v4451;

    // 0x141f7e2bd: imul r10, rcx
    r10 = v4471;

    // 0x141f7e2e2: mov rdi, r9
    rdi = v3890;

    // 0x141f7e2e5: sub rdi, rsi
    rdi = t24;

    // 0x141f7e2f2: add r10, rdi
    r10 = t25;

    // 0x141f7e2f5: imul r10, rcx
    r10 = v4524;

    // 0x141f7e2f9: add rsi, r13
    rsi = t26;

    // 0x141f7e2fc: add rsi, r10
    rsi = t27;

    // 0x141f7e31a: mov rdi, rbx
    rdi = v4451;

    // 0x141f7e32d: imul r10, rcx
    r10 = v4594;

    // 0x141f7e352: mov rdi, r9
    rdi = v3890;

    // 0x141f7e355: sub rdi, rsi
    rdi = t28;

    // 0x141f7e362: add r10, rdi
    r10 = t29;

    // 0x141f7e365: imul r10, rcx
    r10 = v4647;

    // 0x141f7e369: add rsi, r13
    rsi = t30;

    // 0x141f7e36c: add rsi, r10
    rsi = t31;

    // 0x141f7e38a: mov rdi, rbx
    rdi = v4451;

    // 0x141f7e39d: imul r10, rcx
    r10 = v4717;

    // 0x141f7e3c7: mov r15, r11
    r15 = v2792;

    // 0x141f7e3cd: sub r9, r10
    r9 = t32;

    // 0x141f7e3da: add rsi, r9
    rsi = t33;

    // 0x141f7e3ea: mov r9, r8
    r9 = v3993;

    // 0x141f7e3f4: sub r9, r13
    r9 = t34;

    // 0x141f7e3f7: add r9, rdi
    r9 = t35;

    // 0x141f7e3fa: imul rsi, rcx
    rsi = v4781;

    // 0x141f7e3fe: sub r9, r10
    r9 = t36;

    // 0x141f7e401: sub r9, rsi
    r9 = t37;

    // 0x141f7e40e: add rdi, r9
    rdi = t38;

    // 0x141f7e411: add r10, r13
    r10 = t39;

    // 0x141f7e414: add r10, rsi
    r10 = t40;

    // 0x141f7e417: mov r8, qword ptr [rbp - 0x30]
    r8 = v2984;

    // 0x141f7e41f: add r10, rdi
    r10 = v4865;

    // 0x141f7e46d: mov r10, rdi
    r10 = v4920;

    // 0x141f7e470: sub r10, rsi
    r10 = v4964;

    // 0x141f7e478: sbb r9, rdi
    r9 = v4943;

    // 0x141f7e483: add r10, rsi
    r10 = v4962;

    // 0x141f7e4ae: imul rsi, rcx
    rsi = v5049;

    // 0x141f7e4c9: mov r10, rdx
    r10 = v3806;

    // 0x141f7e4cc: xor r10, r9
    r10 = t41;

    // 0x141f7e4cf: imul r10, r9
    r10 = t42;

    // 0x141f7e4d3: mov rcx, r10
    rcx = v5099;

    // 0x141f7e4d6: shr rcx, 0x3c
    rcx = t43;

    // 0x141f7e4da: mov rdi, r10
    rdi = v5099;

    // 0x141f7e4dd: shr rdi, 0x20
    rdi = t44;

    // 0x141f7e4e1: shr rdi, cl
    rdi = t45;

    // 0x141f7e4ee: mov rbx, rdx
    rbx = v3806;

    // 0x141f7e4f1: xor rbx, r11
    rbx = t46;

    // 0x141f7e4f4: imul rbx, r11
    rbx = t47;

    // 0x141f7e4f8: mov rcx, rbx
    rcx = v5139;

    // 0x141f7e4fb: shr rcx, 0x3c
    rcx = t48;

    // 0x141f7e4ff: mov rsi, rbx
    rsi = v5139;

    // 0x141f7e502: shr rsi, 0x20
    rsi = t49;

    // 0x141f7e506: shr rsi, cl
    rsi = t50;

    // 0x141f7e509: xor rdi, r10
    rdi = t51;

    // 0x141f7e50c: imul rdi, r9
    rdi = t52;

    // 0x141f7e510: xor rsi, rbx
    rsi = t53;

    // 0x141f7e513: imul rsi, r11
    rsi = t54;

    // 0x141f7e517: xor rdi, rsi
    rdi = t55;

    // 0x141f7e524: add r10, rdi
    r10 = t56;

    // 0x141f7e531: mov r9, rdx
    r9 = v3806;

    // 0x141f7e534: xor r9, rdi
    r9 = t57;

    // 0x141f7e537: imul r9, rdi
    r9 = t58;

    // 0x141f7e53b: mov rcx, r9
    rcx = v5218;

    // 0x141f7e53e: shr rcx, 0x3c
    rcx = t59;

    // 0x141f7e542: mov r11, r9
    r11 = v5218;

    // 0x141f7e545: shr r11, 0x20
    r11 = t60;

    // 0x141f7e549: shr r11, cl
    r11 = t61;

    // 0x141f7e54c: xor r11, r9
    r11 = t62;

    // 0x141f7e54f: imul r11, rdi
    r11 = t63;

    // 0x141f7e553: xor r11, rsi
    r11 = t64;

    // 0x141f7e560: xor r9, r11
    r9 = t65;

    // 0x141f7e56d: mov r11, rdx
    r11 = v3806;

    // 0x141f7e570: xor r11, rdi
    r11 = t66;

    // 0x141f7e573: imul r11, rdi
    r11 = t67;

    // 0x141f7e577: mov rcx, r11
    rcx = v5285;

    // 0x141f7e57a: shr rcx, 0x3c
    rcx = t68;

    // 0x141f7e57e: mov rbx, r11
    rbx = v5285;

    // 0x141f7e581: shr rbx, 0x20
    rbx = t69;

    // 0x141f7e585: shr rbx, cl
    rbx = t70;

    // 0x141f7e588: xor rbx, r11
    rbx = t71;

    // 0x141f7e58b: imul rbx, rdi
    rbx = t72;

    // 0x141f7e58f: xor rbx, rsi
    rbx = t73;

    // 0x141f7e59c: xor rcx, rbx
    rcx = t74;

    // 0x141f7e5a1: or rcx, r9
    rcx = t75;

    // 0x141f7e5a4: sete dil
    rdi = t76;

    // 0x141f7e5b2: xor rdx, r9
    rdx = t77;

    // 0x141f7e5b5: imul rdx, r9
    rdx = t78;

    // 0x141f7e5b9: mov rcx, rdx
    rcx = v5366;

    // 0x141f7e5bc: shr rcx, 0x3c
    rcx = t79;

    // 0x141f7e5c0: mov r11, rdx
    r11 = v5366;

    // 0x141f7e5c3: shr r11, 0x20
    r11 = t80;

    // 0x141f7e5c7: shr r11, cl
    r11 = t81;

    // 0x141f7e5ca: xor r11, rdx
    r11 = t82;

    // 0x141f7e5cd: imul r11, r9
    r11 = t83;

    // 0x141f7e5d1: xor r11, rsi
    r11 = t84;

    // 0x141f7e5e6: sete cl
    rcx = t85;

    // 0x141f7e5e9: and ecx, edi
    rcx = t86;

    // 0x141f7e5eb: mov rbx, rcx
    rbx = v5428;

    // 0x141f7e5ff: mov rdx, r12
    rdx = v4380;

    // 0x141f7e602: xor rdx, rdi
    rdx = v5448;

    // 0x141f7e609: mov rcx, rdx
    rcx = v5459;

    // 0x141f7e610: mov rsi, rdx
    rsi = v5459;

    // 0x141f7e627: mov r11, r12
    r11 = v4380;

    // 0x141f7e62a: xor r11, r9
    r11 = v5495;

    // 0x141f7e631: mov rcx, r11
    rcx = v5506;

    // 0x141f7e638: mov rdx, r11
    rdx = v5506;

    // 0x141f7e64d: imul r10, rbx
    r10 = t87;

    // 0x141f7e654: mov r8, qword ptr [rbp - 0x88]
    r8 = v2834;

    // 0x141f7e66c: sub r11, r10
    r11 = t88;

    // 0x141f7e66f: add r11, 0x2028e
    r11 = t89;

    // 0x141f7e676: imul r11, rcx
    r11 = v5586;

    // 0x141f7e690: mov rbx, rdi
    rbx = v5622;

    // 0x141f7e6a4: mov rdi, r12
    rdi = v4380;

    // 0x141f7e6a7: xor rdi, rsi
    rdi = v5637;

    // 0x141f7e6ae: mov rcx, rdi
    rcx = v5648;

    // 0x141f7e6b5: mov r9, rdi
    r9 = v5648;

    // 0x141f7e6e8: mov rdi, r12
    rdi = v4380;

    // 0x141f7e6f2: xor rdi, rsi
    rdi = v5711;

    // 0x141f7e6f9: mov rcx, rdi
    rcx = v5733;

    // 0x141f7e700: mov r9, rdi
    r9 = v5733;

    // 0x141f7e707: shr r9, cl
    r9 = v5748;

    // 0x141f7e73f: xor r12, rdi
    r12 = v5824;

    // 0x141f7e746: mov rcx, r12
    rcx = v5833;

    // 0x141f7e74d: mov r14, r12
    r14 = v5833;

    // 0x141f7e761: add r11, r10
    r11 = t90;

    // 0x141f7e764: sub r14, r11
    r14 = t91;

    // 0x141f7e771: add rbx, r14
    rbx = t92;

    // 0x141f7e77b: mov r8, rcx
    r8 = v5908;

    // 0x141f7e78c: mov rdi, rax
    rdi = v3804;

    // 0x141f7e796: mov rcx, rdi
    rcx = v5939;

    // 0x141f7e79d: mov rsi, rdi
    rsi = v5939;

    // 0x141f7e7ab: add rbx, r11
    rbx = v5880;

    // 0x141f7e7bf: mov r9, rax
    r9 = v3804;

    // 0x141f7e7c9: mov rcx, r9
    rcx = v6002;

    // 0x141f7e7d0: mov rdx, r9
    rdx = v6002;

    // 0x141f7e7d7: shr rdx, cl
    rdx = v6017;

    // 0x141f7e7e8: mov r14, qword ptr [rbp - 0x38]
    r14 = v2913;

    // 0x141f7e7f9: sub rdi, rbx
    rdi = t93;

    // 0x141f7e803: imul rdi, rcx
    rdi = v6066;

    // 0x141f7e807: mov r8, rdi
    r8 = v6087;

    // 0x141f7e828: mov rdi, rax
    rdi = v3804;

    // 0x141f7e832: mov rcx, rdi
    rcx = v6125;

    // 0x141f7e839: mov r9, rdi
    r9 = v6125;

    // 0x141f7e85a: sete r13b
    r13 = t94;

    // 0x141f7e86c: mov rdi, rax
    rdi = v3804;

    // 0x141f7e876: mov rcx, rdi
    rcx = v6199;

    // 0x141f7e87d: mov r9, rdi
    r9 = v6199;

    // 0x141f7e89e: sete r10b
    r10 = t95;

    // 0x141f7e8b7: mov rcx, rax
    rcx = v6271;

    // 0x141f7e8be: mov rdi, rax
    rdi = v6271;

    // 0x141f7e8d9: mov rax, rdi
    rax = v6311;

    // 0x141f7e8dc: sub rax, rbx
    rax = t96;

    // 0x141f7e8df: mov rdi, r8
    rdi = v6091;

    // 0x141f7e8e9: sub rax, r8
    rax = t97;

    // 0x141f7e8f6: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3812;

    // 0x141f7e8fd: mov rsi, r11
    rsi = v6362;

    // 0x141f7e900: xor rsi, rdx
    rsi = t98;

    // 0x141f7e903: imul rsi, rdx
    rsi = t99;

    // 0x141f7e907: mov rcx, rsi
    rcx = v6373;

    // 0x141f7e90a: shr rcx, 0x3c
    rcx = t100;

    // 0x141f7e90e: mov r9, rsi
    r9 = v6373;

    // 0x141f7e911: shr r9, 0x20
    r9 = t101;

    // 0x141f7e915: shr r9, cl
    r9 = t102;

    // 0x141f7e922: add r8, rax
    r8 = t103;

    // 0x141f7e925: xor r9, rsi
    r9 = t104;

    // 0x141f7e928: imul r9, rdx
    r9 = t105;

    // 0x141f7e936: mov rsi, r11
    rsi = v6362;

    // 0x141f7e939: xor rsi, rax
    rsi = t106;

    // 0x141f7e93c: imul rsi, rax
    rsi = t107;

    // 0x141f7e940: mov rcx, rsi
    rcx = v6434;

    // 0x141f7e943: shr rcx, 0x3c
    rcx = t108;

    // 0x141f7e947: mov rdx, rsi
    rdx = v6434;

    // 0x141f7e94a: shr rdx, 0x20
    rdx = t109;

    // 0x141f7e94e: shr rdx, cl
    rdx = t110;

    // 0x141f7e951: xor rdx, rsi
    rdx = t111;

    // 0x141f7e954: imul rdx, rax
    rdx = t112;

    // 0x141f7e958: and r13b, byte ptr [rbp - 1]
    r13 = t94;

    // 0x141f7e95c: and r13b, r10b
    r13 = t94;

    // 0x141f7e971: mov r14, qword ptr [rbp - 0x30]
    r14 = v2984;

    // 0x141f7e978: lea rsi, [rdi + r8]
    rsi = v6339;

    // 0x141f7e97c: add rsi, rbx
    rsi = t113;

    // 0x141f7e989: sub rdi, rsi
    rdi = t114;

    // 0x141f7e997: xor r9, rdx
    r9 = t115;

    // 0x141f7e9b6: sete al
    rax = t116;

    // 0x141f7e9b9: mov r12, rax
    r12 = v6590;

    // 0x141f7e9cd: mov rax, r11
    rax = v6362;

    // 0x141f7e9d0: xor rax, r9
    rax = t117;

    // 0x141f7e9d3: imul rax, r9
    rax = t118;

    // 0x141f7e9d7: mov rcx, rax
    rcx = v6616;

    // 0x141f7e9da: shr rcx, 0x3c
    rcx = t119;

    // 0x141f7e9de: mov r10, rax
    r10 = v6616;

    // 0x141f7e9e1: shr r10, 0x20
    r10 = t120;

    // 0x141f7e9e5: shr r10, cl
    r10 = t121;

    // 0x141f7e9f2: mov r15, qword ptr [rbp - 0x18]
    r15 = v4879;

    // 0x141f7e9fb: xor r10, rax
    r10 = t122;

    // 0x141f7e9fe: imul r10, r9
    r10 = t123;

    // 0x141f7ea02: xor r10, rdx
    r10 = t124;

    // 0x141f7ea12: sete r13b
    r13 = t125;

    // 0x141f7ea24: mov r9, r11
    r9 = v6362;

    // 0x141f7ea27: xor r9, rax
    r9 = t126;

    // 0x141f7ea2a: imul r9, rax
    r9 = t127;

    // 0x141f7ea2e: mov rcx, r9
    rcx = v6713;

    // 0x141f7ea31: shr rcx, 0x3c
    rcx = t128;

    // 0x141f7ea35: mov r10, r9
    r10 = v6713;

    // 0x141f7ea38: shr r10, 0x20
    r10 = t129;

    // 0x141f7ea3c: shr r10, cl
    r10 = t130;

    // 0x141f7ea49: mov r15, qword ptr [rbp - 0xc8]
    r15 = v5069;

    // 0x141f7ea56: xor r10, r9
    r10 = t131;

    // 0x141f7ea59: imul r10, rax
    r10 = t132;

    // 0x141f7ea5d: mov r9d, r12d
    r9 = t133;

    // 0x141f7ea60: and r9b, r13b
    r9 = t134;

    // 0x141f7ea63: and r9b, r14b
    r9 = t135;

    // 0x141f7ea66: xor r10, rdx
    r10 = t136;

    // 0x141f7ea79: sete r12b
    r12 = t137;

    // 0x141f7ea87: mov r10, r11
    r10 = v6362;

    // 0x141f7ea8a: xor r10, rax
    r10 = t138;

    // 0x141f7ea8d: imul r10, rax
    r10 = t139;

    // 0x141f7ea91: mov rcx, r10
    rcx = v6813;

    // 0x141f7ea94: shr rcx, 0x3c
    rcx = t140;

    // 0x141f7ea98: mov r13, r10
    r13 = v6813;

    // 0x141f7ea9b: shr r13, 0x20
    r13 = t141;

    // 0x141f7ea9f: shr r13, cl
    r13 = t142;

    // 0x141f7eaa2: xor r13, r10
    r13 = t143;

    // 0x141f7eaa5: imul r13, rax
    r13 = t144;

    // 0x141f7eaa9: xor r13, rdx
    r13 = t145;

    // 0x141f7eaac: mov rax, r13
    rax = v6853;

    // 0x141f7eaaf: sub rax, rbx
    rax = t146;

    // 0x141f7eab2: sub rax, qword ptr [rbp - 0xb0]
    rax = t147;

    // 0x141f7eab9: sub rax, r8
    rax = v6870;

    // 0x141f7eabc: sub rax, rdi
    rax = v6878;

    // 0x141f7eac9: add rcx, rax
    rcx = t148;

    // 0x141f7eacc: add rsi, qword ptr [rbp - 0xa8]
    rsi = t149;

    // 0x141f7ead3: add rsi, rdi
    rsi = v6904;

    // 0x141f7eae0: add r15, rsi
    r15 = t150;

    // 0x141f7eaee: mov rbx, rdx
    rbx = v6932;

    // 0x141f7eaf5: add r15, rcx
    r15 = v6922;

    // 0x141f7eb28: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3791;

    // 0x141f7eb2c: imul rcx, rsi
    rcx = t151;

    // 0x141f7eb30: add rsi, rdx
    rsi = t152;

    // 0x141f7eb33: mov rdi, r11
    rdi = v6362;

    // 0x141f7eb36: add rdi, rdx
    rdi = t153;

    // 0x141f7eb39: add rcx, rdx
    rcx = t154;

    // 0x141f7eb3c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5428;

    // 0x141f7eb43: mov rdx, r11
    rdx = v7036;

    // 0x141f7eb46: mov r8, qword ptr [rbp - 0x78]
    r8 = v5558;

    // 0x141f7eb4a: or rdx, r8
    rdx = t155;

    // 0x141f7eb4d: mov r9, qword ptr [rbp - 0x70]
    r9 = v5908;

    // 0x141f7eb51: or rdx, r9
    rdx = v7042;

    // 0x141f7eb54: imul rdx, rsi
    rdx = t156;

    // 0x141f7eb58: sub rdi, rdx
    rdi = t157;

    // 0x141f7eb5b: sub rsi, rdx
    rsi = t158;

    // 0x141f7eb5e: sub rcx, rdx
    rcx = t159;

    // 0x141f7eb61: add rdx, rax
    rdx = t160;

    // 0x141f7eb64: mov r10, qword ptr [rbp - 0x68]
    r10 = v6074;

    // 0x141f7eb68: imul rdi, r10
    rdi = v7062;

    // 0x141f7eb6c: sub rsi, rdi
    rsi = t161;

    // 0x141f7eb6f: sub rcx, rdi
    rcx = t162;

    // 0x141f7eb72: add rdx, rdi
    rdx = t163;

    // 0x141f7eb75: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6490;

    // 0x141f7eb7d: sub rcx, rsi
    rcx = v7108;

    // 0x141f7eb80: add rdx, rsi
    rdx = v7116;

    // 0x141f7eb8d: add rax, rdx
    rax = t164;

    // 0x141f7eb90: mov rdx, rbx
    rdx = v6943;

    // 0x141f7eb93: mov r14, qword ptr [rbp - 0x58]
    r14 = v6543;

    // 0x141f7eb97: or rdx, r14
    rdx = v7158;

    // 0x141f7eb9e: add rax, rcx
    rax = v7148;

    // 0x141f7eba1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x141f7ebb6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2847;

    // 0x141f7ebc2: mov rbx, rdx
    rbx = v7160;

    // 0x141f7ebc9: add rax, rcx
    rax = v7205;

    // 0x141f7ebd3: mov r15, rsi
    r15 = v7179;

    // 0x141f7ebe8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3021;

    // 0x141f7ebef: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3483;

    // 0x141f7ebf9: mov rsi, r11
    rsi = v7036;

    // 0x141f7ebfc: imul rsi, rcx
    rsi = t165;

    // 0x141f7ec03: sub rax, rsi
    rax = t166;

    // 0x141f7ec06: imul rax, r8
    rax = v7281;

    // 0x141f7ec0a: add rax, rsi
    rax = t167;

    // 0x141f7ec0d: add rdx, rax
    rdx = t168;

    // 0x141f7ec10: sub rcx, rax
    rcx = t169;

    // 0x141f7ec13: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3741;

    // 0x141f7ec1a: sub rsi, rax
    rsi = t170;

    // 0x141f7ec1d: mov rax, rcx
    rax = v7309;

    // 0x141f7ec24: add rdx, rax
    rdx = v7301;

    // 0x141f7ec27: sub rsi, rax
    rsi = v7319;

    // 0x141f7ec2a: sub rcx, rax
    rcx = v7309;

    // 0x141f7ec2d: imul rsi, r10
    rsi = v7341;

    // 0x141f7ec31: add rdx, rsi
    rdx = t171;

    // 0x141f7ec34: sub rcx, rsi
    rcx = t172;

    // 0x141f7ec37: mov rax, rbx
    rax = v7215;

    // 0x141f7ec3a: or rax, rdi
    rax = v7124;

    // 0x141f7ec41: add rcx, rdx
    rcx = v7361;

    // 0x141f7ec55: mov r10, qword ptr [rbp - 0x60]
    r10 = v4762;

    // 0x141f7ec5c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3941;

    // 0x141f7ec63: sub rax, rdx
    rax = t173;

    // 0x141f7ec70: add rcx, rax
    rcx = t174;

    // 0x141f7ec81: imul rax, rdx
    rax = t175;

    // 0x141f7ec85: add rdx, rcx
    rdx = v7420;

    // 0x141f7ec88: sub rax, rcx
    rax = v7446;

    // 0x141f7ec90: add rax, rdx
    rax = v7450;

    // 0x141f7eca4: mov rdi, r9
    rdi = v7491;

    // 0x141f7ecbb: mov r15, qword ptr [rbp - 0x120]
    r15 = v3838;

    // 0x141f7ecc2: mov rdx, r15
    rdx = v7526;

    // 0x141f7ecc5: sub rdx, r9
    rdx = v7528;

    // 0x141f7ecc8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3825;

    // 0x141f7eccf: sbb rsi, rcx
    rsi = v7538;

    // 0x141f7ecde: mov r11, r10
    r11 = v7411;

    // 0x141f7ece1: mov r10, qword ptr [rbp - 0x38]
    r10 = v2913;

    // 0x141f7ece8: or r8, rax
    r8 = v7570;

    // 0x141f7ecfa: or rax, r8
    rax = v7577;

    // 0x141f7ed0d: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5622;

    // 0x141f7ed17: or r14, rax
    r14 = v7609;

    // 0x141f7ed1a: mov rax, r14
    rax = v7643;

    // 0x141f7ed24: mov r10, rax
    r10 = v7656;

    // 0x141f7ed27: or r14, rdx
    r14 = v7657;

    // 0x141f7ed2a: mov rsi, rax
    rsi = v7656;

    // 0x141f7ed2d: add rsi, r9
    rsi = v7491;

    // 0x141f7ed30: mov r8, r14
    r8 = v7663;

    // 0x141f7ed36: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2984;

    // 0x141f7ed3f: mov r11, qword ptr [rbp - 0x100]
    r11 = v4920;

    // 0x141f7ed46: sub r11, r9
    r11 = v7701;

    // 0x141f7ed49: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4943;

    // 0x141f7ed50: sbb rbx, rcx
    rbx = v7711;

    // 0x141f7ed53: sub r11, r10
    r11 = v7703;

    // 0x141f7ed56: sbb rbx, r14
    rbx = v7713;

    // 0x141f7ed61: add rsi, r11
    rsi = v7741;

    // 0x141f7ed67: and r12b, byte ptr [rbp - 0x18]
    r12 = t176;

    // 0x141f7ed72: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6590;

    // 0x141f7ed86: mov rax, r15
    rax = v7526;

    // 0x141f7ed9a: add rdx, r9
    rdx = v7797;

    // 0x141f7ed9d: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3825;

    // 0x141f7eda8: add r9, rdx
    r9 = v7801;

    // 0x141f7edab: sub rdi, r10
    rdi = v7495;

    // 0x141f7edb5: sbb rcx, r14
    rcx = v7831;

    // 0x141f7edb8: add rdi, rax
    rdi = v7790;

    // 0x141f7edbe: sub rdi, r11
    rdi = v7841;

    // 0x141f7edc1: sbb rcx, rbx
    rcx = v7849;

    // 0x141f7edcc: add rdi, rsi
    rdi = v7745;

    // 0x141f7edd2: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x141f7edf0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3851;

    // 0x141f7edf7: imul rax, rcx
    rax = t177;

    // 0x141f7edfb: mov r9, qword ptr [rbp - 0x28]
    r9 = v7160;

    // 0x141f7ee03: add rax, rcx
    rax = v7923;

    // 0x141f7ee18: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3778;

    // 0x141f7ee29: mov r8, qword ptr [rbp - 0x50]
    r8 = v6490;

    // 0x141f7ee3e: sub rdx, rax
    rdx = v7956;

    // 0x141f7ee53: add rdx, r13
    rdx = t178;

    // 0x141f7ee56: sub rdx, rsi
    rdx = v8012;

    // 0x141f7ee63: add rdi, rdx
    rdi = t179;

    // 0x141f7ee6b: add rsi, rax
    rsi = v7976;

    // 0x141f7ee78: add rax, rsi
    rax = v8050;

    // 0x141f7ee7b: add rax, rdi
    rax = v8052;

    // 0x141f7ee98: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5558;

    // 0x141f7ee9c: imul rax, rdi
    rax = v8090;

    // 0x141f7eeaa: imul rdi, rcx
    rdi = v8098;

    // 0x141f7eec0: sub rdi, rcx
    rdi = v8100;

    // 0x141f7eed0: imul rdx, qword ptr [rbp - 0x68]
    rdx = v8128;

    // 0x141f7eee9: sub rdi, rsi
    rdi = v8140;

    // 0x141f7eeec: mov r8, rdi
    r8 = v8162;

    // 0x141f7ef07: add rax, rcx
    rax = v8186;

    // 0x141f7ef0d: add rax, rsi
    rax = v8202;

    // 0x141f7ef10: add rax, rdi
    rax = v8210;

    // 0x141f7ef20: add rcx, qword ptr [rbp - 0x20]
    rcx = t180;

    // 0x141f7ef2b: pop rbp
    rbp = v2057;

    // 0x1404363fc: mov rsp, r12
    rsp = v7897;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7171;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7390;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7470;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043640c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dee03: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c6f7f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c6f90: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f7dd2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f7dd54: cmp r11, rax
    *(bytes<0>*)<sym> = 0x31c6edebf31b7d27;

    // 0x141f7dd57: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f7dd67: cmp r11, rax
    *(bytes<0>*)<sym> = 0x31c6edebf31b7d28;

    // 0x141f7dd6d: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2834;

    // 0x141f7dd86: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2847;

    // 0x141f7ddb0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x14615e6b09dd58f2;

    // 0x141f7ddb9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2913;

    // 0x141f7dded: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb12999915049b79c;

    // 0x141f7ddf4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2984;

    // 0x141f7de77: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x141f7deb2: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7deb9: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x627a36c;

    // 0x141f7def8: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7df08: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7df15: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x3411a12;

    // 0x141f7df6f: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3021;

    // 0x141f7dfd0: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7dfd8: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7dff0: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x51;
    *(uint8_t*)0x7fff001fed1e = 0x5a;
    *(uint8_t*)0x7fff001fed1d = 0x8;
    *(uint8_t*)0x7fff001fed1c = 0xd0;
    *(uint8_t*)0x7fff001fed1b = 0x96;
    *(uint8_t*)0x7fff001fed1a = 0x27;
    *(uint8_t*)0x7fff001fed19 = 0xa3;
    *(uint64_t*)0x7fff001fed18 = v3483;

    // 0x141f7dffa: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x94;
    *(uint8_t*)0x7fff001fed2e = 0x93;
    *(uint8_t*)0x7fff001fed2d = 0x43;
    *(uint8_t*)0x7fff001fed2c = 0x3e;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0x4b;
    *(uint8_t*)0x7fff001fed29 = 0x9d;
    *(uint64_t*)0x7fff001fed28 = v3741;

    // 0x141f7e016: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x92;
    *(uint8_t*)0x7fff001fed8e = 0xc1;
    *(uint8_t*)0x7fff001fed8d = 0x57;
    *(uint8_t*)0x7fff001fed8c = 0x39;
    *(uint8_t*)0x7fff001fed8b = 0xa9;
    *(uint8_t*)0x7fff001fed8a = 0xc7;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v3778;

    // 0x141f7e021: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v3791;

    // 0x141f7e042: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t272;
    *(uint8_t*)0x7fff001fed4e = t273;
    *(uint8_t*)0x7fff001fed4d = t274;
    *(uint8_t*)0x7fff001fed4c = t275;
    *(uint8_t*)0x7fff001fed4b = t276;
    *(uint8_t*)0x7fff001fed4a = t277;
    *(uint8_t*)0x7fff001fed49 = t278;
    *(uint64_t*)0x7fff001fed48 = v3812;

    // 0x141f7e050: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3825;

    // 0x141f7e05e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3838;

    // 0x141f7e06c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t279;
    *(uint8_t*)0x7fff001fed0e = t280;
    *(uint8_t*)0x7fff001fed0d = t281;
    *(uint8_t*)0x7fff001fed0c = t282;
    *(uint8_t*)0x7fff001fed0b = t283;
    *(uint8_t*)0x7fff001fed0a = t284;
    *(uint8_t*)0x7fff001fed09 = t285;
    *(uint64_t*)0x7fff001fed08 = v3851;

    // 0x141f7e07d: mov qword ptr [rsi + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v3768;

    // 0x141f7e28f: mov dword ptr [rdi + rsi], r12d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141f7e3a4: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3808;

    // 0x141f7e3ed: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t286;
    *(uint8_t*)0x7fff001fed46 = t287;
    *(uint8_t*)0x7fff001fed45 = t288;
    *(uint8_t*)0x7fff001fed44 = t289;
    *(uint8_t*)0x7fff001fed43 = t290;
    *(uint8_t*)0x7fff001fed42 = t291;
    *(uint8_t*)0x7fff001fed41 = t292;
    *(uint64_t*)0x7fff001fed40 = v3941;

    // 0x141f7e422: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t293;
    *(uint8_t*)0x7fff001fee1e = t294;
    *(uint8_t*)0x7fff001fee1d = t295;
    *(uint8_t*)0x7fff001fee1c = t296;
    *(uint8_t*)0x7fff001fee1b = t297;
    *(uint8_t*)0x7fff001fee1a = t298;
    *(uint8_t*)0x7fff001fee19 = t299;
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x141f7e44b: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x89;
    *(uint8_t*)0x7fff001fed36 = 0xe;
    *(uint8_t*)0x7fff001fed35 = 0x39;
    *(uint8_t*)0x7fff001fed34 = 0x19;
    *(uint8_t*)0x7fff001fed33 = 0xb5;
    *(uint8_t*)0x7fff001fed32 = 0xaa;
    *(uint8_t*)0x7fff001fed31 = 0xae;
    *(uint64_t*)0x7fff001fed30 = v4920;

    // 0x141f7e461: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4943;

    // 0x141f7e486: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x141f7e48d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5011;

    // 0x141f7e4b8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xd0;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0xf0;
    *(uint8_t*)0x7fff001fed6c = 0x72;
    *(uint8_t*)0x7fff001fed6b = 0x34;
    *(uint8_t*)0x7fff001fed6a = 0xcc;
    *(uint8_t*)0x7fff001fed69 = 0x73;
    *(uint64_t*)0x7fff001fed68 = v5069;

    // 0x141f7e5de: cmp r11, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x141f7e5e9: and ecx, edi
    *(bytes<0>*)<sym> = t301;

    // 0x141f7e5ee: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t302;
    *(uint8_t*)0x7fff001fed66 = t303;
    *(uint8_t*)0x7fff001fed65 = t304;
    *(uint8_t*)0x7fff001fed64 = t305;
    *(uint8_t*)0x7fff001fed63 = t306;
    *(uint8_t*)0x7fff001fed62 = t307;
    *(uint8_t*)0x7fff001fed61 = t308;
    *(uint64_t*)0x7fff001fed60 = v5428;

    // 0x141f7e65e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5558;

    // 0x141f7e689: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x22f907fed7538f65;

    // 0x141f7e693: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5622;

    // 0x141f7e6d3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb05b79bd90540e10;

    // 0x141f7e6da: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141f7e6eb: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4380;

    // 0x141f7e728: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6936278ec229b72e;

    // 0x141f7e732: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x141f7e77e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5908;

    // 0x141f7e7e1: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x74;
    *(uint8_t*)0x7fff001fedd6 = 0x44;
    *(uint8_t*)0x7fff001fedd5 = 0x25;
    *(uint8_t*)0x7fff001fedd4 = 0x39;
    *(uint8_t*)0x7fff001fedd3 = 0x8f;
    *(uint8_t*)0x7fff001fedd2 = 0xc1;
    *(uint8_t*)0x7fff001fedd1 = 0x21;
    *(uint64_t*)0x7fff001fedd0 = v4762;

    // 0x141f7e7ff: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6074;

    // 0x141f7e817: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x485daa2f4b0f3ec3;

    // 0x141f7e81a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141f7e857: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x74bdb45260bbb99b;

    // 0x141f7e85e: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141f7e89b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6ade7cbe4b27551a;

    // 0x141f7e8a2: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141f7e8d2: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x86;
    *(uint8_t*)0x7fff001fed5e = 0x3b;
    *(uint8_t*)0x7fff001fed5d = 0x22;
    *(uint8_t*)0x7fff001fed5c = 0xd4;
    *(uint8_t*)0x7fff001fed5b = 0xe;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0xce;
    *(uint64_t*)0x7fff001fed58 = v6311;

    // 0x141f7e8e2: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t309;
    *(uint8_t*)0x7fff001fed86 = t310;
    *(uint8_t*)0x7fff001fed85 = t311;
    *(uint8_t*)0x7fff001fed84 = t312;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v6091;

    // 0x141f7e966: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6490;

    // 0x141f7e98f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6543;

    // 0x141f7e9a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x141f7e9bc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6590;

    // 0x141f7e9f6: movups xmmword ptr [rcx + r15], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x141f7ea0f: cmp r10, rax
    *(bytes<0>*)<sym> = t317;

    // 0x141f7ea5d: mov r9d, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x141f7ea76: cmp r10, rax
    *(bytes<0>*)<sym> = t319;

    // 0x141f7eaf1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6932;

    // 0x141f7eaf8: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t320;
    *(uint8_t*)0x7fff001fee16 = t321;
    *(uint8_t*)0x7fff001fee15 = t322;
    *(uint8_t*)0x7fff001fee14 = t323;
    *(uint8_t*)0x7fff001fee13 = t324;
    *(uint8_t*)0x7fff001fee12 = t325;
    *(uint8_t*)0x7fff001fee11 = t326;
    *(uint64_t*)0x7fff001fee10 = v6956;

    // 0x141f7eba5: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fee47 = t320;
    *(uint8_t*)0x7fff001fee46 = t321;
    *(uint8_t*)0x7fff001fee45 = t322;
    *(uint8_t*)0x7fff001fee44 = t323;
    *(uint8_t*)0x7fff001fee43 = t324;
    *(uint8_t*)0x7fff001fee42 = t325;
    *(uint8_t*)0x7fff001fee41 = t326;
    *(uint64_t*)0x7fff001fee40 = v6956;

    // 0x141f7eba8: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
    *(uint64_t*)0x7fff001fee48 = v7171;

    // 0x141f7ebc5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7160;

    // 0x141f7ebcc: mov qword ptr [rsi + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7228;

    // 0x141f7ec44: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t334;
    *(uint8_t*)0x7fff001fef36 = t335;
    *(uint8_t*)0x7fff001fef35 = t336;
    *(uint8_t*)0x7fff001fef34 = t337;
    *(uint8_t*)0x7fff001fef33 = t338;
    *(uint8_t*)0x7fff001fef32 = t339;
    *(uint8_t*)0x7fff001fef31 = t340;
    *(uint64_t*)0x7fff001fef30 = v7390;

    // 0x141f7ec93: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t341;
    *(uint8_t*)0x7fff001fef96 = t342;
    *(uint8_t*)0x7fff001fef95 = t343;
    *(uint8_t*)0x7fff001fef94 = t344;
    *(uint8_t*)0x7fff001fef93 = t345;
    *(uint8_t*)0x7fff001fef92 = t346;
    *(uint8_t*)0x7fff001fef91 = t347;
    *(uint64_t*)0x7fff001fef90 = v7470;

    // 0x141f7ecaf: sbb qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = 0x0;

    // 0x141f7edd6: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7881;

    // 0x141f7edde: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7889;

    // 0x141f7ee06: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
    *(uint64_t*)0x7fff001fefb0 = v7935;

    // 0x141f7ee7e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xe5;
    *(uint8_t*)0x7fff001fefde = 0x40;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0x52;
    *(uint8_t*)0x7fff001fefda = 0xb3;
    *(uint8_t*)0x7fff001fefd9 = 0x3e;
    *(uint64_t*)0x7fff001fefd8 = v8060;

    // 0x141f7ee86: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xd5;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0x74;
    *(uint8_t*)0x7fff001fefe4 = 0xd9;
    *(uint8_t*)0x7fff001fefe3 = 0xa0;
    *(uint8_t*)0x7fff001fefe2 = 0x9e;
    *(uint8_t*)0x7fff001fefe1 = 0xfe;
    *(uint64_t*)0x7fff001fefe0 = v7982;

    // 0x1404363ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x140436404;

    // 0x14043640c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x140436410;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t355;
    *(uint8_t*)0xe5ed4c0f957340ae = t355;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t356;
    *(uint8_t*)0xe5ed4c0f957340ae = t356;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t357;
    *(uint8_t*)0xe5ed4c0f957340ae = t357;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t358;
    *(uint8_t*)0xe5ed4c0f957340ae = t358;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t359;
    *(uint8_t*)0xe5ed4c0f957340ae = t359;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t360;
    *(uint8_t*)0xe5ed4c0f957340ae = t360;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t361;
    *(uint8_t*)0xe5ed4c0f957340ae = t361;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t362;
    *(uint8_t*)0xe5ed4c0f957340ae = t362;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t363;
    *(uint8_t*)0xe5ed4c0f957340ae = t363;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t364;
    *(uint8_t*)0xe5ed4c0f957340ae = t364;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t365;
    *(uint8_t*)0xe5ed4c0f957340ae = t365;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t366;
    *(uint8_t*)0xe5ed4c0f957340ae = t366;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t367;
    *(uint8_t*)0xe5ed4c0f957340ae = t367;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t368;
    *(uint8_t*)0xe5ed4c0f957340ae = t368;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t369;
    *(uint8_t*)0xe5ed4c0f957340ae = t369;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t370;
    *(uint8_t*)0xe5ed4c0f957340ae = t370;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t371;
    *(uint8_t*)0xe5ed4c0f957340ae = t371;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t372;
    *(uint8_t*)0xe5ed4c0f957340ae = t372;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t373;
    *(uint8_t*)0xe5ed4c0f957340ae = t373;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t374;
    *(uint8_t*)0xe5ed4c0f957340ae = t374;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t375;
    *(uint8_t*)0xe5ed4c0f957340ae = t375;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t376;
    *(uint8_t*)0xe5ed4c0f957340ae = t376;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t377;
    *(uint8_t*)0xe5ed4c0f957340ae = t377;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t378;
    *(uint8_t*)0xe5ed4c0f957340ae = t378;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t379;
    *(uint8_t*)0xe5ed4c0f957340ae = t379;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t380;
    *(uint8_t*)0xe5ed4c0f957340ae = t380;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t381;
    *(uint8_t*)0xe5ed4c0f957340ae = t381;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t382;
    *(uint8_t*)0xe5ed4c0f957340ae = t382;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t383;
    *(uint8_t*)0xe5ed4c0f957340ae = t383;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t384;
    *(uint8_t*)0xe5ed4c0f957340ae = t384;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t385;
    *(uint8_t*)0xe5ed4c0f957340ae = t385;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t386;
    *(uint8_t*)0xe5ed4c0f957340ae = t386;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t387;
    *(uint8_t*)0xe5ed4c0f957340ae = t387;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t388;
    *(uint8_t*)0xe5ed4c0f957340ae = t388;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t389;
    *(uint8_t*)0xe5ed4c0f957340ae = t389;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t390;
    *(uint8_t*)0xe5ed4c0f957340ae = t390;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t391;
    *(uint8_t*)0xe5ed4c0f957340ae = t391;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t392;
    *(uint8_t*)0xe5ed4c0f957340ae = t392;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t393;
    *(uint8_t*)0xe5ed4c0f957340ae = t393;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t394;
    *(uint8_t*)0xe5ed4c0f957340ae = t394;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t395;
    *(uint8_t*)0xe5ed4c0f957340ae = t395;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t396;
    *(uint8_t*)0xe5ed4c0f957340ae = t396;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t397;
    *(uint8_t*)0xe5ed4c0f957340ae = t397;
```
