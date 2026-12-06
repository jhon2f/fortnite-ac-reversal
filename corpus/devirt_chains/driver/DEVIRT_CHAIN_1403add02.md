# Devirtualized pseudocode — chain driver_1403add02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403add02` |
| seed | `0xca048229a804ac6f` |
| insns_emulated | `4000` |
| expected_insns | `7196` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1418852e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3661 |
| raw mem_writes | 2308 |
| stmts after lifting | 5969 |
| constant-only writes before fold | 4400 |
| constant-only writes after fold  | 4400 |
| byte-stores coalesced | 232 |
| stmts killed by DCE | 2971 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001ff430
   r13 = 0xac0db7495a4b5929
   rsp = 0x7fff001fea10
   rip = 0x1418852ee
```

## CSE common sub-expressions

```
    t1 = (v2820 - v2807)
    t2 = (v2888 + v2881)
    t3 = (v2904 + v2896)
    t4 = (v3107 - v2807)
    t5 = (v4400 * v3563)
    t6 = zext<?>(v4406)
    t7 = zext<?>(v4409)
    t8 = (v4417 >> 0x1b)
    t9 = concat(0x0, (((~(v4466) & ~(v4470)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v4474)
   t11 = zext<?>(v4492)
   t12 = (v4477 << 0x1b)
   t13 = (v4507 >> 0x36)
   t14 = concat(0x0, (((~(v4578) & ~(v4582)) == 1) ? 0x1 : 0x0))
   t15 = concat(0x0, ((v4598 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v4602)
   t17 = zext<?>(v4610)
   t18 = (v4410 + v4500)
   t19 = zext<?>(v4620)
   t20 = zext<?>(v4625)
   t21 = (v4626 << 0x36)
   t22 = (v4618 & v4641)
   t23 = (v4643 - v4650)
   t24 = (v4652 + v4634)
   t25 = zext<?>(v4685)
   t26 = zext<?>(v4688)
   t27 = zext<?>(v4697)
   t28 = zext<?>(v4713)
   t29 = (v4714 << 0x1b)
   t30 = (v4698 | v4724)
   t31 = zext<?>(v4738)
   t32 = concat(extract<63:16>(v4611), ((extract<15:0>(v4610) + extract<15:0>(v4520)) + zext<?>(v4748)))
   t33 = zext<?>(v4763)
   t34 = (v4764 << 0x36)
   t35 = (v4731 & v4641)
   t36 = (v4773 - v4650)
   t37 = (v4780 + v4766)
   t38 = (v5856 * v3563)
   t39 = zext<?>(v5862)
   t40 = zext<?>(v5867)
   t41 = (v5877 * v3418)
   t42 = zext<?>(v5888)
   t43 = zext<?>(v5891)
   t44 = (v5899 >> 0x1b)
   t45 = (v5908 >> 0x1b)
   t46 = zext<?>(v5917)
   t47 = zext<?>(v5920)
   t48 = concat(0x0, (((~(v5939) & ~(v5943)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5947)
   t50 = zext<?>(v5956)
   t51 = (v5957 << 0x1b)
   t52 = (v5892 | v5967)
   t53 = (v5858 >> 0x36)
   t54 = (v5884 >> 0x36)
   t55 = zext<?>(v5995)
   t56 = zext<?>(v6004)
   t57 = concat(0x0, (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v6041 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v6045)
   t60 = zext<?>(v6053)
   t61 = zext<?>(v6061)
   t62 = (v6062 << 0x36)
   t63 = (v6079 & v6077)
   t64 = (v6081 | v6070)
   t65 = (v6097 ^ v6095)
   t66 = (v6101 * v6095)
   t67 = (v6112 >> 0x3c)
   t68 = (v6121 >> 0x20)
   t69 = (v6123 >> (zext<64>(extract<7:0>(v6114)) & 0x3f))
   t70 = (v6130 ^ v6108)
   t71 = (v6145 * v6095)
   t72 = (v6158 ^ v6156)
   t73 = (v6160 * v6156)
   t74 = (v6171 >> 0x3c)
   t75 = (v6180 >> 0x20)
   t76 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
   t77 = (v6189 ^ v6167)
   t78 = (v6196 * v6156)
   t79 = (v6203 ^ v6152)
   t80 = (v6216 ^ v6214)
   t81 = (v6220 * v6214)
   t82 = (v6231 >> 0x3c)
   t83 = (v6240 >> 0x20)
   t84 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
   t85 = (v6256 ^ v6207)
   t86 = (v6249 ^ v6227)
   t87 = (v6265 * v6214)
   t88 = (v6272 ^ v6152)
   t89 = (v6283 ^ v6276)
   t90 = (v6285 | v6258)
   t91 = concat(extract<63:8>(v6292), ((v6297 == 1) ? 0x1 : 0x0))
   t92 = (v6314 ^ v6312)
   t93 = (v6327 * v6312)
   t94 = (v6338 >> 0x3c)
   t95 = (v6347 >> 0x20)
   t96 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
   t97 = (v6356 ^ v6334)
   t98 = (v6363 * v6312)
   t99 = concat(extract<63:8>(v6292), 0x0)
  t100 = (v6370 ^ v6152)
  t101 = (v6388 ^ v6381)
  t102 = concat(0x0, ((v6402 == 1) ? 0x1 : 0x0))
  t103 = (v6419 ^ v6417)
  t104 = (v6421 * v6417)
  t105 = (v6432 >> 0x3c)
  t106 = (v6441 >> 0x20)
  t107 = (v6443 >> (zext<64>(extract<7:0>(v6434)) & 0x3f))
  t108 = (v6450 ^ v6428)
  t109 = (v6457 * v6417)
  t110 = (v6464 ^ v6152)
  t111 = (v6486 - v5786)
  t112 = (v6504 + v6496)
  t113 = (v13902 - v13904)
  t114 = (v13970 - v13904)
  t115 = (v13989 - v13914)
  t116 = (v14013 ^ v14009)
  t117 = (v14015 * v14009)
  t118 = (v14026 >> 0x3c)
  t119 = (v14035 >> 0x20)
  t120 = (v14037 >> (zext<64>(extract<7:0>(v14028)) & 0x3f))
  t121 = (v14011 ^ v14059)
  t122 = (v14061 * v14059)
  t123 = (v14072 >> 0x3c)
  t124 = (v14081 >> 0x20)
  t125 = (v14083 >> (zext<64>(extract<7:0>(v14074)) & 0x3f))
  t126 = (v14044 ^ v14022)
  t127 = (v14097 * v14009)
  t128 = (v14090 ^ v14068)
  t129 = (v14119 * v14059)
  t130 = -(v14141)
  t131 = (v14143 - v13904)
  t132 = (v14173 + v14165)
  t133 = (v14183 ^ v14104)
  t134 = (v14203 ^ v14185)
  t135 = (v14223 * v14205)
  t136 = (v14175 + v14225)
  t137 = (v14051 + v13904)
  t138 = (v14237 * v14241)
  t139 = (v14243 - v14051)
  t140 = (v19838 - v19840)
  t141 = (v19840 + v19850)
  t142 = (v19864 - v19854)
  t143 = (v19879 + v19871)
  t144 = -(v19901)
  t145 = extract<63:56>(v2048)
  t146 = extract<55:48>(v2048)
  t147 = extract<47:40>(v2048)
  t148 = extract<39:32>(v2048)
  t149 = extract<31:24>(v2048)
  t150 = extract<23:16>(v2048)
  t151 = extract<15:8>(v2048)
  t152 = extract<63:56>(v2050)
  t153 = extract<55:48>(v2050)
  t154 = extract<47:40>(v2050)
  t155 = extract<39:32>(v2050)
  t156 = extract<31:24>(v2050)
  t157 = extract<23:16>(v2050)
  t158 = extract<15:8>(v2050)
  t159 = extract<63:56>(v2054)
  t160 = extract<55:48>(v2054)
  t161 = extract<47:40>(v2054)
  t162 = extract<39:32>(v2054)
  t163 = extract<31:24>(v2054)
  t164 = extract<23:16>(v2054)
  t165 = extract<15:8>(v2054)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2056)
  t174 = extract<55:48>(v2056)
  t175 = extract<47:40>(v2056)
  t176 = extract<39:32>(v2056)
  t177 = extract<31:24>(v2056)
  t178 = extract<23:16>(v2056)
  t179 = extract<15:8>(v2056)
  t180 = extract<63:56>(v2051)
  t181 = extract<55:48>(v2051)
  t182 = extract<47:40>(v2051)
  t183 = extract<39:32>(v2051)
  t184 = extract<31:24>(v2051)
  t185 = extract<23:16>(v2051)
  t186 = extract<15:8>(v2051)
  t187 = extract<63:56>(v2053)
  t188 = extract<55:48>(v2053)
  t189 = extract<47:40>(v2053)
  t190 = extract<39:32>(v2053)
  t191 = extract<31:24>(v2053)
  t192 = extract<23:16>(v2053)
  t193 = extract<15:8>(v2053)
  t194 = extract<63:56>(v2055)
  t195 = extract<55:48>(v2055)
  t196 = extract<47:40>(v2055)
  t197 = extract<39:32>(v2055)
  t198 = extract<31:24>(v2055)
  t199 = extract<23:16>(v2055)
  t200 = extract<15:8>(v2055)
  t201 = extract<63:56>(v2057)
  t202 = extract<55:48>(v2057)
  t203 = extract<47:40>(v2057)
  t204 = extract<39:32>(v2057)
  t205 = extract<31:24>(v2057)
  t206 = extract<23:16>(v2057)
  t207 = extract<15:8>(v2057)
  t208 = extract<63:56>(v2403)
  t209 = extract<55:48>(v2403)
  t210 = extract<47:40>(v2403)
  t211 = extract<39:32>(v2403)
  t212 = extract<31:24>(v2403)
  t213 = extract<23:16>(v2403)
  t214 = extract<15:8>(v2403)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2049)
  t223 = extract<55:48>(v2049)
  t224 = extract<47:40>(v2049)
  t225 = extract<39:32>(v2049)
  t226 = extract<31:24>(v2049)
  t227 = extract<23:16>(v2049)
  t228 = extract<15:8>(v2049)
  t229 = extract<63:56>(v2807)
  t230 = extract<55:48>(v2807)
  t231 = extract<47:40>(v2807)
  t232 = extract<39:32>(v2807)
  t233 = extract<31:24>(v2807)
  t234 = extract<23:16>(v2807)
  t235 = extract<15:8>(v2807)
  t236 = extract<63:56>(v2820)
  t237 = extract<55:48>(v2820)
  t238 = extract<47:40>(v2820)
  t239 = extract<39:32>(v2820)
  t240 = extract<31:24>(v2820)
  t241 = extract<23:16>(v2820)
  t242 = extract<15:8>(v2820)
  t243 = extract<63:56>(v3418)
  t244 = extract<55:48>(v3418)
  t245 = extract<47:40>(v3418)
  t246 = extract<39:32>(v3418)
  t247 = extract<31:24>(v3418)
  t248 = extract<23:16>(v3418)
  t249 = extract<15:8>(v3418)
  t250 = extract<63:56>(v3457)
  t251 = extract<55:48>(v3457)
  t252 = extract<47:40>(v3457)
  t253 = extract<39:32>(v3457)
  t254 = extract<31:24>(v3457)
  t255 = extract<23:16>(v3457)
  t256 = extract<15:8>(v3457)
  t257 = extract<63:56>(v3483)
  t258 = extract<55:48>(v3483)
  t259 = extract<47:40>(v3483)
  t260 = extract<39:32>(v3483)
  t261 = extract<31:24>(v3483)
  t262 = extract<23:16>(v3483)
  t263 = extract<15:8>(v3483)
  t264 = extract<63:56>(v3524)
  t265 = extract<55:48>(v3524)
  t266 = extract<47:40>(v3524)
  t267 = extract<39:32>(v3524)
  t268 = extract<31:24>(v3524)
  t269 = extract<23:16>(v3524)
  t270 = extract<15:8>(v3524)
  t271 = extract<63:56>(v3563)
  t272 = extract<55:48>(v3563)
  t273 = extract<47:40>(v3563)
  t274 = extract<39:32>(v3563)
  t275 = extract<31:24>(v3563)
  t276 = extract<23:16>(v3563)
  t277 = extract<15:8>(v3563)
  t278 = extract<31:0>(v4402)
  t279 = (v4406 & 0x7ffffff)
  t280 = extract<63:56>(v4419)
  t281 = extract<55:48>(v4419)
  t282 = extract<47:40>(v4419)
  t283 = extract<39:32>(v4419)
  t284 = extract<31:24>(v4419)
  t285 = extract<23:16>(v4419)
  t286 = extract<15:8>(v4419)
  t287 = -(v4409)
  t288 = extract<31:0>((v4472 + v4426))
  t289 = (v4474 & 0x7ffffff)
  t290 = extract<63:56>(v4402)
  t291 = extract<55:48>(v4402)
  t292 = extract<47:40>(v4402)
  t293 = extract<39:32>(v4402)
  t294 = extract<31:24>(v4402)
  t295 = extract<23:16>(v4402)
  t296 = extract<15:8>(v4402)
  t297 = extract<63:56>(v4520)
  t298 = extract<55:48>(v4520)
  t299 = extract<47:40>(v4520)
  t300 = extract<39:32>(v4520)
  t301 = extract<31:24>(v4520)
  t302 = extract<23:16>(v4520)
  t303 = extract<15:8>(v4520)
  t304 = -(v4492)
  t305 = (extract<31:0>(v4600) & extract<31:0>(v4472))
  t306 = (v4602 | extract<31:0>(v4584))
  t307 = extract<31:0>(v4520)
  t308 = (v4610 + v4620)
  t309 = (v4685 + 0xa)
  t310 = (v4688 & 0x7ffffff)
  t311 = (v4697 - v4409)
  t312 = (v4474 + zext<?>(v4707))
  t313 = (v4713 & 0x7ffffff)
  t314 = (v4738 - v4492)
  t315 = ((extract<15:0>(v4610) + extract<15:0>(v4520)) + zext<?>(v4748))
  t316 = zext<?>(v4762)
  t317 = extract<31:0>(v5858)
  t318 = (v5862 & 0x7ffffff)
  t319 = extract<31:0>((v5884 + v5858))
  t320 = (v5888 & 0x7ffffff)
  t321 = extract<31:0>(v5910)
  t322 = (v5917 & 0x7ffffff)
  t323 = (v5867 - v5891)
  t324 = (extract<31:0>(v5901) + extract<31:0>(v5945))
  t325 = (extract<31:0>(v5910) + v5947)
  t326 = (extract<31:0>(v5988) + extract<31:0>(v5981))
  t327 = (v5956 & 0x7ffffff)
  t328 = (v5920 - v6004)
  t329 = (v5947 & 0x7ffffff)
  t330 = (extract<31:0>(v6043) & extract<31:0>(v5945))
  t331 = (v6045 | extract<31:0>(v6027))
  t332 = (v6053 + v5995)
  t333 = extract<63:56>(v6292)
  t334 = extract<55:48>(v6292)
  t335 = extract<47:40>(v6292)
  t336 = extract<39:32>(v6292)
  t337 = extract<31:24>(v6292)
  t338 = extract<23:16>(v6292)
  t339 = extract<15:8>(v6292)
  t340 = extract<63:56>(v6218)
  t341 = extract<55:48>(v6218)
  t342 = extract<47:40>(v6218)
  t343 = extract<39:32>(v6218)
  t344 = extract<31:24>(v6218)
  t345 = extract<23:16>(v6218)
  t346 = extract<15:8>(v6218)
  t347 = extract<63:56>(v6397)
  t348 = extract<55:48>(v6397)
  t349 = extract<47:40>(v6397)
  t350 = extract<39:32>(v6397)
  t351 = extract<31:24>(v6397)
  t352 = extract<23:16>(v6397)
  t353 = extract<15:8>(v6397)
  t354 = extract<63:56>(v6468)
  t355 = extract<55:48>(v6468)
  t356 = extract<47:40>(v6468)
  t357 = extract<39:32>(v6468)
  t358 = extract<31:24>(v6468)
  t359 = extract<23:16>(v6468)
  t360 = extract<15:8>(v6468)
  t361 = extract<63:56>(v14104)
  t362 = extract<55:48>(v14104)
  t363 = extract<47:40>(v14104)
  t364 = extract<39:32>(v14104)
  t365 = extract<31:24>(v14104)
  t366 = extract<23:16>(v14104)
  t367 = extract<15:8>(v14104)
  t368 = extract<63:56>(v14126)
  t369 = extract<55:48>(v14126)
  t370 = extract<47:40>(v14126)
  t371 = extract<39:32>(v14126)
  t372 = extract<31:24>(v14126)
  t373 = extract<23:16>(v14126)
  t374 = extract<15:8>(v14126)
  t375 = extract<63:56>(v14185)
  t376 = extract<55:48>(v14185)
  t377 = extract<47:40>(v14185)
  t378 = extract<39:32>(v14185)
  t379 = extract<31:24>(v14185)
  t380 = extract<23:16>(v14185)
  t381 = extract<15:8>(v14185)
  t382 = extract<63:56>(v14205)
  t383 = extract<55:48>(v14205)
  t384 = extract<47:40>(v14205)
  t385 = extract<39:32>(v14205)
  t386 = extract<31:24>(v14205)
  t387 = extract<23:16>(v14205)
  t388 = extract<15:8>(v14205)
  t389 = extract<63:56>(v14356)
  t390 = extract<55:48>(v14356)
  t391 = extract<47:40>(v14356)
  t392 = extract<39:32>(v14356)
  t393 = extract<31:24>(v14356)
  t394 = extract<23:16>(v14356)
  t395 = extract<15:8>(v14356)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422c154a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418813ac: mov rbp, rsp
    rbp = v2770;

    // 0x1418813af: sub rsp, 0x420
    rsp = 0x7fff001fea10;

    // 0x1418813b6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1418813c5: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1418813cd: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1418813d9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1418813e8: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141881424: sub rcx, rdi
    rcx = t1;

    // 0x141881427: add rcx, rax
    rcx = t2;

    // 0x141881434: add r11, rcx
    r11 = t3;

    // 0x141881478: mov rcx, rsi
    rcx = v2792;

    // 0x14188149b: mov rsi, r9
    rsi = v3001;

    // 0x14188149e: xor rsi, rdi
    rsi = v3003;

    // 0x1418814a5: mov rcx, rsi
    rcx = v3014;

    // 0x1418814ac: mov rdx, rsi
    rdx = v3014;

    // 0x1418814c0: mov r14, r9
    r14 = v3001;

    // 0x1418814c3: xor r14, rbx
    r14 = v3043;

    // 0x1418814ca: mov rcx, r14
    rcx = v3054;

    // 0x1418814d1: mov rax, r14
    rax = v3054;

    // 0x1418814e9: mov rsi, rax
    rsi = v3101;

    // 0x1418814f3: sub rax, qword ptr [rbp - 0x48]
    rax = t4;

    // 0x1418814f7: sub rax, r11
    rax = v3109;

    // 0x141881521: mov rdi, rsi
    rdi = v3105;

    // 0x14188154b: mov r14, r9
    r14 = v3001;

    // 0x14188154e: xor r14, rdx
    r14 = v3215;

    // 0x141881555: mov rcx, r14
    rcx = v3237;

    // 0x14188155c: mov r13, r12
    r13 = v2673;

    // 0x14188155f: mov r12, r14
    r12 = v3237;

    // 0x141881573: mov r15, rdi
    r15 = v3184;

    // 0x141881599: or rcx, rsi
    rcx = v3195;

    // 0x1418815aa: mov r12, r9
    r12 = v3001;

    // 0x1418815ad: xor r12, rdx
    r12 = v3344;

    // 0x1418815b4: mov rcx, r12
    rcx = v3355;

    // 0x1418815bb: mov rsi, r12
    rsi = v3355;

    // 0x1418815c5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2807;

    // 0x1418815c9: add rcx, r11
    rcx = v3384;

    // 0x1418815d3: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1418815de: mov rdi, qword ptr [r13 + 8]
    rdi = v2048;

    // 0x1418815ff: mov rdi, qword ptr [r13 + 0x30]
    rdi = v2050;

    // 0x141881615: mov rdi, qword ptr [r13 + 0x50]
    rdi = v2054;

    // 0x141881636: mov r9, qword ptr [r13 + 0xa8]
    r9 = v2315;

    // 0x14188163d: mov rdi, qword ptr [r13 + 0xe8]
    rdi = v2051;

    // 0x141881661: mov rdi, qword ptr [r13 + 0x170]
    rdi = v2049;

    // 0x1418816b6: imul r10, rax
    r10 = v2993;

    // 0x1418816ba: mov r11, rax
    r11 = v3661;

    // 0x1418816ce: mov rax, rcx
    rax = v3678;

    // 0x1418816d1: mov rbx, rcx
    rbx = v3678;

    // 0x1418816da: mov r15, qword ptr [rbp - 0x40]
    r15 = v2866;

    // 0x1418816f4: mov rcx, r9
    rcx = v3522;

    // 0x1418816fa: mov r10, rdx
    r10 = v3676;

    // 0x141881737: imul rdx, r11
    rdx = v3767;

    // 0x14188173b: mov rax, rbx
    rax = v3688;

    // 0x141881780: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v2792;

    // 0x14188178d: imul rdx, r11
    rdx = v3858;

    // 0x141881791: mov rax, rbx
    rax = v3688;

    // 0x1418817bf: imul rdx, r11
    rdx = v3951;

    // 0x1418817c3: mov rax, rbx
    rax = v3688;

    // 0x14188186e: imul rdx, r11
    rdx = v4121;

    // 0x141881882: imul rsi, r11
    rsi = v4064;

    // 0x141881886: mov rax, rbx
    rax = v3688;

    // 0x14188188c: mov r9, rax
    r9 = v4185;

    // 0x14188188f: mov rax, r10
    rax = v3746;

    // 0x1418818a3: add rax, rcx
    rax = v4216;

    // 0x1418818ad: sub rbx, rcx
    rbx = v4224;

    // 0x1418818f5: add rcx, rdx
    rcx = v4320;

    // 0x14188193f: imul r14, qword ptr [rbp - 0x130]
    r14 = t5;

    // 0x141881947: lea edx, [r14 + r9]
    rdx = t6;

    // 0x14188194b: and edx, r12d
    rdx = t7;

    // 0x14188194e: mov rax, r14
    rax = v4402;

    // 0x141881951: shr rax, 0x1b
    rax = t8;

    // 0x141881955: mov rdi, rax
    rdi = v4419;

    // 0x14188195f: mov r15, r9
    r15 = v4383;

    // 0x141881970: seta bl
    rbx = t9;

    // 0x141881973: lea esi, [rbx + rdi]
    rsi = t10;

    // 0x141881976: lea r10d, [rsi + r15]
    r10 = t10;

    // 0x141881981: mov r13d, r10d
    r13 = t10;

    // 0x141881984: and r13d, r12d
    r13 = t11;

    // 0x141881987: shl r10, 0x1b
    r10 = t12;

    // 0x14188198b: mov rdi, r14
    rdi = v4402;

    // 0x141881995: shr rdi, 0x36
    rdi = t13;

    // 0x1418819a0: mov r8, r9
    r8 = v4383;

    // 0x1418819bb: seta r11b
    r11 = t14;

    // 0x1418819c7: sete cl
    rcx = t15;

    // 0x1418819ca: and ecx, ebx
    rcx = t16;

    // 0x1418819cc: or ecx, r11d
    rcx = t17;

    // 0x1418819cf: lea rax, [rdx + r10]
    rax = t18;

    // 0x1418819d3: lea ebx, [rdi + r9]
    rbx = t19;

    // 0x1418819d7: mov r11d, ecx
    r11 = t17;

    // 0x1418819da: add r11d, ebx
    r11 = t20;

    // 0x1418819dd: shl r11, 0x36
    r11 = t21;

    // 0x1418819eb: and rax, rdi
    rax = t22;

    // 0x1418819f5: sub rax, r10
    rax = t23;

    // 0x1418819f8: add rax, r11
    rax = t24;

    // 0x1418819fb: mov r9, qword ptr [rbp - 0x58]
    r9 = v2949;

    // 0x141881a0a: lea r11d, [r14 + r8]
    r11 = t25;

    // 0x141881a0e: add r11d, 0xa
    r11 = t26;

    // 0x141881a12: and r11d, r12d
    r11 = t27;

    // 0x141881a18: adc esi, r15d
    rsi = t28;

    // 0x141881a1b: mov edx, esi
    rdx = t28;

    // 0x141881a1d: shl rsi, 0x1b
    rsi = t29;

    // 0x141881a21: or r11, rsi
    r11 = t30;

    // 0x141881a24: and edx, r12d
    rdx = t31;

    // 0x141881a2a: adc cx, bx
    rcx = t32;

    // 0x141881a2d: movzx eax, cx
    rax = t33;

    // 0x141881a30: shl rax, 0x36
    rax = t34;

    // 0x141881a34: and r11, rdi
    r11 = t35;

    // 0x141881a37: sub r11, r10
    r11 = t36;

    // 0x141881a3a: add r11, rax
    r11 = t37;

    // 0x141881a47: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2805;

    // 0x141881a4e: mov rax, r10
    rax = v4798;

    // 0x141881a51: xor rax, rdi
    rax = v4796;

    // 0x141881a58: mov rcx, rax
    rcx = v4809;

    // 0x141881a5f: mov rdx, rax
    rdx = v4809;

    // 0x141881a76: mov rax, r10
    rax = v4798;

    // 0x141881a79: xor rax, r13
    rax = v4845;

    // 0x141881a80: mov rcx, rax
    rcx = v4856;

    // 0x141881a87: mov rsi, rax
    rsi = v4856;

    // 0x141881aa9: mov rax, r10
    rax = v4798;

    // 0x141881aac: xor rax, r8
    rax = v4907;

    // 0x141881ab3: mov rcx, rax
    rcx = v4918;

    // 0x141881aba: mov rdi, rax
    rdi = v4918;

    // 0x141881af2: mov rdx, r10
    rdx = v4798;

    // 0x141881af5: xor rdx, r8
    rdx = v4984;

    // 0x141881afc: mov rcx, rdx
    rcx = v4995;

    // 0x141881b03: mov rdi, rdx
    rdi = v4995;

    // 0x141881b3a: mov rdi, r10
    rdi = v4798;

    // 0x141881b3d: xor rdi, rax
    rdi = v5071;

    // 0x141881b44: mov rcx, rdi
    rcx = v5082;

    // 0x141881b4b: mov r8, rdi
    r8 = v5082;

    // 0x141881b55: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4083;

    // 0x141881b5c: mov r9, qword ptr [rbp - 0x20]
    r9 = v4197;

    // 0x141881b60: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4351;

    // 0x141881b8c: mov rsi, rax
    rsi = v5160;

    // 0x141881ba0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3001;

    // 0x141881ba4: xor rdi, rax
    rdi = v5180;

    // 0x141881bab: mov rcx, rdi
    rcx = v5191;

    // 0x141881bb2: mov rdx, rdi
    rdx = v5191;

    // 0x141881bce: sub rdx, r13
    rdx = v5231;

    // 0x141881bde: imul r9, qword ptr [rbp - 0x48]
    r9 = v5252;

    // 0x141881bed: mov rdx, r10
    rdx = v4798;

    // 0x141881bf0: xor rdx, rax
    rdx = v5264;

    // 0x141881bf7: mov rcx, rdx
    rcx = v5275;

    // 0x141881bfe: mov r14, rdx
    r14 = v5275;

    // 0x141881c08: add r9, r13
    r9 = v5260;

    // 0x141881c1c: mov rdx, r10
    rdx = v4798;

    // 0x141881c1f: xor rdx, rax
    rdx = v5323;

    // 0x141881c26: mov rcx, rdx
    rcx = v5334;

    // 0x141881c2d: mov rsi, rdx
    rsi = v5334;

    // 0x141881c3e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2866;

    // 0x141881c45: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2833;

    // 0x141881c6a: mov r13, rcx
    r13 = v5410;

    // 0x141881c93: mov rsi, r10
    rsi = v4798;

    // 0x141881c96: xor rsi, rdx
    rsi = v5452;

    // 0x141881c9d: mov rcx, rsi
    rcx = v5463;

    // 0x141881ca4: mov rdi, rsi
    rdi = v5463;

    // 0x141881cde: mov rdi, r10
    rdi = v4798;

    // 0x141881ce1: mov rbx, r10
    rbx = v4798;

    // 0x141881ce4: xor rdi, rsi
    rdi = v5546;

    // 0x141881ceb: mov rcx, rdi
    rcx = v5559;

    // 0x141881cf2: mov r8, rdi
    r8 = v5559;

    // 0x141881cfc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4236;

    // 0x141881d03: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4332;

    // 0x141881d0a: mov r12, qword ptr [rbp - 0x28]
    r12 = v4366;

    // 0x141881d41: mov rsi, rbx
    rsi = v5550;

    // 0x141881d44: xor rsi, rdi
    rsi = v5652;

    // 0x141881d4b: mov rcx, rsi
    rcx = v5663;

    // 0x141881d52: mov r8, rsi
    r8 = v5663;

    // 0x141881d7a: mov rax, r8
    rax = v5728;

    // 0x141881d80: sub rax, r13
    rax = v5748;

    // 0x141881d90: add r13, r9
    r13 = v5304;

    // 0x141881d97: add r13, rcx
    r13 = v5774;

    // 0x141881d9d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2949;

    // 0x141881dc3: mov r14, rcx
    r14 = v5839;

    // 0x141881dd7: imul rcx, qword ptr [rbp - 0x130]
    rcx = t38;

    // 0x141881ddf: mov r8d, ecx
    r8 = t39;

    // 0x141881de7: and r8d, esi
    r8 = t40;

    // 0x141881df7: imul rax, qword ptr [rbp - 0x128]
    rax = t41;

    // 0x141881dff: lea r10d, [rax + rcx]
    r10 = t42;

    // 0x141881e03: and r10d, esi
    r10 = t43;

    // 0x141881e06: mov rdx, rax
    rdx = v5884;

    // 0x141881e09: shr rdx, 0x1b
    rdx = t44;

    // 0x141881e0d: mov r9, rcx
    r9 = v5858;

    // 0x141881e10: shr r9, 0x1b
    r9 = t45;

    // 0x141881e14: mov ebx, r9d
    rbx = t46;

    // 0x141881e17: and ebx, esi
    rbx = t47;

    // 0x141881e24: seta sil
    rsi = t48;

    // 0x141881e28: add edx, esi
    rdx = t49;

    // 0x141881e2a: add r9d, edx
    r9 = t50;

    // 0x141881e2d: mov r8d, r9d
    r8 = t50;

    // 0x141881e30: shl r9, 0x1b
    r9 = t51;

    // 0x141881e34: or r10, r9
    r10 = t52;

    // 0x141881e37: shr rcx, 0x36
    rcx = t53;

    // 0x141881e3b: shr rax, 0x36
    rax = t54;

    // 0x141881e3f: add eax, ecx
    rax = t55;

    // 0x141881e41: and r8d, r12d
    r8 = t56;

    // 0x141881e49: seta cl
    rcx = t57;

    // 0x141881e55: sete r8b
    r8 = t58;

    // 0x141881e59: and r8d, esi
    r8 = t59;

    // 0x141881e5c: or r8d, ecx
    r8 = t60;

    // 0x141881e5f: add r8d, eax
    r8 = t61;

    // 0x141881e62: shl r8, 0x36
    r8 = t62;

    // 0x141881e70: mov rcx, r10
    rcx = v5974;

    // 0x141881e73: and rcx, rax
    rcx = t63;

    // 0x141881e76: or rcx, r8
    rcx = t64;

    // 0x141881e83: mov rsi, rcx
    rsi = v6088;

    // 0x141881e86: mov r9, rcx
    r9 = v6088;

    // 0x141881e89: xor rsi, rdx
    rsi = t65;

    // 0x141881e8c: imul rsi, rdx
    rsi = t66;

    // 0x141881e90: mov rcx, rsi
    rcx = v6108;

    // 0x141881e93: shr rcx, 0x3c
    rcx = t67;

    // 0x141881e97: mov rax, rsi
    rax = v6108;

    // 0x141881e9a: shr rax, 0x20
    rax = t68;

    // 0x141881e9e: shr rax, cl
    rax = t69;

    // 0x141881ea8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4670;

    // 0x141881eaf: movdqu xmm0, xmmword ptr [r8 + rcx]
    zmm0 = 0x0;

    // 0x141881eb5: movdqu xmm1, xmmword ptr [r11 + rcx]
    zmm1 = 0x0;

    // 0x141881ebb: xor rax, rsi
    rax = t70;

    // 0x141881ebe: imul rax, rdx
    rax = t71;

    // 0x141881ecc: mov r8, r9
    r8 = v6099;

    // 0x141881ecf: xor r8, rsi
    r8 = t72;

    // 0x141881ed2: imul r8, rsi
    r8 = t73;

    // 0x141881ed6: mov rcx, r8
    rcx = v6167;

    // 0x141881ed9: shr rcx, 0x3c
    rcx = t74;

    // 0x141881edd: mov rdx, r8
    rdx = v6167;

    // 0x141881ee0: shr rdx, 0x20
    rdx = t75;

    // 0x141881ee4: shr rdx, cl
    rdx = t76;

    // 0x141881ee7: xor rdx, r8
    rdx = t77;

    // 0x141881eea: imul rdx, rsi
    rdx = t78;

    // 0x141881eee: xor rdx, rax
    rdx = t79;

    // 0x141881efb: mov r8, r9
    r8 = v6099;

    // 0x141881efe: mov r10, r9
    r10 = v6099;

    // 0x141881f01: xor r8, rsi
    r8 = t80;

    // 0x141881f04: imul r8, rsi
    r8 = t81;

    // 0x141881f08: mov rcx, r8
    rcx = v6227;

    // 0x141881f0b: shr rcx, 0x3c
    rcx = t82;

    // 0x141881f0f: mov r9, r8
    r9 = v6227;

    // 0x141881f12: shr r9, 0x20
    r9 = t83;

    // 0x141881f16: shr r9, cl
    r9 = t84;

    // 0x141881f23: xor rcx, rdx
    rcx = t85;

    // 0x141881f26: xor r9, r8
    r9 = t86;

    // 0x141881f29: imul r9, rsi
    r9 = t87;

    // 0x141881f2d: xor r9, rax
    r9 = t88;

    // 0x141881f3a: xor rdx, r9
    rdx = t89;

    // 0x141881f3d: or rdx, rcx
    rdx = t90;

    // 0x141881f47: sete dl
    rdx = t91;

    // 0x141881f54: mov r8, r10
    r8 = v6218;

    // 0x141881f5e: xor r8, rsi
    r8 = t92;

    // 0x141881f61: imul r8, rsi
    r8 = t93;

    // 0x141881f65: mov rcx, r8
    rcx = v6334;

    // 0x141881f68: shr rcx, 0x3c
    rcx = t94;

    // 0x141881f6c: mov r9, r8
    r9 = v6334;

    // 0x141881f6f: shr r9, 0x20
    r9 = t95;

    // 0x141881f73: shr r9, cl
    r9 = t96;

    // 0x141881f76: xor r9, r8
    r9 = t97;

    // 0x141881f79: imul r9, rsi
    r9 = t98;

    // 0x141881f7d: and dl, dil
    rdx = t99;

    // 0x141881f80: xor r9, rax
    r9 = t100;

    // 0x141881f8f: xor rcx, r9
    rcx = t101;

    // 0x141881f99: sete dil
    rdi = t102;

    // 0x141881fa7: mov r8, r10
    r8 = v6218;

    // 0x141881faa: xor r8, rsi
    r8 = t103;

    // 0x141881fad: imul r8, rsi
    r8 = t104;

    // 0x141881fb1: mov rcx, r8
    rcx = v6428;

    // 0x141881fb4: shr rcx, 0x3c
    rcx = t105;

    // 0x141881fb8: mov r9, r8
    r9 = v6428;

    // 0x141881fbb: shr r9, 0x20
    r9 = t106;

    // 0x141881fbf: shr r9, cl
    r9 = t107;

    // 0x141881fc2: xor r9, r8
    r9 = t108;

    // 0x141881fc5: imul r9, rsi
    r9 = t109;

    // 0x141881fc9: xor r9, rax
    r9 = t110;

    // 0x141881fd3: mov rax, r9
    rax = v6468;

    // 0x141881fd6: sub rax, r13
    rax = t111;

    // 0x141881fd9: sub rax, r14
    rax = v6488;

    // 0x141881fe6: add rcx, rax
    rcx = t112;

    // 0x141882007: mov rdx, rax
    rdx = v6551;

    // 0x14188200e: mov r13, qword ptr [rbp - 0x30]
    r13 = v3589;

    // 0x141882012: mov rsi, r13
    rsi = v6562;

    // 0x141882023: mov rcx, rax
    rcx = v6551;

    // 0x14188202a: mov r8, r13
    r8 = v6562;

    // 0x141882054: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14188205e: mov rdx, r14
    rdx = v6693;

    // 0x141882071: mov r8, rdx
    r8 = v6715;

    // 0x141882074: mov r11, rdx
    r11 = v6715;

    // 0x141882081: mov r9, qword ptr [rbp - 0x18]
    r9 = v3550;

    // 0x141882085: mov rsi, r9
    rsi = v6737;

    // 0x1418820ae: mov rcx, r11
    rcx = v6719;

    // 0x1418820b5: mov rdi, r14
    rdi = v6693;

    // 0x1418820c3: mov r8, r9
    r8 = v6737;

    // 0x1418820d1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3537;

    // 0x141882130: mov rdx, r14
    rdx = v6693;

    // 0x141882137: mov r8, rdi
    r8 = v6850;

    // 0x14188216c: mov rdx, r13
    rdx = v6562;

    // 0x141882173: mov rcx, rax
    rcx = v6551;

    // 0x14188219c: mov rdx, r13
    rdx = v6562;

    // 0x1418821a3: mov r8, rax
    r8 = v6551;

    // 0x1418821d8: mov rsi, r11
    rsi = v6719;

    // 0x1418821df: mov rdx, r11
    rdx = v6719;

    // 0x1418821e6: mov r10, qword ptr [rbp - 0x18]
    r10 = v3550;

    // 0x1418821ea: mov rcx, r10
    rcx = v7292;

    // 0x1418821f7: mov rdx, r11
    rdx = v7311;

    // 0x1418821fe: or r15, rdx
    r15 = v7315;

    // 0x141882201: mov r8, r14
    r8 = v6693;

    // 0x141882204: mov rdx, r14
    rdx = v6693;

    // 0x141882217: mov rdx, r14
    rdx = v6693;

    // 0x14188225a: or r15, rcx
    r15 = v7452;

    // 0x14188225d: mov r9, qword ptr [rbp - 0x38]
    r9 = v3576;

    // 0x141882261: mov rsi, r9
    rsi = v7475;

    // 0x14188226d: mov rcx, r10
    rcx = v7486;

    // 0x141882270: mov rbx, r10
    rbx = v7486;

    // 0x141882285: mov rsi, r10
    rsi = v7518;

    // 0x141882288: mov r11, r10
    r11 = v7518;

    // 0x1418822a3: or r15, rsi
    r15 = v7535;

    // 0x1418822aa: mov rsi, rax
    rsi = v6551;

    // 0x1418822bc: mov r14, rax
    r14 = v6551;

    // 0x1418822c7: mov r9, rax
    r9 = v6551;

    // 0x141882303: or r15, rcx
    r15 = v7698;

    // 0x141882306: mov rsi, rdi
    rsi = v6850;

    // 0x14188230d: mov rcx, r8
    rcx = v7329;

    // 0x14188231b: mov rsi, r10
    rsi = v7747;

    // 0x141882336: or r15, rsi
    r15 = v7762;

    // 0x14188233e: mov rsi, rdi
    rsi = v6850;

    // 0x141882345: mov r14, r8
    r14 = v7329;

    // 0x14188237d: or r15, rcx
    r15 = v7874;

    // 0x141882392: mov rsi, r11
    rsi = v7923;

    // 0x1418823a6: or r15, rsi
    r15 = v7927;

    // 0x1418823eb: mov r9, r15
    r9 = v7943;

    // 0x1418823f1: or r9, rcx
    r9 = v8046;

    // 0x1418823fe: mov r14, r9
    r14 = v8064;

    // 0x141882401: mov r13, r9
    r13 = v8064;

    // 0x14188240b: xor r14, rsi
    r14 = v8071;

    // 0x141882412: mov rcx, r14
    rcx = v8095;

    // 0x141882419: mov r11, r14
    r11 = v8095;

    // 0x14188242d: xor r13, r15
    r13 = v8124;

    // 0x141882434: mov rcx, r13
    rcx = v8133;

    // 0x14188243b: mov r9, r13
    r9 = v8133;

    // 0x141882461: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2833;

    // 0x141882477: mov r10, qword ptr [rbp - 0x30]
    r10 = v3589;

    // 0x141882481: mov r9, qword ptr [rbp - 0x28]
    r9 = v6551;

    // 0x1418824ca: mov r10, qword ptr [rbp - 0x20]
    r10 = v6719;

    // 0x1418824d1: mov r9, qword ptr [rbp - 0x18]
    r9 = v3550;

    // 0x1418825b9: mov rax, rdi
    rax = v6850;

    // 0x1418825bc: mov rcx, rdi
    rcx = v6850;

    // 0x1418825c3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7333;

    // 0x1418825f6: mov r8, rax
    r8 = v8729;

    // 0x141882628: mov rdx, r10
    rdx = v8371;

    // 0x14188262f: mov rcx, r9
    rcx = v8375;

    // 0x14188263b: mov rdx, rsi
    rdx = v8924;

    // 0x141882642: or r11, rdx
    r11 = v8928;

    // 0x14188264a: mov rdx, r10
    rdx = v8371;

    // 0x141882651: mov r8, r9
    r8 = v8375;

    // 0x14188268a: or r11, rcx
    r11 = v9038;

    // 0x14188269e: mov rdx, rdi
    rdx = v9087;

    // 0x1418826b2: or r11, rdx
    r11 = v9091;

    // 0x1418826ba: mov rdx, r9
    rdx = v8375;

    // 0x1418826ed: or r11, rcx
    r11 = v9208;

    // 0x1418826f0: mov r15, qword ptr [rbp - 0x150]
    r15 = v7486;

    // 0x1418826f7: mov rdx, r15
    rdx = v9229;

    // 0x1418826fe: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3576;

    // 0x141882702: mov r8, rsi
    r8 = v9240;

    // 0x141882712: mov rdx, r14
    rdx = v9261;

    // 0x141882715: mov r13, r14
    r13 = v9261;

    // 0x141882730: or r11, rdx
    r11 = v9278;

    // 0x14188273d: mov rdx, r15
    rdx = v9229;

    // 0x141882744: mov r14, rsi
    r14 = v9240;

    // 0x14188277d: or r11, rcx
    r11 = v9399;

    // 0x141882780: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6551;

    // 0x141882786: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3589;

    // 0x14188278f: mov rcx, rdi
    rcx = v9436;

    // 0x1418827a3: or r11, rcx
    r11 = v9440;

    // 0x1418827e8: mov rdi, r11
    rdi = v9456;

    // 0x1418827ee: or rdi, rcx
    rdi = v9561;

    // 0x1418827f1: mov rdx, rdi
    rdx = v9579;

    // 0x1418827f4: mov r8, rdi
    r8 = v9579;

    // 0x141882808: xor rdx, rdi
    rdx = v9601;

    // 0x14188280f: mov rcx, rdx
    rcx = v9610;

    // 0x141882816: mov rax, rdx
    rax = v9610;

    // 0x141882831: mov rdi, r8
    rdi = v9588;

    // 0x141882834: xor rdi, rdx
    rdi = v9650;

    // 0x14188283b: mov rcx, rdi
    rcx = v9661;

    // 0x141882842: mov r8, rdi
    r8 = v9661;

    // 0x141882887: mov rax, rbx
    rax = v9426;

    // 0x1418828b4: mov rdx, rsi
    rdx = v9422;

    // 0x1418828bb: mov rdi, rbx
    rdi = v9426;

    // 0x1418828e3: mov rcx, rsi
    rcx = v9422;

    // 0x1418828ea: mov r8, rbx
    r8 = v9426;

    // 0x14188291d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3576;

    // 0x141882986: mov r14, qword ptr [rbp - 0x20]
    r14 = v6719;

    // 0x1418829c5: mov r11, r14
    r11 = v10214;

    // 0x1418829fc: mov rdi, rbx
    rdi = v10048;

    // 0x141882a03: mov rcx, r15
    rcx = v9229;

    // 0x141882a14: mov rdi, rdx
    rdi = v10427;

    // 0x141882a22: or r10, rdi
    r10 = v10442;

    // 0x141882a2e: mov rdi, rbx
    rdi = v10048;

    // 0x141882a35: mov r14, r15
    r14 = v9229;

    // 0x141882a6e: or r10, rcx
    r10 = v10552;

    // 0x141882a85: mov rdi, rdx
    rdi = v10603;

    // 0x141882aa0: or r10, rdi
    r10 = v10618;

    // 0x141882aac: mov rdi, rax
    rdi = v9791;

    // 0x141882ae9: or r10, rax
    r10 = v10735;

    // 0x141882af2: mov r8, rbx
    r8 = v10048;

    // 0x141882b00: mov rcx, rdx
    rcx = v10786;

    // 0x141882b14: or r10, rcx
    r10 = v10790;

    // 0x141882b1e: mov rsi, r15
    rsi = v9229;

    // 0x141882b5a: or r10, rax
    r10 = v10911;

    // 0x141882b5d: mov rcx, r11
    rcx = v10306;

    // 0x141882b64: mov rax, r9
    rax = v8375;

    // 0x141882b70: mov rcx, rdx
    rcx = v10960;

    // 0x141882b84: or r10, rcx
    r10 = v10964;

    // 0x141882b87: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v7329;

    // 0x141882b8e: mov r14, rbx
    r14 = v10987;

    // 0x141882b99: mov r15, rbx
    r15 = v10987;

    // 0x141882ba0: mov rcx, r11
    rcx = v10306;

    // 0x141882ba7: mov rdi, r9
    rdi = v8375;

    // 0x141882bde: or r10, rax
    r10 = v11103;

    // 0x141882beb: mov r8, r10
    r8 = v11119;

    // 0x141882bee: xor r8, rax
    r8 = v11126;

    // 0x141882bf5: mov rcx, r8
    rcx = v11137;

    // 0x141882bfc: mov r13, r8
    r13 = v11137;

    // 0x141882c17: mov rax, r10
    rax = v11119;

    // 0x141882c1a: xor rax, rdx
    rax = v11177;

    // 0x141882c21: mov rcx, rax
    rcx = v11188;

    // 0x141882c28: mov rdi, rax
    rdi = v11188;

    // 0x141882c49: mov rdx, r11
    rdx = v10306;

    // 0x141882c7f: mov r8, rsi
    r8 = v10830;

    // 0x141882c82: mov rcx, rsi
    rcx = v10830;

    // 0x141882c89: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3576;

    // 0x141882c8d: mov r9, rsi
    r9 = v11387;

    // 0x141882caf: mov rcx, r8
    rcx = v11376;

    // 0x141882cf9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3537;

    // 0x141882cfd: mov rcx, rsi
    rcx = v11559;

    // 0x141882d26: mov rcx, rsi
    rcx = v11559;

    // 0x141882da4: mov r9, qword ptr [rbp - 0x38]
    r9 = v3576;

    // 0x141882dae: mov rcx, rax
    rcx = v11876;

    // 0x141882dbc: or rdi, rcx
    rdi = v11891;

    // 0x141882e08: or rdi, rcx
    rdi = v12014;

    // 0x141882e0b: mov rcx, rsi
    rcx = v11559;

    // 0x141882e12: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6697;

    // 0x141882e1e: mov rcx, rax
    rcx = v12047;

    // 0x141882e32: or rdi, rcx
    rdi = v12051;

    // 0x141882e35: mov rcx, rbx
    rcx = v12037;

    // 0x141882e3d: mov rdx, rcx
    rdx = v12084;

    // 0x141882e79: or rdi, rcx
    rdi = v12172;

    // 0x141882e7c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3589;

    // 0x141882e80: mov rcx, rbx
    rcx = v12186;

    // 0x141882e87: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7571;

    // 0x141882e91: mov rcx, rax
    rcx = v12207;

    // 0x141882eac: or rdi, rcx
    rdi = v12222;

    // 0x141882eaf: mov rcx, rsi
    rcx = v12197;

    // 0x141882eb7: mov rdx, rcx
    rdx = v12255;

    // 0x141882eba: mov rcx, rbx
    rcx = v12186;

    // 0x141882ee9: or rdi, rcx
    rdi = v12338;

    // 0x141882eff: mov rdx, rax
    rdx = v12380;

    // 0x141882f02: mov rsi, rax
    rsi = v12380;

    // 0x141882f1d: or rdi, rdx
    rdi = v12397;

    // 0x141882f28: mov rax, r9
    rax = v11866;

    // 0x141882f5d: or rdi, rcx
    rdi = v12525;

    // 0x141882f6a: mov r12, rdi
    r12 = v12532;

    // 0x141882f6d: xor r12, rbx
    r12 = v12539;

    // 0x141882f74: mov rcx, r12
    rcx = v12550;

    // 0x141882f7b: mov r9, r12
    r9 = v12550;

    // 0x141882f92: mov rsi, rdi
    rsi = v12532;

    // 0x141882f95: xor rsi, r12
    rsi = v12586;

    // 0x141882f9c: mov rcx, rsi
    rcx = v12597;

    // 0x141882fa3: mov rdx, rsi
    rdx = v12597;

    // 0x141882fe8: sub rdx, qword ptr [rbp - 0xd0]
    rdx = v12699;

    // 0x141882fef: sub rdx, qword ptr [rbp - 0xc8]
    rdx = v12707;

    // 0x141883000: mov r11, qword ptr [rbp - 0x148]
    r11 = v9579;

    // 0x141883007: mov r12, r11
    r12 = v12725;

    // 0x14188300a: xor r12, rbx
    r12 = v12723;

    // 0x141883011: mov rcx, r12
    rcx = v12736;

    // 0x141883018: mov r13, r12
    r13 = v12736;

    // 0x141883036: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9697;

    // 0x141883062: mov rbx, r11
    rbx = v12725;

    // 0x141883065: xor rbx, rax
    rbx = v12821;

    // 0x14188306c: mov rcx, rbx
    rcx = v12832;

    // 0x141883073: mov r12, rbx
    r12 = v12832;

    // 0x1418830a9: mov rbx, rdi
    rbx = v12532;

    // 0x1418830ac: xor rbx, rax
    rbx = v12905;

    // 0x1418830b3: mov rcx, rbx
    rcx = v12916;

    // 0x1418830ba: mov r12, rbx
    r12 = v12916;

    // 0x1418830c1: shr r12, cl
    r12 = v12931;

    // 0x1418830ed: mov rbx, r10
    rbx = v11119;

    // 0x1418830f0: xor rbx, rax
    rbx = v12989;

    // 0x1418830f7: mov rcx, rbx
    rcx = v13000;

    // 0x1418830fe: mov r12, rbx
    r12 = v13000;

    // 0x14188310f: mov r8, qword ptr [rbp - 0x168]
    r8 = v11224;

    // 0x141883138: mov rbx, r10
    rbx = v11119;

    // 0x14188313b: xor rbx, rax
    rbx = v13075;

    // 0x141883142: mov rcx, rbx
    rcx = v13086;

    // 0x141883149: mov r12, rbx
    r12 = v13086;

    // 0x14188317c: mov rdx, qword ptr [rbp - 0x188]
    rdx = v8064;

    // 0x141883183: mov rbx, rdx
    rbx = v13161;

    // 0x141883186: xor rbx, rax
    rbx = v13159;

    // 0x14188318d: mov rcx, rbx
    rcx = v13172;

    // 0x141883194: mov r12, rbx
    r12 = v13172;

    // 0x1418831a5: mov rsi, qword ptr [rbp - 0x180]
    rsi = v8180;

    // 0x1418831ca: mov rbx, rdx
    rbx = v13161;

    // 0x1418831cd: xor rbx, rax
    rbx = v13233;

    // 0x1418831d4: mov rcx, rbx
    rcx = v13244;

    // 0x1418831db: mov r12, rbx
    r12 = v13244;

    // 0x141883214: xor rdx, rax
    rdx = v13317;

    // 0x14188321b: mov rcx, rdx
    rcx = v13326;

    // 0x141883222: mov r12, rdx
    r12 = v13326;

    // 0x141883258: xor r10, rax
    r10 = v13399;

    // 0x14188325f: mov rcx, r10
    rcx = v13408;

    // 0x141883266: mov r12, r10
    r12 = v13408;

    // 0x14188329d: mov r8, rdi
    r8 = v12532;

    // 0x1418832a0: xor r8, rax
    r8 = v13481;

    // 0x1418832a7: mov rcx, r8
    rcx = v13492;

    // 0x1418832ae: mov r10, r8
    r10 = v13492;

    // 0x1418832d4: mov r10, rcx
    r10 = v13556;

    // 0x1418832e5: xor rdi, rax
    rdi = v13571;

    // 0x1418832ec: mov rcx, rdi
    rcx = v13580;

    // 0x1418832f3: mov r8, rdi
    r8 = v13580;

    // 0x14188332b: mov r8, r11
    r8 = v12725;

    // 0x14188332e: xor r8, rax
    r8 = v13655;

    // 0x141883335: mov rcx, r8
    rcx = v13666;

    // 0x14188333c: mov rdx, r8
    rdx = v13666;

    // 0x14188339f: mov rax, qword ptr [rbp - 0xb8]
    rax = v5786;

    // 0x1418833ad: add rax, qword ptr [rbp - 0xd0]
    rax = v13823;

    // 0x1418833b4: add rax, qword ptr [rbp - 0xc8]
    rax = v13831;

    // 0x1418833c4: mov r9, rcx
    r9 = v13849;

    // 0x1418833db: add rax, r15
    rax = v13875;

    // 0x1418833e5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3483;

    // 0x1418833ec: mov r11, qword ptr [rbp - 0x128]
    r11 = v3418;

    // 0x1418833f3: sub rdx, r11
    rdx = t113;

    // 0x1418833f6: imul rdx, qword ptr [rbp - 0x48]
    rdx = v13906;

    // 0x1418833fb: mov rax, qword ptr [rbp - 0x110]
    rax = v5699;

    // 0x141883402: or rax, qword ptr [rbp - 0x118]
    rax = v5397;

    // 0x141883409: mov rcx, rax
    rcx = v13920;

    // 0x141883443: sub rax, r11
    rax = t114;

    // 0x141883446: sub rax, rdx
    rax = t115;

    // 0x141883457: mov rbx, qword ptr [rbp - 0x178]
    rbx = v6218;

    // 0x14188345e: mov rdi, rbx
    rdi = v14011;

    // 0x141883461: xor rdi, rsi
    rdi = t116;

    // 0x141883464: imul rdi, rsi
    rdi = t117;

    // 0x141883468: mov rcx, rdi
    rcx = v14022;

    // 0x14188346b: shr rcx, 0x3c
    rcx = t118;

    // 0x14188346f: mov r8, rdi
    r8 = v14022;

    // 0x141883472: shr r8, 0x20
    r8 = t119;

    // 0x141883476: shr r8, cl
    r8 = t120;

    // 0x141883479: add rax, rdx
    rax = v13914;

    // 0x141883486: xor rbx, rdx
    rbx = t121;

    // 0x141883489: imul rbx, rdx
    rbx = t122;

    // 0x14188348d: mov rcx, rbx
    rcx = v14068;

    // 0x141883490: shr rcx, 0x3c
    rcx = t123;

    // 0x141883494: mov r10, rbx
    r10 = v14068;

    // 0x141883497: shr r10, 0x20
    r10 = t124;

    // 0x14188349b: shr r10, cl
    r10 = t125;

    // 0x14188349e: xor r8, rdi
    r8 = t126;

    // 0x1418834a1: imul r8, rsi
    r8 = t127;

    // 0x1418834ac: xor r10, rbx
    r10 = t128;

    // 0x1418834af: imul r10, rdx
    r10 = t129;

    // 0x1418834ba: mov rdx, rax
    rdx = v14051;

    // 0x1418834bd: neg rdx
    rdx = t130;

    // 0x1418834c0: mov rcx, rdx
    rcx = v14143;

    // 0x1418834c8: sub rdx, r11
    rdx = t131;

    // 0x1418834cb: sub rdx, rcx
    rdx = v14157;

    // 0x1418834d8: add rdi, rdx
    rdi = t132;

    // 0x1418834db: mov rdx, r10
    rdx = v14126;

    // 0x1418834de: xor rdx, r8
    rdx = t133;

    // 0x1418834f2: xor rsi, rdx
    rsi = t134;

    // 0x141883506: imul rdx, rsi
    rdx = t135;

    // 0x14188350a: add rdi, rdx
    rdi = t136;

    // 0x14188350d: mov rdx, r11
    rdx = v13904;

    // 0x141883510: lea rsi, [rax + r11]
    rsi = t137;

    // 0x14188351e: imul rdx, r8
    rdx = t138;

    // 0x141883522: sub rdx, rax
    rdx = t139;

    // 0x141883525: add rsi, rcx
    rsi = v14239;

    // 0x141883528: sub rdx, rcx
    rdx = v14247;

    // 0x141883530: add rsi, rdi
    rsi = v14255;

    // 0x141883533: sub rdx, rdi
    rdx = v14263;

    // 0x141883536: mov rax, qword ptr [rbp - 0x98]
    rax = v12001;

    // 0x141883547: mov r9, rdx
    r9 = v14308;

    // 0x141883557: mov r8, rax
    r8 = v14314;

    // 0x14188355a: xor r8, rdi
    r8 = v14316;

    // 0x141883561: mov rcx, r8
    rcx = v14327;

    // 0x141883568: mov rdx, r8
    rdx = v14327;

    // 0x141883572: add r9, rsi
    r9 = v14275;

    // 0x14188358d: mov rdi, rax
    rdi = v14314;

    // 0x141883590: xor rdi, rsi
    rdi = v14386;

    // 0x141883597: mov rcx, rdi
    rcx = v14397;

    // 0x14188359e: mov r8, rdi
    r8 = v14397;

    // 0x1418835c9: mov r8, rax
    r8 = v14314;

    // 0x1418835cc: xor r8, rdi
    r8 = v14453;

    // 0x1418835d3: mov rcx, r8
    rcx = v14464;

    // 0x1418835da: mov r10, r8
    r10 = v14464;

    // 0x141883605: xor rax, r8
    rax = v14520;

    // 0x14188360c: mov rcx, rax
    rcx = v14529;

    // 0x141883613: mov r10, rax
    r10 = v14529;

    // 0x14188361d: or rdi, rsi
    rdi = v14446;

    // 0x141883637: or rax, rdi
    rax = v14558;

    // 0x14188365a: mov rdx, r14
    rdx = v14618;

    // 0x14188365d: xor rdx, rdi
    rdx = v14620;

    // 0x141883664: mov rcx, rdx
    rcx = v14631;

    // 0x14188366b: mov rsi, rdx
    rsi = v14631;

    // 0x141883682: mov r10, r14
    r10 = v14618;

    // 0x141883685: xor r10, r8
    r10 = v14667;

    // 0x14188368c: mov rcx, r10
    rcx = v14678;

    // 0x141883693: mov rdx, r10
    rdx = v14678;

    // 0x1418836b5: mov r8, r14
    r8 = v14618;

    // 0x1418836b8: xor r8, rdi
    r8 = v14729;

    // 0x1418836bf: mov rcx, r8
    rcx = v14740;

    // 0x1418836c6: mov r10, r8
    r10 = v14740;

    // 0x1418836f4: or rsi, rcx
    rsi = v14771;

    // 0x141883701: mov rdi, r14
    rdi = v14618;

    // 0x141883704: xor rdi, r9
    rdi = v14812;

    // 0x14188370b: mov rcx, rdi
    rcx = v14823;

    // 0x141883712: mov r8, rdi
    r8 = v14823;

    // 0x141883737: or rcx, rsi
    rcx = v14805;

    // 0x141883745: mov rax, qword ptr [rbp - 0x278]
    rax = v10898;

    // 0x141883762: mov rax, rcx
    rax = v14937;

    // 0x141883765: mov r10, rcx
    r10 = v14937;

    // 0x141883768: xor rax, rsi
    rax = v14939;

    // 0x14188376f: mov rcx, rax
    rcx = v14952;

    // 0x141883776: mov rdx, rax
    rdx = v14952;

    // 0x14188378d: mov r8, r10
    r8 = v14943;

    // 0x141883790: xor r8, rdi
    r8 = v14988;

    // 0x141883797: mov rcx, r8
    rcx = v14999;

    // 0x14188379e: mov rax, r8
    rax = v14999;

    // 0x1418837c0: mov rdi, r10
    rdi = v14943;

    // 0x1418837ca: xor rdi, rsi
    rdi = v15050;

    // 0x1418837d1: mov rcx, rdi
    rcx = v15072;

    // 0x1418837d8: mov r8, rdi
    r8 = v15072;

    // 0x141883806: or rdx, rcx
    rdx = v15103;

    // 0x141883813: mov rdi, r10
    rdi = v14943;

    // 0x141883816: xor rdi, rsi
    rdi = v15144;

    // 0x14188381d: mov rcx, rdi
    rcx = v15155;

    // 0x141883824: mov r8, rdi
    r8 = v15155;

    // 0x141883847: or rax, rdx
    rax = v15137;

    // 0x141883859: mov rax, qword ptr [rbp - 0x50]
    rax = v12512;

    // 0x141883870: mov rdi, rax
    rdi = v15268;

    // 0x141883873: xor rdi, rsi
    rdi = v15270;

    // 0x14188387a: mov rcx, rdi
    rcx = v15281;

    // 0x141883881: mov rdx, rdi
    rdx = v15281;

    // 0x141883898: mov r10, rax
    r10 = v15268;

    // 0x14188389b: xor r10, r8
    r10 = v15317;

    // 0x1418838a2: mov rcx, r10
    rcx = v15328;

    // 0x1418838a9: mov rdi, r10
    rdi = v15328;

    // 0x1418838cb: mov r8, rax
    r8 = v15268;

    // 0x1418838ce: xor r8, rsi
    r8 = v15379;

    // 0x1418838d5: mov rcx, r8
    rcx = v15390;

    // 0x1418838dc: mov r10, r8
    r10 = v15390;

    // 0x14188390a: or rsi, rcx
    rsi = v15421;

    // 0x141883917: xor rax, rdi
    rax = v15462;

    // 0x14188391e: mov rcx, rax
    rcx = v15471;

    // 0x141883925: mov r8, rax
    r8 = v15471;

    // 0x141883948: or rax, rsi
    rax = v15455;

    // 0x141883976: mov r8, rax
    r8 = v15578;

    // 0x141883979: xor r8, rsi
    r8 = v15580;

    // 0x141883980: mov rcx, r8
    rcx = v15591;

    // 0x141883987: mov rdi, r8
    rdi = v15591;

    // 0x1418839a4: mov r8, rax
    r8 = v15578;

    // 0x1418839a7: xor r8, rsi
    r8 = v15639;

    // 0x1418839ae: mov rcx, r8
    rcx = v15650;

    // 0x1418839b5: mov rdx, r8
    rdx = v15650;

    // 0x1418839e0: mov r8, rax
    r8 = v15578;

    // 0x1418839e3: xor r8, rdi
    r8 = v15706;

    // 0x1418839ea: mov rcx, r8
    rcx = v15717;

    // 0x1418839f1: mov r10, r8
    r10 = v15717;

    // 0x141883a1c: xor rax, r8
    rax = v15773;

    // 0x141883a23: mov rcx, rax
    rcx = v15782;

    // 0x141883a2a: mov r10, rax
    r10 = v15782;

    // 0x141883a34: or rdi, rsi
    rdi = v15699;

    // 0x141883a50: or rax, rdi
    rax = v15811;

    // 0x141883a5f: mov rax, qword ptr [rbp - 0xe8]
    rax = v10539;

    // 0x141883a7c: mov rdi, rax
    rdi = v15900;

    // 0x141883a7f: xor rdi, rsi
    rdi = v15902;

    // 0x141883a86: mov rcx, rdi
    rcx = v15913;

    // 0x141883a8d: mov rdx, rdi
    rdx = v15913;

    // 0x141883aa1: mov r10, rax
    r10 = v15900;

    // 0x141883aa4: xor r10, r8
    r10 = v15942;

    // 0x141883aab: mov rcx, r10
    rcx = v15953;

    // 0x141883ab2: mov r11, r10
    r11 = v15953;

    // 0x141883ae4: mov r8, rax
    r8 = v15900;

    // 0x141883ae7: xor r8, rsi
    r8 = v16020;

    // 0x141883aee: mov rcx, r8
    rcx = v16031;

    // 0x141883af5: mov r10, r8
    r10 = v16031;

    // 0x141883b16: or rsi, rdi
    rsi = v16013;

    // 0x141883b23: xor rax, rdi
    rax = v16094;

    // 0x141883b2a: mov rcx, rax
    rcx = v16103;

    // 0x141883b31: mov r8, rax
    r8 = v16103;

    // 0x141883b38: shr r8, cl
    r8 = v16118;

    // 0x141883b54: or rax, rsi
    rax = v16087;

    // 0x141883b6a: and rbx, r13
    rbx = v16190;

    // 0x141883b70: mov rax, qword ptr [rbp - 0xf0]
    rax = v9386;

    // 0x141883b8d: mov rdi, rax
    rdi = v16223;

    // 0x141883b90: xor rdi, rsi
    rdi = v16225;

    // 0x141883b97: mov rcx, rdi
    rcx = v16236;

    // 0x141883b9e: mov rdx, rdi
    rdx = v16236;

    // 0x141883bb2: mov r10, rax
    r10 = v16223;

    // 0x141883bb5: xor r10, r8
    r10 = v16265;

    // 0x141883bbc: mov rcx, r10
    rcx = v16276;

    // 0x141883bc3: mov r11, r10
    r11 = v16276;

    // 0x141883bf5: mov r8, rax
    r8 = v16223;

    // 0x141883bf8: xor r8, rsi
    r8 = v16343;

    // 0x141883bff: mov rcx, r8
    rcx = v16354;

    // 0x141883c06: mov r10, r8
    r10 = v16354;

    // 0x141883c27: or rsi, rdi
    rsi = v16336;

    // 0x141883c34: xor rax, rdi
    rax = v16417;

    // 0x141883c3b: mov rcx, rax
    rcx = v16426;

    // 0x141883c42: mov r8, rax
    r8 = v16426;

    // 0x141883c65: or rax, rsi
    rax = v16410;

    // 0x141883c7b: and rbx, rax
    rbx = v16513;

    // 0x141883c88: mov rax, qword ptr [rbp - 0x100]
    rax = v7685;

    // 0x141883ca2: mov rdi, rax
    rdi = v16557;

    // 0x141883ca5: xor rdi, rsi
    rdi = v16559;

    // 0x141883cac: mov rcx, rdi
    rcx = v16570;

    // 0x141883cb3: mov rdx, rdi
    rdx = v16570;

    // 0x141883cc7: mov r10, rax
    r10 = v16557;

    // 0x141883cca: xor r10, r8
    r10 = v16599;

    // 0x141883cd1: mov rcx, r10
    rcx = v16610;

    // 0x141883cd8: mov r11, r10
    r11 = v16610;

    // 0x141883d0a: mov r8, rax
    r8 = v16557;

    // 0x141883d0d: xor r8, rsi
    r8 = v16677;

    // 0x141883d14: mov rcx, r8
    rcx = v16688;

    // 0x141883d1b: mov r10, r8
    r10 = v16688;

    // 0x141883d3c: or rsi, rdi
    rsi = v16670;

    // 0x141883d49: xor rax, rdi
    rax = v16751;

    // 0x141883d50: mov rcx, rax
    rcx = v16760;

    // 0x141883d57: mov r8, rax
    r8 = v16760;

    // 0x141883d7a: or rcx, rsi
    rcx = v16744;

    // 0x141883d80: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9548;

    // 0x141883da2: and rbx, r15
    rbx = v16866;

    // 0x141883db2: mov r8, rcx
    r8 = v16875;

    // 0x141883db5: mov r9, rcx
    r9 = v16875;

    // 0x141883db8: xor r8, rdx
    r8 = v16877;

    // 0x141883dbf: mov rcx, r8
    rcx = v16890;

    // 0x141883dc6: mov rdi, r8
    rdi = v16890;

    // 0x141883de4: mov r8, r9
    r8 = v16881;

    // 0x141883de7: xor r8, rdx
    r8 = v16937;

    // 0x141883dee: mov rcx, r8
    rcx = v16948;

    // 0x141883df5: mov rax, r8
    rax = v16948;

    // 0x141883e20: mov r10, r9
    r10 = v16881;

    // 0x141883e2a: xor r10, r8
    r10 = v17004;

    // 0x141883e31: mov rcx, r10
    rcx = v17026;

    // 0x141883e38: mov rdi, r10
    rdi = v17026;

    // 0x141883e56: mov r10, r9
    r10 = v16881;

    // 0x141883e59: xor r10, r8
    r10 = v17073;

    // 0x141883e60: mov rcx, r10
    rcx = v17084;

    // 0x141883e67: mov r11, r10
    r11 = v17084;

    // 0x141883e7e: or rcx, rdx
    rcx = v16997;

    // 0x141883ea1: or rax, rcx
    rax = v17122;

    // 0x141883eb9: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v9923;

    // 0x141883ec0: mov rdi, r9
    rdi = v17195;

    // 0x141883ec3: xor rdi, rdx
    rdi = v17193;

    // 0x141883eca: mov rcx, rdi
    rcx = v17206;

    // 0x141883ed1: mov rax, rdi
    rax = v17206;

    // 0x141883ee8: mov r10, r9
    r10 = v17195;

    // 0x141883eeb: xor r10, r8
    r10 = v17242;

    // 0x141883ef2: mov rcx, r10
    rcx = v17253;

    // 0x141883ef9: mov rdi, r10
    rdi = v17253;

    // 0x141883f1b: mov r8, r9
    r8 = v17195;

    // 0x141883f1e: xor r8, rdx
    r8 = v17304;

    // 0x141883f25: mov rcx, r8
    rcx = v17315;

    // 0x141883f2c: mov r10, r8
    r10 = v17315;

    // 0x141883f5a: or rdx, rcx
    rdx = v17346;

    // 0x141883f67: xor r9, rdi
    r9 = v17387;

    // 0x141883f6e: mov rcx, r9
    rcx = v17396;

    // 0x141883f75: mov r8, r9
    r8 = v17396;

    // 0x141883f96: or rax, rdx
    rax = v17380;

    // 0x141883fba: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v8413;

    // 0x141883fc1: mov r10, r9
    r10 = v17497;

    // 0x141883fc4: xor r10, r8
    r10 = v17495;

    // 0x141883fcb: mov rcx, r10
    rcx = v17508;

    // 0x141883fd2: mov rdx, r10
    rdx = v17508;

    // 0x141883ff3: mov r8, r9
    r8 = v17497;

    // 0x141883ff6: xor r8, rdi
    r8 = v17557;

    // 0x141883ffd: mov rcx, r8
    rcx = v17568;

    // 0x141884004: mov rax, r8
    rax = v17568;

    // 0x141884022: mov r10, r9
    r10 = v17497;

    // 0x141884025: xor r10, r8
    r10 = v17615;

    // 0x14188402c: mov rcx, r10
    rcx = v17626;

    // 0x141884033: mov rdi, r10
    rdi = v17626;

    // 0x14188405e: xor r9, rdx
    r9 = v17682;

    // 0x141884065: mov rcx, r9
    rcx = v17691;

    // 0x14188406c: mov r8, r9
    r8 = v17691;

    // 0x141884083: or rcx, r11
    rcx = v17657;

    // 0x14188409d: or rax, rcx
    rax = v17729;

    // 0x1418840bc: mov rax, qword ptr [rbp - 0xf8]
    rax = v10722;

    // 0x1418840d9: mov rdx, rax
    rdx = v17829;

    // 0x1418840dc: xor rdx, r8
    rdx = v17831;

    // 0x1418840e3: mov rcx, rdx
    rcx = v17842;

    // 0x1418840ea: mov rdi, rdx
    rdi = v17842;

    // 0x141884101: mov r11, rax
    r11 = v17829;

    // 0x141884104: xor r11, r10
    r11 = v17878;

    // 0x14188410b: mov rcx, r11
    rcx = v17889;

    // 0x141884112: mov rdx, r11
    rdx = v17889;

    // 0x141884134: mov r10, rax
    r10 = v17829;

    // 0x141884137: xor r10, r8
    r10 = v17940;

    // 0x14188413e: mov rcx, r10
    rcx = v17951;

    // 0x141884145: mov r11, r10
    r11 = v17951;

    // 0x141884173: or rdi, rcx
    rdi = v17982;

    // 0x141884180: xor rax, r8
    rax = v18023;

    // 0x141884187: mov rcx, rax
    rcx = v18032;

    // 0x14188418e: mov r10, rax
    r10 = v18032;

    // 0x1418841af: or rax, rdi
    rax = v18016;

    // 0x1418841e5: mov rdi, rax
    rdi = v18158;

    // 0x1418841e8: mov r9, rax
    r9 = v18158;

    // 0x1418841eb: xor rdi, rdx
    rdi = v18160;

    // 0x1418841f2: mov rcx, rdi
    rcx = v18173;

    // 0x1418841f9: mov rax, rdi
    rax = v18173;

    // 0x141884210: mov r10, r9
    r10 = v18164;

    // 0x141884213: xor r10, r8
    r10 = v18209;

    // 0x14188421a: mov rcx, r10
    rcx = v18220;

    // 0x141884221: mov rdi, r10
    rdi = v18220;

    // 0x141884243: mov r8, r9
    r8 = v18164;

    // 0x14188424d: xor r8, rdx
    r8 = v18271;

    // 0x141884254: mov rcx, r8
    rcx = v18293;

    // 0x14188425b: mov r10, r8
    r10 = v18293;

    // 0x141884289: or rdx, rcx
    rdx = v18324;

    // 0x141884296: mov r8, r9
    r8 = v18164;

    // 0x141884299: xor r8, rdi
    r8 = v18365;

    // 0x1418842a0: mov rcx, r8
    rcx = v18376;

    // 0x1418842a7: mov r10, r8
    r10 = v18376;

    // 0x1418842ca: or rcx, rdx
    rcx = v18358;

    // 0x1418842ec: mov r8, rcx
    r8 = v18465;

    // 0x1418842ef: mov r10, rcx
    r10 = v18465;

    // 0x1418842f2: xor r8, rdi
    r8 = v18467;

    // 0x1418842f9: mov rcx, r8
    rcx = v18480;

    // 0x141884300: mov rdx, r8
    rdx = v18480;

    // 0x141884325: mov r8, r10
    r8 = v18471;

    // 0x141884328: xor r8, rdi
    r8 = v18537;

    // 0x14188432f: mov rcx, r8
    rcx = v18548;

    // 0x141884336: mov rax, r8
    rax = v18548;

    // 0x141884354: mov r8, r10
    r8 = v18471;

    // 0x141884357: mov r11, r10
    r11 = v18471;

    // 0x141884361: xor r8, rdi
    r8 = v18595;

    // 0x141884368: mov rcx, r8
    rcx = v18619;

    // 0x14188436f: mov r10, r8
    r10 = v18619;

    // 0x14188439d: or rdx, rcx
    rdx = v18650;

    // 0x1418843aa: mov r8, r11
    r8 = v18599;

    // 0x1418843ad: xor r8, rdi
    r8 = v18691;

    // 0x1418843b4: mov rcx, r8
    rcx = v18702;

    // 0x1418843bb: mov r10, r8
    r10 = v18702;

    // 0x1418843e8: or rax, rdx
    rax = v18684;

    // 0x1418843ee: and rsi, r13
    rsi = v16190;

    // 0x141884405: mov r11, qword ptr [rbp - 0x248]
    r11 = v6782;

    // 0x14188440c: mov rdi, r11
    rdi = v18819;

    // 0x14188440f: xor rdi, rdx
    rdi = v18817;

    // 0x141884416: mov rcx, rdi
    rcx = v18830;

    // 0x14188441d: mov rax, rdi
    rax = v18830;

    // 0x141884431: mov r10, r11
    r10 = v18819;

    // 0x141884434: mov r13, r11
    r13 = v18819;

    // 0x141884437: xor r10, r8
    r10 = v18859;

    // 0x14188443e: mov rcx, r10
    rcx = v18872;

    // 0x141884445: mov r11, r10
    r11 = v18872;

    // 0x14188444c: shr r11, cl
    r11 = v18887;

    // 0x141884477: mov r8, r13
    r8 = v18863;

    // 0x14188447a: xor r8, rdi
    r8 = v18939;

    // 0x141884481: mov rcx, r8
    rcx = v18950;

    // 0x141884488: mov r10, r8
    r10 = v18950;

    // 0x1418844b3: mov r10, r13
    r10 = v18863;

    // 0x1418844b6: xor r10, r8
    r10 = v19006;

    // 0x1418844bd: mov rcx, r10
    rcx = v19017;

    // 0x1418844c4: mov r11, r10
    r11 = v19017;

    // 0x1418844ce: or rdi, rdx
    rdi = v18932;

    // 0x1418844f4: or rax, rdi
    rax = v19046;

    // 0x14188450d: and rsi, rax
    rsi = v19132;

    // 0x141884513: mov rax, qword ptr [rbp - 0x30]
    rax = v12325;

    // 0x14188452a: mov rdx, rax
    rdx = v19165;

    // 0x14188452d: xor rdx, r8
    rdx = v19167;

    // 0x141884534: mov rcx, rdx
    rcx = v19178;

    // 0x14188453b: mov rdi, rdx
    rdi = v19178;

    // 0x141884552: mov r11, rax
    r11 = v19165;

    // 0x141884555: xor r11, r10
    r11 = v19214;

    // 0x14188455c: mov rcx, r11
    rcx = v19225;

    // 0x141884563: mov rdx, r11
    rdx = v19225;

    // 0x141884585: mov r8, rax
    r8 = v19165;

    // 0x141884588: xor r8, r11
    r8 = v19276;

    // 0x14188458f: mov rcx, r8
    rcx = v19287;

    // 0x141884596: mov r10, r8
    r10 = v19287;

    // 0x1418845c4: or rdi, rcx
    rdi = v19318;

    // 0x1418845d1: xor rax, r8
    rax = v19359;

    // 0x1418845d8: mov rcx, rax
    rcx = v19368;

    // 0x1418845df: mov r10, rax
    r10 = v19368;

    // 0x141884607: or rax, rdi
    rax = v19352;

    // 0x14188461b: and rsi, r15
    rsi = v16866;

    // 0x141884639: mov rax, rbx
    rax = v16919;

    // 0x14188463f: mov rcx, rax
    rcx = v19493;

    // 0x14188464c: mov r8, qword ptr [rbp - 0x330]
    r8 = v3444;

    // 0x141884653: sub rcx, r8
    rcx = v19498;

    // 0x141884656: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v3431;

    // 0x14188465d: sbb r10, r13
    r10 = v19512;

    // 0x141884660: mov rax, qword ptr [rbp - 0x60]
    rax = v6516;

    // 0x14188466c: mov rdi, rcx
    rdi = v19546;

    // 0x14188466f: add rdi, r8
    rdi = v19520;

    // 0x141884672: mov r9, r10
    r9 = v19542;

    // 0x141884690: mov rax, rbx
    rax = v16919;

    // 0x1418846a0: sub rax, r8
    rax = v19580;

    // 0x1418846a3: sbb rsi, r13
    rsi = v19597;

    // 0x1418846a6: sub rax, rcx
    rax = v19605;

    // 0x1418846a9: sbb rsi, r10
    rsi = v19613;

    // 0x1418846ee: mov r12, qword ptr [rbp - 0x38]
    r12 = v13556;

    // 0x141884704: add rax, rdi
    rax = v19552;

    // 0x141884722: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2833;

    // 0x141884748: mov rax, rcx
    rax = v19819;

    // 0x14188474b: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3457;

    // 0x141884752: sub rax, r8
    rax = t140;

    // 0x141884755: imul rax, qword ptr [rbp - 0x48]
    rax = v19842;

    // 0x14188475a: add r8, rax
    r8 = t141;

    // 0x14188476a: sub rcx, r8
    rcx = t142;

    // 0x141884777: add r12, rcx
    r12 = t143;

    // 0x14188477f: add r8, r12
    r8 = v19854;

    // 0x141884782: add r12, rax
    r12 = v19850;

    // 0x141884794: mov r9, qword ptr [rbp - 0x290]
    r9 = v11876;

    // 0x1418847a9: mov rax, qword ptr [rbp - 0x98]
    rax = v12001;

    // 0x1418847be: neg r12
    r12 = t144;

    // 0x1418847d3: mov rsi, r9
    rsi = v19990;

    // 0x1418847d6: xor rsi, rdx
    rsi = v19997;

    // 0x1418847dd: mov rcx, rsi
    rcx = v20008;

    // 0x1418847e4: mov rax, rsi
    rax = v20008;

    // 0x1418847f3: add r12, r8
    r12 = v19893;

    // 0x141884807: mov r8, r9
    r8 = v19990;

    // 0x14188480a: xor r8, rdx
    r8 = v20060;

    // 0x141884811: mov rcx, r8
    rcx = v20071;

    // 0x141884818: mov rsi, r8
    rsi = v20071;

    // 0x141884836: mov r10, r9
    r10 = v19990;

    // 0x141884839: xor r10, r8
    r10 = v20118;

    // 0x141884840: mov rcx, r10
    rcx = v20129;

    // 0x141884847: mov rdx, r10
    rdx = v20129;

    // 0x141884872: xor r9, rsi
    r9 = v20185;

    // 0x141884879: mov rcx, r9
    rcx = v20194;

    // 0x141884880: mov r8, r9
    r8 = v20194;

    // 0x141884897: or rcx, r11
    rcx = v20160;

    // 0x1418848b1: or rax, rcx
    rax = v20232;

    // 0x1418848b7: mov r11, qword ptr [rbp - 0x298]
    r11 = v10244;

    // 0x1418848ec: mov rsi, r11
    rsi = v20316;

    // 0x1418848ef: xor rsi, rax
    rsi = v20325;

    // 0x1418848f6: mov rcx, rsi
    rcx = v20336;

    // 0x1418848fd: mov r8, rsi
    r8 = v20336;

    // 0x141884918: mov r9, r11
    r9 = v20316;

    // 0x14188491b: xor r9, rsi
    r9 = v20376;

    // 0x141884922: mov rcx, r9
    rcx = v20387;

    // 0x141884929: mov rax, r9
    rax = v20387;

    // 0x141884954: mov r9, r11
    r9 = v20316;

    // 0x141884957: xor r9, r8
    r9 = v20443;

    // 0x14188495e: mov rcx, r9
    rcx = v20454;

    // 0x141884965: mov r10, r9
    r10 = v20454;

    // 0x141884990: xor r11, r9
    r11 = v20510;

    // 0x141884997: mov rcx, r11
    rcx = v20519;

    // 0x14188499e: mov r10, r11
    r10 = v20519;

    // 0x1418849a8: or r8, rsi
    r8 = v20436;

    // 0x1418849c2: or rax, r8
    rax = v20548;

    // 0x1418849f1: mov r10, rax
    r10 = v20631;

    // 0x1418849f4: xor r10, r8
    r10 = v20638;

    // 0x1418849fb: mov rcx, r10
    rcx = v20649;

    // 0x141884a02: mov r9, r10
    r9 = v20649;

    // 0x141884a1d: mov r11, rax
    r11 = v20631;

    // 0x141884a20: xor r11, r10
    r11 = v20689;

    // 0x141884a27: mov rcx, r11
    rcx = v20700;

    // 0x141884a2e: mov r8, r11
    r8 = v20700;

    // 0x141884a4c: mov rbx, rax
    rbx = v20631;

    // 0x141884a4f: xor rbx, r11
    rbx = v20747;

    // 0x141884a56: mov rcx, rbx
    rcx = v20758;

    // 0x141884a5d: mov r10, rbx
    r10 = v20758;

    // 0x141884a88: xor rax, r9
    rax = v20814;

    // 0x141884a8f: mov rcx, rax
    rcx = v20823;

    // 0x141884a96: mov r11, rax
    r11 = v20823;

    // 0x141884aad: or rcx, r15
    rcx = v20789;

    // 0x141884acd: or rax, rcx
    rax = v20861;

    // 0x141884ad3: mov rax, qword ptr [rbp - 0x2c8]
    rax = v9195;

    // 0x141884ae3: mov r14, qword ptr [rbp - 0x288]
    r14 = v12380;

    // 0x141884af8: mov rax, qword ptr [rbp - 0x50]
    rax = v12512;

    // 0x141884b18: mov r8, r14
    r8 = v20990;

    // 0x141884b1b: xor r8, rdx
    r8 = v20997;

    // 0x141884b22: mov rcx, r8
    rcx = v21008;

    // 0x141884b29: mov rax, r8
    rax = v21008;

    // 0x141884b44: mov r8, r14
    r8 = v20990;

    // 0x141884b47: xor r8, rdx
    r8 = v21048;

    // 0x141884b4e: mov rcx, r8
    rcx = v21059;

    // 0x141884b55: mov r9, r8
    r9 = v21059;

    // 0x141884b80: mov r10, r14
    r10 = v20990;

    // 0x141884b83: xor r10, r9
    r10 = v21115;

    // 0x141884b8a: mov rcx, r10
    rcx = v21126;

    // 0x141884b91: mov r11, r10
    r11 = v21126;

    // 0x141884bbc: xor r14, r10
    r14 = v21182;

    // 0x141884bc3: mov rcx, r14
    rcx = v21191;

    // 0x141884bca: mov r11, r14
    r11 = v21191;

    // 0x141884bd4: or r9, r8
    r9 = v21108;

    // 0x141884bf4: or rax, r9
    rax = v21220;

    // 0x141884bfb: mov rax, qword ptr [rbp - 0x2a8]
    rax = v11090;

    // 0x141884c12: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v11425;

    // 0x141884c2c: mov rax, rcx
    rax = v21331;

    // 0x141884c2f: mov rdi, rcx
    rdi = v21331;

    // 0x141884c3c: xor rax, r9
    rax = v21344;

    // 0x141884c43: mov rcx, rax
    rcx = v21353;

    // 0x141884c4a: mov r8, rax
    r8 = v21353;

    // 0x141884c65: mov r10, rdi
    r10 = v21342;

    // 0x141884c68: xor r10, r9
    r10 = v21393;

    // 0x141884c6f: mov rcx, r10
    rcx = v21404;

    // 0x141884c76: mov rax, r10
    rax = v21404;

    // 0x141884c94: mov r11, rdi
    r11 = v21342;

    // 0x141884c97: xor r11, r10
    r11 = v21451;

    // 0x141884c9e: mov rcx, r11
    rcx = v21462;

    // 0x141884ca5: mov r9, r11
    r9 = v21462;

    // 0x141884cd0: xor rdi, r8
    rdi = v21518;

    // 0x141884cd7: mov rcx, rdi
    rcx = v21527;

    // 0x141884cde: mov r10, rdi
    r10 = v21527;

    // 0x141884cf5: or rcx, r14
    rcx = v21493;

    // 0x141884d16: or rax, rcx
    rax = v21565;

    // 0x141884d1d: mov rax, qword ptr [rbp - 0x2d8]
    rax = v9025;

    // 0x141884d2d: mov rdi, qword ptr [rbp - 0x2b8]
    rdi = v10427;

    // 0x141884d43: mov rax, qword ptr [rbp - 0xe8]
    rax = v10539;

    // 0x141884d5f: mov r9, rdi
    r9 = v21691;

    // 0x141884d62: xor r9, rbx
    r9 = v21698;

    // 0x141884d69: mov rcx, r9
    rcx = v21709;

    // 0x141884d70: mov rax, r9
    rax = v21709;

    // 0x141884d87: mov r11, rdi
    r11 = v21691;

    // 0x141884d8a: xor r11, r9
    r11 = v21745;

    // 0x141884d91: mov rcx, r11
    rcx = v21756;

    // 0x141884d98: mov r10, r11
    r10 = v21756;

    // 0x141884dba: mov rbx, rdi
    rbx = v21691;

    // 0x141884dbd: xor rbx, r11
    rbx = v21807;

    // 0x141884dc4: mov rcx, rbx
    rcx = v21818;

    // 0x141884dcb: mov r9, rbx
    r9 = v21818;

    // 0x141884df6: xor rdi, r10
    rdi = v21874;

    // 0x141884dfd: mov rcx, rdi
    rcx = v21883;

    // 0x141884e04: mov r11, rdi
    r11 = v21883;

    // 0x141884e1b: or rcx, r14
    rcx = v21849;

    // 0x141884e3c: or rax, rcx
    rax = v21921;

    // 0x141884e43: mov rax, qword ptr [rbp - 0x318]
    rax = v7439;

    // 0x141884e53: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v9261;

    // 0x141884e69: mov rax, qword ptr [rbp - 0xf0]
    rax = v9386;

    // 0x141884e85: mov r10, rdi
    r10 = v22047;

    // 0x141884e88: xor r10, rax
    r10 = v22054;

    // 0x141884e8f: mov rcx, r10
    rcx = v22065;

    // 0x141884e96: mov r9, r10
    r9 = v22065;

    // 0x141884eb1: mov r11, rdi
    r11 = v22047;

    // 0x141884eb4: xor r11, r10
    r11 = v22105;

    // 0x141884ebb: mov rcx, r11
    rcx = v22116;

    // 0x141884ec2: mov rax, r11
    rax = v22116;

    // 0x141884ee0: mov rbx, rdi
    rbx = v22047;

    // 0x141884ee3: xor rbx, r11
    rbx = v22163;

    // 0x141884eea: mov rcx, rbx
    rcx = v22174;

    // 0x141884ef1: mov r10, rbx
    r10 = v22174;

    // 0x141884f1c: xor rdi, r9
    rdi = v22230;

    // 0x141884f23: mov rcx, rdi
    rcx = v22239;

    // 0x141884f2a: mov r11, rdi
    r11 = v22239;

    // 0x141884f41: or rcx, r14
    rcx = v22205;

    // 0x141884f62: or rax, rcx
    rax = v22277;

    // 0x141884f78: mov rdi, qword ptr [rbp - 0x328]
    rdi = v7518;

    // 0x141884f8e: mov rax, qword ptr [rbp - 0x100]
    rax = v7685;

    // 0x141884f9d: mov r11d, 0xffff
    r11 = 0xffff;

    // 0x141884fb0: mov r10, rdi
    r10 = v22405;

    // 0x141884fb3: xor r10, r9
    r10 = v22412;

    // 0x141884fba: mov rcx, r10
    rcx = v22423;

    // 0x141884fc1: mov rax, r10
    rax = v22423;

    // 0x141884fdc: mov rbx, rdi
    rbx = v22405;

    // 0x141884fdf: xor rbx, r10
    rbx = v22463;

    // 0x141884fe6: mov rcx, rbx
    rcx = v22474;

    // 0x141884fed: mov r9, rbx
    r9 = v22474;

    // 0x14188500b: mov rbx, rdi
    rbx = v22405;

    // 0x14188500e: xor rbx, r10
    rbx = v22521;

    // 0x141885015: mov rcx, rbx
    rcx = v22532;

    // 0x14188501c: mov r14, rbx
    r14 = v22532;

    // 0x14188504a: xor rdi, rdx
    rdi = v21048;

    // 0x141885051: mov rcx, rdi
    rcx = v22604;

    // 0x141885058: mov r10, rdi
    r10 = v22604;

    // 0x141885062: or r9, r13
    r9 = v22563;

    // 0x141885080: or rax, r9
    rax = v22633;

    // 0x141885086: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v11723;

    // 0x1418850a4: mov r15d, 0xffff
    r15 = 0xffff;

    // 0x1418850b4: mov r10, rdi
    r10 = v22723;

    // 0x1418850b7: xor r10, r9
    r10 = v22732;

    // 0x1418850be: mov rcx, r10
    rcx = v22743;

    // 0x1418850c5: mov rax, r10
    rax = v22743;

    // 0x1418850d9: mov r14, rdi
    r14 = v22723;

    // 0x1418850dc: xor r14, rbx
    r14 = v22772;

    // 0x1418850e3: mov rcx, r14
    rcx = v22783;

    // 0x1418850ea: mov r13, r14
    r13 = v22783;

    // 0x141885102: xor r13, rax
    r13 = 0xac0db7495a4b5929;

    // 0x14188511c: mov rbx, rdi
    rbx = v22723;

    // 0x14188511f: xor rbx, r9
    rbx = v22850;

    // 0x141885126: mov rcx, rbx
    rcx = v22861;

    // 0x14188512d: mov r14, rbx
    r14 = v22861;

    // 0x14188514e: or r9, r10
    r9 = v22843;

    // 0x14188515b: xor rdi, r10
    rdi = v22924;

    // 0x141885162: mov rcx, rdi
    rcx = v22933;

    // 0x141885169: mov rbx, rdi
    rbx = v22933;

    // 0x141885196: or rax, r9
    rax = v22917;

    // 0x1418851cf: mov r9d, 0x1fff
    r9 = 0x1fff;

    // 0x1418851eb: mov rbx, rax
    rbx = v23106;

    // 0x1418851ee: xor rbx, r10
    rbx = v23113;

    // 0x1418851f5: mov rcx, rbx
    rcx = v23124;

    // 0x1418851fc: mov rsi, rbx
    rsi = v23124;

    // 0x14188520a: or r14d, r8d
    r14 = 0x1ff;

    // 0x141885210: imul rsi, r10
    rsi = 0xd0682d9a43a660d2;

    // 0x141885214: movabs rdi, 0x2aa3489d6b5b1191
    rdi = 0x2aa3489d6b5b1191;

    // 0x14188521e: mov rdx, rax
    rdx = v23106;

    // 0x141885221: xor rdx, rdi
    rdx = v23173;

    // 0x141885228: mov rcx, rdx
    rcx = v23184;

    // 0x14188522f: mov r8, rdx
    r8 = v23184;

    // 0x141885236: shr r8, cl
    r8 = v23199;

    // 0x14188525a: mov r10, rax
    r10 = v23106;

    // 0x14188525d: xor r10, r8
    r10 = v23240;

    // 0x141885264: mov rcx, r10
    rcx = v23251;

    // 0x14188526b: mov rbx, r10
    rbx = v23251;

    // 0x141885272: shr rbx, cl
    rbx = v23266;

    // 0x14188528c: movabs r10, 0x32cdb398ab1676a5
    r10 = 0x32cdb398ab1676a5;

    // 0x141885296: xor rax, r10
    rax = v23307;

    // 0x14188529d: mov rcx, rax
    rcx = v23316;

    // 0x1418852a4: mov rbx, rax
    rbx = v23316;

    // 0x1418852ae: or r8, rdx
    r8 = v23233;

    // 0x1418852ca: or rax, r8
    rax = v23345;

    // 0x1418852cd: sete bl
    rbx = 0x1;

    // 0x1418852d0: mov rax, qword ptr [rbp - 0x338]
    rax = v8033;

    // 0x1418852da: add al, byte ptr [rbp - 0x1c8]
    rax = 0x0;

    // 0x1418852e0: movzx edx, byte ptr [rbp - 0x230]
    rdx = 0x0;

    // 0x1418852e7: movzx ecx, byte ptr [rbp - 0x22c]
    rcx = 0x0;

    // 0x1403add0a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403add0f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t145;
    *(uint8_t*)0x7fff001fee4e = t146;
    *(uint8_t*)0x7fff001fee4d = t147;
    *(uint8_t*)0x7fff001fee4c = t148;
    *(uint8_t*)0x7fff001fee4b = t149;
    *(uint8_t*)0x7fff001fee4a = t150;
    *(uint8_t*)0x7fff001fee49 = t151;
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
    *(uint8_t*)0x7fff001fee77 = t152;
    *(uint8_t*)0x7fff001fee76 = t153;
    *(uint8_t*)0x7fff001fee75 = t154;
    *(uint8_t*)0x7fff001fee74 = t155;
    *(uint8_t*)0x7fff001fee73 = t156;
    *(uint8_t*)0x7fff001fee72 = t157;
    *(uint8_t*)0x7fff001fee71 = t158;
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
    *(uint8_t*)0x7fff001fee97 = t159;
    *(uint8_t*)0x7fff001fee96 = t160;
    *(uint8_t*)0x7fff001fee95 = t161;
    *(uint8_t*)0x7fff001fee94 = t162;
    *(uint8_t*)0x7fff001fee93 = t163;
    *(uint8_t*)0x7fff001fee92 = t164;
    *(uint8_t*)0x7fff001fee91 = t165;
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
    *(uint8_t*)0x7fff001feecf = t166;
    *(uint8_t*)0x7fff001feece = t167;
    *(uint8_t*)0x7fff001feecd = t168;
    *(uint8_t*)0x7fff001feecc = t169;
    *(uint8_t*)0x7fff001feecb = t170;
    *(uint8_t*)0x7fff001feeca = t171;
    *(uint8_t*)0x7fff001feec9 = t172;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t173;
    *(uint8_t*)0x7fff001fee26 = t174;
    *(uint8_t*)0x7fff001fee25 = t175;
    *(uint8_t*)0x7fff001fee24 = t176;
    *(uint8_t*)0x7fff001fee23 = t177;
    *(uint8_t*)0x7fff001fee22 = t178;
    *(uint8_t*)0x7fff001fee21 = t179;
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
    *(uint8_t*)0x7fff001fef2f = t180;
    *(uint8_t*)0x7fff001fef2e = t181;
    *(uint8_t*)0x7fff001fef2d = t182;
    *(uint8_t*)0x7fff001fef2c = t183;
    *(uint8_t*)0x7fff001fef2b = t184;
    *(uint8_t*)0x7fff001fef2a = t185;
    *(uint8_t*)0x7fff001fef29 = t186;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t187;
    *(uint8_t*)0x7fff001fef3e = t188;
    *(uint8_t*)0x7fff001fef3d = t189;
    *(uint8_t*)0x7fff001fef3c = t190;
    *(uint8_t*)0x7fff001fef3b = t191;
    *(uint8_t*)0x7fff001fef3a = t192;
    *(uint8_t*)0x7fff001fef39 = t193;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t194;
    *(uint8_t*)0x7fff001fef46 = t195;
    *(uint8_t*)0x7fff001fef45 = t196;
    *(uint8_t*)0x7fff001fef44 = t197;
    *(uint8_t*)0x7fff001fef43 = t198;
    *(uint8_t*)0x7fff001fef42 = t199;
    *(uint8_t*)0x7fff001fef41 = t200;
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
    *(uint8_t*)0x7fff001fef67 = t201;
    *(uint8_t*)0x7fff001fef66 = t202;
    *(uint8_t*)0x7fff001fef65 = t203;
    *(uint8_t*)0x7fff001fef64 = t204;
    *(uint8_t*)0x7fff001fef63 = t205;
    *(uint8_t*)0x7fff001fef62 = t206;
    *(uint8_t*)0x7fff001fef61 = t207;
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
    *(uint8_t*)0x7fff001fef97 = t208;
    *(uint8_t*)0x7fff001fef96 = t209;
    *(uint8_t*)0x7fff001fef95 = t210;
    *(uint8_t*)0x7fff001fef94 = t211;
    *(uint8_t*)0x7fff001fef93 = t212;
    *(uint8_t*)0x7fff001fef92 = t213;
    *(uint8_t*)0x7fff001fef91 = t214;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t215;
    *(uint8_t*)0x7fff001fef9e = t216;
    *(uint8_t*)0x7fff001fef9d = t217;
    *(uint8_t*)0x7fff001fef9c = t218;
    *(uint8_t*)0x7fff001fef9b = t219;
    *(uint8_t*)0x7fff001fef9a = t220;
    *(uint8_t*)0x7fff001fef99 = t221;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t222;
    *(uint8_t*)0x7fff001fefb6 = t223;
    *(uint8_t*)0x7fff001fefb5 = t224;
    *(uint8_t*)0x7fff001fefb4 = t225;
    *(uint8_t*)0x7fff001fefb3 = t226;
    *(uint8_t*)0x7fff001fefb2 = t227;
    *(uint8_t*)0x7fff001fefb1 = t228;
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

    // 0x1403add19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422c155b: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1f;
    *(uint8_t*)0x7fff001fee46 = 0x16;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0xc7;
    *(uint8_t*)0x7fff001fee41 = 0x7c;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422c156c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x67;
    *(uint8_t*)0x7fff001fefde = 0x6e;
    *(uint8_t*)0x7fff001fefdd = 0x52;
    *(uint8_t*)0x7fff001fefdc = 0x8c;
    *(uint8_t*)0x7fff001fefdb = 0x9;
    *(uint8_t*)0x7fff001fefda = 0xba;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418813ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t201;
    *(uint8_t*)0x7fff001fee36 = t202;
    *(uint8_t*)0x7fff001fee35 = t203;
    *(uint8_t*)0x7fff001fee34 = t204;
    *(uint8_t*)0x7fff001fee33 = t205;
    *(uint8_t*)0x7fff001fee32 = t206;
    *(uint8_t*)0x7fff001fee31 = t207;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418813be: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x3d;
    *(uint64_t*)0x7fff001fec40 = v2792;

    // 0x1418813d5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t229;
    *(uint8_t*)0x7fff001fedee = t230;
    *(uint8_t*)0x7fff001feded = t231;
    *(uint8_t*)0x7fff001fedec = t232;
    *(uint8_t*)0x7fff001fedeb = t233;
    *(uint8_t*)0x7fff001fedea = t234;
    *(uint8_t*)0x7fff001fede9 = t235;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1418813e1: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = t236;
    *(uint8_t*)0x7fff001fea1e = t237;
    *(uint8_t*)0x7fff001fea1d = t238;
    *(uint8_t*)0x7fff001fea1c = t239;
    *(uint8_t*)0x7fff001fea1b = t240;
    *(uint8_t*)0x7fff001fea1a = t241;
    *(uint8_t*)0x7fff001fea19 = t242;
    *(uint64_t*)0x7fff001fea18 = v2820;

    // 0x1418813fa: cmp r8, rax
    *(bytes<0>*)<sym> = 0x98140dc062762199;

    // 0x1418813fd: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14188140d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x98140dc06276219a;

    // 0x141881413: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2866;

    // 0x141881445: cmp r8, rax
    *(bytes<0>*)<sym> = 0x74527bd1f9da612f;

    // 0x141881448: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x141881459: cmp r8, rax
    *(bytes<0>*)<sym> = 0x74527bd1f9da6130;

    // 0x141881460: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2949;

    // 0x141881507: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x141881536: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v3202;

    // 0x141881547: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3001;

    // 0x141881576: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3184;

    // 0x14188158f: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v3315;

    // 0x1418815cc: mov qword ptr [rbp - 0x410], r13
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x7f;
    *(uint8_t*)0x7fff001fea24 = 0xff;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x1f;
    *(uint8_t*)0x7fff001fea21 = 0xee;
    *(uint64_t*)0x7fff001fea20 = v3250;

    // 0x1418815d7: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x1f;
    *(uint8_t*)0x7fff001febde = 0x16;
    *(uint8_t*)0x7fff001febdd = 0x81;
    *(uint8_t*)0x7fff001febdc = 0x8;
    *(uint8_t*)0x7fff001febdb = 0x67;
    *(uint8_t*)0x7fff001febda = 0xc7;
    *(uint8_t*)0x7fff001febd9 = 0x7c;
    *(uint64_t*)0x7fff001febd8 = v3405;

    // 0x1418815e2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t243;
    *(uint8_t*)0x7fff001fed0e = t244;
    *(uint8_t*)0x7fff001fed0d = t245;
    *(uint8_t*)0x7fff001fed0c = t246;
    *(uint8_t*)0x7fff001fed0b = t247;
    *(uint8_t*)0x7fff001fed0a = t248;
    *(uint8_t*)0x7fff001fed09 = t249;
    *(uint64_t*)0x7fff001fed08 = v3418;

    // 0x1418815ed: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v3431;

    // 0x1418815f8: mov qword ptr [rbp - 0x330], rdi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3444;

    // 0x141881603: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = t250;
    *(uint8_t*)0x7fff001fec66 = t251;
    *(uint8_t*)0x7fff001fec65 = t252;
    *(uint8_t*)0x7fff001fec64 = t253;
    *(uint8_t*)0x7fff001fec63 = t254;
    *(uint8_t*)0x7fff001fec62 = t255;
    *(uint8_t*)0x7fff001fec61 = t256;
    *(uint64_t*)0x7fff001fec60 = v3457;

    // 0x14188160e: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x60;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x4;
    *(uint64_t*)0x7fff001feaa0 = v3470;

    // 0x141881619: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t257;
    *(uint8_t*)0x7fff001fed2e = t258;
    *(uint8_t*)0x7fff001fed2d = t259;
    *(uint8_t*)0x7fff001fed2c = t260;
    *(uint8_t*)0x7fff001fed2b = t261;
    *(uint8_t*)0x7fff001fed2a = t262;
    *(uint8_t*)0x7fff001fed29 = t263;
    *(uint64_t*)0x7fff001fed28 = v3483;

    // 0x141881624: mov qword ptr [rbp - 0x3e0], rdi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3496;

    // 0x14188162f: mov qword ptr [rbp - 0x3d8], rdi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v3509;

    // 0x141881644: mov qword ptr [rbp - 0x3e8], rdi
    *(uint8_t*)0x7fff001fea4f = t264;
    *(uint8_t*)0x7fff001fea4e = t265;
    *(uint8_t*)0x7fff001fea4d = t266;
    *(uint8_t*)0x7fff001fea4c = t267;
    *(uint8_t*)0x7fff001fea4b = t268;
    *(uint8_t*)0x7fff001fea4a = t269;
    *(uint8_t*)0x7fff001fea49 = t270;
    *(uint64_t*)0x7fff001fea48 = v3524;

    // 0x141881652: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3537;

    // 0x14188165d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3550;

    // 0x141881668: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t271;
    *(uint8_t*)0x7fff001fed06 = t272;
    *(uint8_t*)0x7fff001fed05 = t273;
    *(uint8_t*)0x7fff001fed04 = t274;
    *(uint8_t*)0x7fff001fed03 = t275;
    *(uint8_t*)0x7fff001fed02 = t276;
    *(uint8_t*)0x7fff001fed01 = t277;
    *(uint64_t*)0x7fff001fed00 = v3563;

    // 0x141881676: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3576;

    // 0x141881681: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3589;

    // 0x141881685: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x14188169e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418816a4: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3644;

    // 0x1418816e6: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v3712;

    // 0x1418816ed: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3522;

    // 0x141881748: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf3;
    *(uint64_t*)0x7fff001ff030 = v3794;

    // 0x14188179e: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x32;
    *(uint8_t*)0x7fff001ff029 = 0xb4;
    *(uint64_t*)0x7fff001ff028 = v3887;

    // 0x1418817dd: mov qword ptr [rbp - 0x3c8], r9
    *(uint8_t*)0x7fff001fea6f = 0x29;
    *(uint8_t*)0x7fff001fea6e = 0x48;
    *(uint8_t*)0x7fff001fea6d = 0x49;
    *(uint8_t*)0x7fff001fea6c = 0x5b;
    *(uint8_t*)0x7fff001fea6b = 0x6a;
    *(uint8_t*)0x7fff001fea6a = 0x12;
    *(uint8_t*)0x7fff001fea69 = 0x58;
    *(uint64_t*)0x7fff001fea68 = v3987;

    // 0x1418817f4: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x1;
    *(uint8_t*)0x7fff001fea63 = 0x40;
    *(uint8_t*)0x7fff001fea62 = 0x32;
    *(uint8_t*)0x7fff001fea61 = 0xb7;
    *(uint64_t*)0x7fff001fea60 = v4015;

    // 0x1418817fb: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x32;
    *(uint8_t*)0x7fff001ff021 = 0xb7;
    *(uint64_t*)0x7fff001ff020 = v4015;

    // 0x141881836: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4083;

    // 0x14188186a: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3672;

    // 0x141881895: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4197;

    // 0x1418818a6: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4236;

    // 0x1418818ba: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0x6e;
    *(uint8_t*)0x7fff001fed75 = 0x52;
    *(uint8_t*)0x7fff001fed74 = 0x8c;
    *(uint8_t*)0x7fff001fed73 = 0x9;
    *(uint8_t*)0x7fff001fed72 = 0xba;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v2833;

    // 0x1418818f8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4332;

    // 0x141881903: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4351;

    // 0x14188190f: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4366;

    // 0x141881947: lea edx, [r14 + r9]
    *(bytes<0>*)<sym> = t278;

    // 0x14188194b: and edx, r12d
    *(bytes<0>*)<sym> = t279;

    // 0x141881958: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = t280;
    *(uint8_t*)0x7fff001fea76 = t281;
    *(uint8_t*)0x7fff001fea75 = t282;
    *(uint8_t*)0x7fff001fea74 = t283;
    *(uint8_t*)0x7fff001fea73 = t284;
    *(uint8_t*)0x7fff001fea72 = t285;
    *(uint8_t*)0x7fff001fea71 = t286;
    *(uint64_t*)0x7fff001fea70 = v4419;

    // 0x14188196e: cmp ecx, edx
    *(bytes<0>*)<sym> = t287;

    // 0x141881973: lea esi, [rbx + rdi]
    *(bytes<0>*)<sym> = t288;

    // 0x14188197a: mov qword ptr [rbp - 0x380], r15
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v4441;

    // 0x141881984: and r13d, r12d
    *(bytes<0>*)<sym> = t289;

    // 0x14188198e: mov qword ptr [rbp - 0x3b0], r14
    *(uint8_t*)0x7fff001fea87 = t290;
    *(uint8_t*)0x7fff001fea86 = t291;
    *(uint8_t*)0x7fff001fea85 = t292;
    *(uint8_t*)0x7fff001fea84 = t293;
    *(uint8_t*)0x7fff001fea83 = t294;
    *(uint8_t*)0x7fff001fea82 = t295;
    *(uint8_t*)0x7fff001fea81 = t296;
    *(uint64_t*)0x7fff001fea80 = v4402;

    // 0x141881999: mov qword ptr [rbp - 0x3b8], rdi
    *(uint8_t*)0x7fff001fea7f = t297;
    *(uint8_t*)0x7fff001fea7e = t298;
    *(uint8_t*)0x7fff001fea7d = t299;
    *(uint8_t*)0x7fff001fea7c = t300;
    *(uint8_t*)0x7fff001fea7b = t301;
    *(uint8_t*)0x7fff001fea7a = t302;
    *(uint8_t*)0x7fff001fea79 = t303;
    *(uint64_t*)0x7fff001fea78 = v4520;

    // 0x1418819a3: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4383;

    // 0x1418819ae: mov qword ptr [rbp - 0x388], r9
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4551;

    // 0x1418819b8: cmp eax, r13d
    *(bytes<0>*)<sym> = t304;

    // 0x1418819c1: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t289;

    // 0x1418819ca: and ecx, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x1418819cc: or ecx, r11d
    *(bytes<0>*)<sym> = t306;

    // 0x1418819d3: lea ebx, [rdi + r9]
    *(bytes<0>*)<sym> = t307;

    // 0x1418819da: add r11d, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x141881a03: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4670;

    // 0x141881a0a: lea r11d, [r14 + r8]
    *(bytes<0>*)<sym> = t278;

    // 0x141881a0e: add r11d, 0xa
    *(bytes<0>*)<sym> = t309;

    // 0x141881a12: and r11d, r12d
    *(bytes<0>*)<sym> = t310;

    // 0x141881a15: cmp r11d, edx
    *(bytes<0>*)<sym> = t311;

    // 0x141881a18: adc esi, r15d
    *(bytes<0>*)<sym> = t312;

    // 0x141881a24: and edx, r12d
    *(bytes<0>*)<sym> = t313;

    // 0x141881a27: cmp edx, r13d
    *(bytes<0>*)<sym> = t314;

    // 0x141881a2d: movzx eax, cx
    *(bytes<0>*)<sym> = t315;
    *(bytes<0>*)<sym> = t316;

    // 0x141881b67: mov qword ptr [rbx + r9], rcx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v5111;

    // 0x141881b7f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x97967a292ab8bd89;

    // 0x141881b8f: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v5160;

    // 0x141881c5f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5397;

    // 0x141881c7f: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x46;
    *(uint8_t*)0x7fff001feabe = 0x1a;
    *(uint8_t*)0x7fff001feabd = 0x3f;
    *(uint8_t*)0x7fff001feabc = 0x32;
    *(uint8_t*)0x7fff001feabb = 0xb6;
    *(uint8_t*)0x7fff001feaba = 0x5b;
    *(uint8_t*)0x7fff001feab9 = 0xc4;
    *(uint64_t*)0x7fff001feab8 = v5432;

    // 0x141881cca: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x76;
    *(uint8_t*)0x7fff001feace = 0x84;
    *(uint8_t*)0x7fff001feacd = 0x59;
    *(uint8_t*)0x7fff001feacc = 0xe2;
    *(uint8_t*)0x7fff001feacb = 0xd5;
    *(uint8_t*)0x7fff001feaca = 0xcd;
    *(uint8_t*)0x7fff001feac9 = 0x97;
    *(uint64_t*)0x7fff001feac8 = v5526;

    // 0x141881d0e: mov qword ptr [r12 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4b;
    *(uint64_t*)0x7fff001ff008 = v5590;

    // 0x141881d2c: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x5c;
    *(uint8_t*)0x7fff001feade = 0x3a;
    *(uint8_t*)0x7fff001feadd = 0xce;
    *(uint8_t*)0x7fff001feadc = 0xb0;
    *(uint8_t*)0x7fff001feadb = 0x62;
    *(uint8_t*)0x7fff001feada = 0x66;
    *(uint8_t*)0x7fff001fead9 = 0xe1;
    *(uint64_t*)0x7fff001fead8 = v5632;

    // 0x141881d62: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5699;

    // 0x141881d73: mov qword ptr [rbp - 0x3a0], r8
    *(uint8_t*)0x7fff001fea97 = 0x89;
    *(uint8_t*)0x7fff001fea96 = 0xe7;
    *(uint8_t*)0x7fff001fea95 = 0x34;
    *(uint8_t*)0x7fff001fea94 = 0x5a;
    *(uint8_t*)0x7fff001fea93 = 0x68;
    *(uint8_t*)0x7fff001fea92 = 0xdf;
    *(uint8_t*)0x7fff001fea91 = 0x6a;
    *(uint64_t*)0x7fff001fea90 = v5728;

    // 0x141881db1: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v5786;

    // 0x141881dbb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5826;

    // 0x141881dc6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5839;

    // 0x141881ddf: mov r8d, ecx
    *(bytes<0>*)<sym> = t317;

    // 0x141881de7: and r8d, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141881dff: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t319;

    // 0x141881e03: and r10d, esi
    *(bytes<0>*)<sym> = t320;

    // 0x141881e14: mov ebx, r9d
    *(bytes<0>*)<sym> = t321;

    // 0x141881e17: and ebx, esi
    *(bytes<0>*)<sym> = t322;

    // 0x141881e21: cmp r8d, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x141881e28: add edx, esi
    *(bytes<0>*)<sym> = t324;

    // 0x141881e2a: add r9d, edx
    *(bytes<0>*)<sym> = t325;

    // 0x141881e3f: add eax, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x141881e41: and r8d, r12d
    *(bytes<0>*)<sym> = t327;

    // 0x141881e46: cmp ebx, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x141881e4f: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t329;

    // 0x141881e59: and r8d, esi
    *(bytes<0>*)<sym> = t330;

    // 0x141881e5c: or r8d, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x141881e5f: add r8d, eax
    *(bytes<0>*)<sym> = t332;

    // 0x141881f40: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = t333;
    *(uint8_t*)0x7fff001feac6 = t334;
    *(uint8_t*)0x7fff001feac5 = t335;
    *(uint8_t*)0x7fff001feac4 = t336;
    *(uint8_t*)0x7fff001feac3 = t337;
    *(uint8_t*)0x7fff001feac2 = t338;
    *(uint8_t*)0x7fff001feac1 = t339;
    *(uint64_t*)0x7fff001feac0 = v6292;

    // 0x141881f57: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t340;
    *(uint8_t*)0x7fff001fecbe = t341;
    *(uint8_t*)0x7fff001fecbd = t342;
    *(uint8_t*)0x7fff001fecbc = t343;
    *(uint8_t*)0x7fff001fecbb = t344;
    *(uint8_t*)0x7fff001fecba = t345;
    *(uint8_t*)0x7fff001fecb9 = t346;
    *(uint64_t*)0x7fff001fecb8 = v6218;

    // 0x141881f92: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t347;
    *(uint8_t*)0x7fff001fead6 = t348;
    *(uint8_t*)0x7fff001fead5 = t349;
    *(uint8_t*)0x7fff001fead4 = t350;
    *(uint8_t*)0x7fff001fead3 = t351;
    *(uint8_t*)0x7fff001fead2 = t352;
    *(uint8_t*)0x7fff001fead1 = t353;
    *(uint64_t*)0x7fff001fead0 = v6397;

    // 0x141881fcc: mov qword ptr [rbp - 0x398], r9
    *(uint8_t*)0x7fff001fea9f = t354;
    *(uint8_t*)0x7fff001fea9e = t355;
    *(uint8_t*)0x7fff001fea9d = t356;
    *(uint8_t*)0x7fff001fea9c = t357;
    *(uint8_t*)0x7fff001fea9b = t358;
    *(uint8_t*)0x7fff001fea9a = t359;
    *(uint8_t*)0x7fff001fea99 = t360;
    *(uint64_t*)0x7fff001fea98 = v6468;

    // 0x141881fee: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6516;

    // 0x141881ffb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6536;

    // 0x141882040: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882049: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882065: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6697;

    // 0x1418820a4: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v6782;

    // 0x1418820bc: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6813;

    // 0x1418820ca: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418820df: mov dword ptr [rbp - 0x238], ebx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1418820e5: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418820ed: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x14188213e: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882148: mov dword ptr [rbp - 0x1d8], r10d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14188214f: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882158: mov dword ptr [rbp - 0x23c], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1418821ae: mov dword ptr [rbp - 0x198], r9d
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1418821b5: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418821bb: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418821c4: mov dword ptr [rbp - 0x190], ecx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1418821db: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6719;

    // 0x14188220b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7333;

    // 0x141882226: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882230: mov qword ptr [rbp - 0x320], r11
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v7405;

    // 0x141882237: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882242: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7439;

    // 0x141882273: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7486;

    // 0x14188228b: mov qword ptr [rbp - 0x328], r10
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7518;

    // 0x1418822a6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6551;

    // 0x1418822b1: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7571;

    // 0x1418822ce: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v7622;

    // 0x1418822db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418822e1: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418822eb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7685;

    // 0x14188231e: mov qword ptr [rbp - 0x350], r10
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v7747;

    // 0x141882350: mov byte ptr [rbp - 0xa], r10b
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x141882354: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188235b: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882365: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7861;

    // 0x1418823be: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7983;

    // 0x1418823c5: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418823cc: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418823d6: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v8033;

    // 0x141882404: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v8064;

    // 0x141882453: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v8180;

    // 0x14188245d: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8195;

    // 0x141882471: mov dword ptr [rbp - 0x1e8], ecx
    *(uint32_t*)0x7fff001fec48 = 0x8446977f;

    // 0x141882491: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1418824ad: cmp r14b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418824b4: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418824ba: mov dword ptr [rbp - 0x22c], r11d
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x1418824f0: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8413;

    // 0x141882500: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141882513: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x14188251d: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x141882523: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188252c: mov dword ptr [rbp - 0x214], ecx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x141882543: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7329;

    // 0x14188258a: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882594: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x14188259a: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418825a5: mov dword ptr [rbp - 0x224], ecx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1418825d7: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8752;

    // 0x1418825fd: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x14188260b: cmp cl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882614: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141882658: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882662: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v8991;

    // 0x141882669: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882672: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v9025;

    // 0x1418826c9: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v9145;

    // 0x1418826d0: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418826d6: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418826df: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v9195;

    // 0x141882718: mov qword ptr [rbp - 0x2e8], r14
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v9261;

    // 0x14188274b: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x14188275d: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882765: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9386;

    // 0x1418827b9: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418827c3: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9514;

    // 0x1418827ca: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418827d3: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v9548;

    // 0x1418827f7: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9579;

    // 0x141882853: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v9697;

    // 0x14188285d: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v9712;

    // 0x141882879: mov dword ptr [rbp - 0x220], edi
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x141882897: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188289e: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418828a4: mov dword ptr [rbp - 0x21c], r10d
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1418828d9: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9923;

    // 0x1418828f1: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418828fa: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1418828fd: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882959: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882962: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141882968: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882972: mov dword ptr [rbp - 0x1fc], ecx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1418829a2: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v10244;

    // 0x1418829d2: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1418829db: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1418829de: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418829e8: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141882a17: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v10427;

    // 0x141882a45: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882a4c: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882a56: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10539;

    // 0x141882a88: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v10603;

    // 0x141882ac0: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882ac7: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882ad1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10722;

    // 0x141882b2a: cmp r12b, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882b33: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v10864;

    // 0x141882b3a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882b42: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10898;

    // 0x141882bae: cmp r12b, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882bb7: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11056;

    // 0x141882bbe: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882bc6: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11090;

    // 0x141882c39: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v11224;

    // 0x141882c53: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x141882c67: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882c6d: cmp r12b, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882c73: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11341;

    // 0x141882ca8: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11425;

    // 0x141882cba: cmp r12b, r9b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882cc4: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x141882cca: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882cd3: mov dword ptr [rbp - 0x1f4], ecx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x141882cdc: mov dword ptr [rbp - 0x210], ecx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x141882ce5: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v11528;

    // 0x141882d0c: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11578;

    // 0x141882d2f: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141882d32: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882d38: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882d48: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141882d58: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11723;

    // 0x141882d77: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882d8a: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882d99: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141882db1: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v11876;

    // 0x141882ddb: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882de3: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141882de6: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882dfd: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v12001;

    // 0x141882e46: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v12100;

    // 0x141882e4d: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882e53: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882e6e: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v12159;

    // 0x141882e94: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v12207;

    // 0x141882ec3: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141882ec6: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882ecb: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882ee1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12325;

    // 0x141882f05: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12380;

    // 0x141882f38: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141882f3b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141882f3f: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141882f55: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12512;

    // 0x141882fda: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x70;
    *(uint8_t*)0x7fff001fec4e = 0x60;
    *(uint8_t*)0x7fff001fec4d = 0x12;
    *(uint8_t*)0x7fff001fec4c = 0xbd;
    *(uint8_t*)0x7fff001fec4b = 0x99;
    *(uint8_t*)0x7fff001fec4a = 0x83;
    *(uint8_t*)0x7fff001fec49 = 0x8f;
    *(uint64_t*)0x7fff001fec48 = v12680;

    // 0x14188304c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141883052: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x141883093: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141883099: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1418830da: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418830e0: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x141883125: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188312b: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x141883169: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188316f: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1418831b9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418831fc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141883203: mov dword ptr [rbp - 0x208], r14d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x141883242: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141883248: mov dword ptr [rbp - 0x204], ebx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint32_t*)0x7fff001fec2c = 0x1;

    // 0x141883286: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188328d: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x1418832ce: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418832d7: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13556;

    // 0x141883313: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188331b: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x1;
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x141883361: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418833c7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13849;

    // 0x1418833de: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xa6;
    *(uint8_t*)0x7fff001fed7d = 0x82;
    *(uint8_t*)0x7fff001fed7c = 0x36;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0x1c;
    *(uint8_t*)0x7fff001fed79 = 0xc7;
    *(uint64_t*)0x7fff001fed78 = v13883;

    // 0x14188340c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13920;

    // 0x141883421: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xaf;
    *(uint8_t*)0x7fff001fecb6 = 0xe;
    *(uint8_t*)0x7fff001fecb5 = 0xaa;
    *(uint8_t*)0x7fff001fecb4 = 0xb6;
    *(uint8_t*)0x7fff001fecb3 = 0x91;
    *(uint8_t*)0x7fff001fecb2 = 0x8b;
    *(uint8_t*)0x7fff001fecb1 = 0x34;
    *(uint64_t*)0x7fff001fecb0 = v13942;

    // 0x14188343c: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x9a;
    *(uint8_t*)0x7fff001fecae = 0x74;
    *(uint8_t*)0x7fff001fecad = 0x99;
    *(uint8_t*)0x7fff001fecac = 0xfb;
    *(uint8_t*)0x7fff001fecab = 0x28;
    *(uint8_t*)0x7fff001fecaa = 0x53;
    *(uint8_t*)0x7fff001feca9 = 0x6c;
    *(uint64_t*)0x7fff001feca8 = v13970;

    // 0x1418834a5: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t361;
    *(uint8_t*)0x7fff001fecce = t362;
    *(uint8_t*)0x7fff001feccd = t363;
    *(uint8_t*)0x7fff001feccc = t364;
    *(uint8_t*)0x7fff001feccb = t365;
    *(uint8_t*)0x7fff001fecca = t366;
    *(uint8_t*)0x7fff001fecc9 = t367;
    *(uint64_t*)0x7fff001fecc8 = v14104;

    // 0x1418834b3: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t368;
    *(uint8_t*)0x7fff001fecc6 = t369;
    *(uint8_t*)0x7fff001fecc5 = t370;
    *(uint8_t*)0x7fff001fecc4 = t371;
    *(uint8_t*)0x7fff001fecc3 = t372;
    *(uint8_t*)0x7fff001fecc2 = t373;
    *(uint8_t*)0x7fff001fecc1 = t374;
    *(uint64_t*)0x7fff001fecc0 = v14126;

    // 0x1418834e1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v14185;

    // 0x1418834f5: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t382;
    *(uint8_t*)0x7fff001fecbe = t383;
    *(uint8_t*)0x7fff001fecbd = t384;
    *(uint8_t*)0x7fff001fecbc = t385;
    *(uint8_t*)0x7fff001fecbb = t386;
    *(uint8_t*)0x7fff001fecba = t387;
    *(uint8_t*)0x7fff001fecb9 = t388;
    *(uint64_t*)0x7fff001fecb8 = v14205;

    // 0x141883575: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t389;
    *(uint8_t*)0x7fff001fed0e = t390;
    *(uint8_t*)0x7fff001fed0d = t391;
    *(uint8_t*)0x7fff001fed0c = t392;
    *(uint8_t*)0x7fff001fed0b = t393;
    *(uint8_t*)0x7fff001fed0a = t394;
    *(uint8_t*)0x7fff001fed09 = t395;
    *(uint64_t*)0x7fff001fed08 = v14356;

    // 0x1418837c3: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14943;

    // 0x141883c81: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v16522;

    // 0x141883e23: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16881;

    // 0x141883e9b: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xff;

    // 0x141883ea9: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x141883fa1: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x1418840a8: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x1418841ba: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18097;

    // 0x141884246: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18164;

    // 0x14188435a: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18471;

    // 0x1418843df: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v18758;

    // 0x1418844eb: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v19080;

    // 0x141884603: mov byte ptr [rbp - 0x68], r9b
    *(uint8_t*)0x7fff001fedc8 = 0xff;

    // 0x141884612: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1418846f8: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19723;

    // 0x141884707: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19749;

    // 0x141884711: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19768;

    // 0x14188472c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x33;
    *(uint8_t*)0x7fff001fedbe = 0x9d;
    *(uint8_t*)0x7fff001fedbd = 0xde;
    *(uint8_t*)0x7fff001fedbc = 0xfc;
    *(uint8_t*)0x7fff001fedbb = 0x47;
    *(uint8_t*)0x7fff001fedba = 0x28;
    *(uint8_t*)0x7fff001fedb9 = 0xb8;
    *(uint64_t*)0x7fff001fedb8 = v19791;

    // 0x141884744: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf4;
    *(uint64_t*)0x7fff001fedb0 = v19819;

    // 0x1418847a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19935;

    // 0x141884af1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20945;

    // 0x141884c0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21294;

    // 0x141884d3a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21648;

    // 0x141884e60: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22004;

    // 0x141884f85: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v22360;

    // 0x1418851c3: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23056;
```
