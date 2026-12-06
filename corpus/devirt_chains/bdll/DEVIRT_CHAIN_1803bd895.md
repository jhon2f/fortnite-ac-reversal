# Devirtualized pseudocode — chain bdll_1803bd895

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd895` |
| seed | `0xc320ab9a58747f3a` |
| insns_emulated | `4000` |
| expected_insns | `6708` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181444088` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3528 |
| raw mem_writes | 2617 |
| stmts after lifting | 6145 |
| constant-only writes before fold | 4849 |
| constant-only writes after fold  | 4849 |
| byte-stores coalesced | 301 |
| stmts killed by DCE | 3450 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xfffffffffffffff1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x1
   rsp = 0x7fff001fea30
   rip = 0x18144408b
```

## CSE common sub-expressions

```
    t1 = (v3479 ^ v3477)
    t2 = (v3483 * v3477)
    t3 = (v3524 >> 0x3c)
    t4 = (v3535 >> 0x20)
    t5 = zext<?>(v3544)
    t6 = (v3537 >> (zext<64>(extract<7:0>(v3528)) & 0x3f))
    t7 = (v3556 ^ v3554)
    t8 = (v3558 * v3554)
    t9 = (v3569 >> 0x3c)
   t10 = (v3547 ^ v3490)
   t11 = (v3580 * v3477)
   t12 = (v3591 >> 0x20)
   t13 = zext<?>(v3600)
   t14 = (v3593 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t15 = (v3603 ^ v3565)
   t16 = (v3610 * v3554)
   t17 = (v3617 ^ v3587)
   t18 = (v3628 ^ v3621)
   t19 = concat(0x0, ((v3642 == 0) ? 0x1 : 0x0))
   t20 = (v3659 ^ v3657)
   t21 = (v3672 * v3657)
   t22 = (v3683 >> 0x3c)
   t23 = (v3698 >> 0x20)
   t24 = zext<?>(v3707)
   t25 = (v3700 >> (zext<64>(extract<7:0>(v3691)) & 0x3f))
   t26 = (v3710 ^ v3679)
   t27 = (v3717 * v3657)
   t28 = (v3724 ^ v3587)
   t29 = (v3748 ^ v3728)
   t30 = concat(0x0, ((v3762 == 0) ? 0x1 : 0x0))
   t31 = (v3779 ^ v3777)
   t32 = (v3781 * v3777)
   t33 = (v3792 >> 0x3c)
   t34 = (v3803 >> 0x20)
   t35 = zext<?>(v3812)
   t36 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t37 = (v3815 ^ v3788)
   t38 = (v3822 * v3777)
   t39 = (v3829 ^ v3735)
   t40 = concat(0x0, ((v3862 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3862 == 0) ? 0x1 : 0x0))
   t42 = (v3883 ^ v3881)
   t43 = (v3885 * v3881)
   t44 = (v3913 >> 0x3a)
   t45 = (v3924 >> 0x20)
   t46 = zext<?>(v3933)
   t47 = (v3926 >> (zext<64>(extract<7:0>(v3917)) & 0x3f))
   t48 = (v3945 ^ v3943)
   t49 = (v3947 * v3943)
   t50 = (v3958 >> 0x3a)
   t51 = (v3969 >> 0x20)
   t52 = zext<?>(v3978)
   t53 = (v3971 >> (zext<64>(extract<7:0>(v3962)) & 0x3f))
   t54 = (v3936 ^ v3892)
   t55 = (v3988 * v3881)
   t56 = (v3981 ^ v3954)
   t57 = (v4019 ^ v4006)
   t58 = (v4021 * v4006)
   t59 = (v4032 >> 0x3a)
   t60 = (v3999 * v3943)
   t61 = (v4049 ^ v3995)
   t62 = (v4060 >> 0x20)
   t63 = zext<?>(v4069)
   t64 = (v4062 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t65 = (v4079 ^ v4053)
   t66 = (v4072 ^ v4028)
   t67 = (v4088 * v4006)
   t68 = (v4095 ^ v3995)
   t69 = (v4117 ^ v4099)
   t70 = (v4119 | v4081)
   t71 = concat(0x648e5948c66a5c, ((v4144 == 1) ? 0x1 : 0x0))
   t72 = (v3879 ^ v4148)
   t73 = (v4150 * v4148)
   t74 = (v4161 >> 0x3a)
   t75 = (v4172 >> 0x20)
   t76 = zext<?>(v4181)
   t77 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t78 = (v4184 ^ v4157)
   t79 = (v4191 * v4148)
   t80 = (v4198 ^ v3995)
   t81 = concat(0x0, ((v4224 == 1) ? 0x1 : 0x0))
   t82 = (v3655 | v3430)
   t83 = (v3877 | v4250)
   t84 = (v3775 | v4257)
   t85 = (v4309 * v4302)
   t86 = (v4315 + v4311)
   t87 = (v4325 * v4302)
   t88 = (v4331 + v4327)
   t89 = (v5090 + v4495)
   t90 = (v5151 - v5159)
   t91 = (v5175 + v5167)
   t92 = (v5185 + v5204)
   t93 = (v20862 ^ v20858)
   t94 = (v20864 * v20858)
   t95 = (v20886 >> 0xa)
   t96 = (v20871 >> 0x20)
   t97 = zext<?>(v20906)
   t98 = (v20899 >> (zext<64>(extract<7:0>(v20892)) & 0x3f))
   t99 = (v20918 ^ v20916)
  t100 = (v20922 * v20916)
  t101 = (v20944 >> 0xa)
  t102 = (v20929 >> 0x20)
  t103 = zext<?>(v20964)
  t104 = (v20957 >> (zext<64>(extract<7:0>(v20950)) & 0x3f))
  t105 = (v20976 ^ v20974)
  t106 = (v20978 * v20974)
  t107 = (v20989 >> 0xa)
  t108 = (v21000 >> 0x20)
  t109 = zext<?>(v21009)
  t110 = (v21002 >> (zext<64>(extract<7:0>(v20993)) & 0x3f))
  t111 = (v20920 ^ v21019)
  t112 = (v21021 * v21019)
  t113 = (v21032 >> 0xa)
  t114 = (v21043 >> 0x20)
  t115 = zext<?>(v21052)
  t116 = (v21045 >> (zext<64>(extract<7:0>(v21036)) & 0x3f))
  t117 = (v20909 ^ v20871)
  t118 = (v21400 * v21407)
  t119 = (v20967 ^ v20929)
  t120 = (v21413 * v21420)
  t121 = (v21409 ^ v21422)
  t122 = (v21433 ^ v21426)
  t123 = (v21012 ^ v20985)
  t124 = (v21455 * v21462)
  t125 = (v21464 ^ v21422)
  t126 = (v21475 ^ v21468)
  t127 = (v21055 ^ v21028)
  t128 = (v21495 * v21502)
  t129 = (v21504 ^ v21422)
  t130 = (v21515 ^ v21508)
  t131 = (v21593 | v21442)
  t132 = (v21595 | v21524)
  t133 = concat(0x0, ((v21614 == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v21477), 0x8a)
  t135 = zext<?>(v21684)
  t136 = (v21780 | v3637)
  t137 = concat(0x5962d954b5dba8, ((v21787 == 1) ? 0x1 : 0x0))
  t138 = (v21791 ^ v21789)
  t139 = (v21795 * v21789)
  t140 = (v21806 >> 0x3c)
  t141 = (v21817 >> 0x20)
  t142 = zext<?>(v21826)
  t143 = (v21819 >> (zext<64>(extract<7:0>(v21810)) & 0x3f))
  t144 = (v21849 ^ v21847)
  t145 = (v21851 * v21847)
  t146 = concat(extract<63:8>(v21827), 0xfa)
  t147 = (v21873 >> 0x3a)
  t148 = (v21858 >> 0x20)
  t149 = zext<?>(v21891)
  t150 = (v21884 >> (zext<64>(extract<7:0>(v21877)) & 0x3f))
  t151 = (v21948 + v21985)
  t152 = (v22004 - v21989)
  t153 = (v22207 ^ v21802)
  t154 = (v22209 * v22216)
  t155 = (v22218 ^ v3587)
  t156 = (v22222 - v21758)
  t157 = (v22256 + v22248)
  t158 = (v22266 ^ v21858)
  t159 = (v22268 * v22275)
  t160 = (v22277 ^ v3995)
  t161 = (v22281 - v21758)
  t162 = (v22361 + v22353)
  t163 = (v22422 * v4415)
  t164 = (v21987 - v22457)
  t165 = (v22424 + v22006)
  t166 = (v22491 * v22493)
  t167 = (v22495 + v22006)
  t168 = (v22006 + v22493)
  t169 = (v22457 + v22438)
  t170 = (v22658 - v22196)
  t171 = (v22683 + v22196)
  t172 = -(v22687)
  t173 = (v22671 - v22711)
  t174 = extract<63:56>(v2059)
  t175 = extract<55:48>(v2059)
  t176 = extract<47:40>(v2059)
  t177 = extract<39:32>(v2059)
  t178 = extract<31:24>(v2059)
  t179 = extract<23:16>(v2059)
  t180 = extract<15:8>(v2059)
  t181 = extract<63:56>(v2050)
  t182 = extract<55:48>(v2050)
  t183 = extract<47:40>(v2050)
  t184 = extract<39:32>(v2050)
  t185 = extract<31:24>(v2050)
  t186 = extract<23:16>(v2050)
  t187 = extract<15:8>(v2050)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2247)
  t231 = extract<55:48>(v2247)
  t232 = extract<47:40>(v2247)
  t233 = extract<39:32>(v2247)
  t234 = extract<31:24>(v2247)
  t235 = extract<23:16>(v2247)
  t236 = extract<15:8>(v2247)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<31:0>(v3528)
  t259 = extract<31:0>(v3573)
  t260 = extract<63:56>(v3637)
  t261 = extract<55:48>(v3637)
  t262 = extract<47:40>(v3637)
  t263 = extract<39:32>(v3637)
  t264 = extract<31:24>(v3637)
  t265 = extract<23:16>(v3637)
  t266 = extract<15:8>(v3637)
  t267 = extract<63:56>(v3481)
  t268 = extract<55:48>(v3481)
  t269 = extract<47:40>(v3481)
  t270 = extract<39:32>(v3481)
  t271 = extract<31:24>(v3481)
  t272 = extract<23:16>(v3481)
  t273 = extract<15:8>(v3481)
  t274 = extract<31:0>(v3691)
  t275 = extract<63:56>(v3587)
  t276 = extract<55:48>(v3587)
  t277 = extract<47:40>(v3587)
  t278 = extract<39:32>(v3587)
  t279 = extract<31:24>(v3587)
  t280 = extract<23:16>(v3587)
  t281 = extract<15:8>(v3587)
  t282 = extract<63:56>(v3757)
  t283 = extract<55:48>(v3757)
  t284 = extract<47:40>(v3757)
  t285 = extract<39:32>(v3757)
  t286 = extract<31:24>(v3757)
  t287 = extract<23:16>(v3757)
  t288 = extract<15:8>(v3757)
  t289 = extract<31:0>(v3796)
  t290 = (v3833 - v3840)
  t291 = extract<31:0>(v3917)
  t292 = extract<31:0>(v3962)
  t293 = extract<63:56>(v3879)
  t294 = extract<55:48>(v3879)
  t295 = extract<47:40>(v3879)
  t296 = extract<39:32>(v3879)
  t297 = extract<31:24>(v3879)
  t298 = extract<23:16>(v3879)
  t299 = extract<15:8>(v3879)
  t300 = extract<31:0>(v4042)
  t301 = extract<63:56>(v3995)
  t302 = extract<55:48>(v3995)
  t303 = extract<47:40>(v3995)
  t304 = extract<39:32>(v3995)
  t305 = extract<31:24>(v3995)
  t306 = extract<23:16>(v3995)
  t307 = extract<15:8>(v3995)
  t308 = extract<31:0>(v4165)
  t309 = (v4209 - v4216)
  t310 = extract<63:56>(v4415)
  t311 = extract<55:48>(v4415)
  t312 = extract<47:40>(v4415)
  t313 = extract<39:32>(v4415)
  t314 = extract<31:24>(v4415)
  t315 = extract<23:16>(v4415)
  t316 = extract<15:8>(v4415)
  t317 = extract<63:56>(v4469)
  t318 = extract<55:48>(v4469)
  t319 = extract<47:40>(v4469)
  t320 = extract<39:32>(v4469)
  t321 = extract<31:24>(v4469)
  t322 = extract<23:16>(v4469)
  t323 = extract<15:8>(v4469)
  t324 = extract<63:56>(v4482)
  t325 = extract<55:48>(v4482)
  t326 = extract<47:40>(v4482)
  t327 = extract<39:32>(v4482)
  t328 = extract<31:24>(v4482)
  t329 = extract<23:16>(v4482)
  t330 = extract<15:8>(v4482)
  t331 = extract<63:56>(v4495)
  t332 = extract<55:48>(v4495)
  t333 = extract<47:40>(v4495)
  t334 = extract<39:32>(v4495)
  t335 = extract<31:24>(v4495)
  t336 = extract<23:16>(v4495)
  t337 = extract<15:8>(v4495)
  t338 = extract<63:56>(v4508)
  t339 = extract<55:48>(v4508)
  t340 = extract<47:40>(v4508)
  t341 = extract<39:32>(v4508)
  t342 = extract<31:24>(v4508)
  t343 = extract<23:16>(v4508)
  t344 = extract<15:8>(v4508)
  t345 = extract<63:56>(v4521)
  t346 = extract<55:48>(v4521)
  t347 = extract<47:40>(v4521)
  t348 = extract<39:32>(v4521)
  t349 = extract<31:24>(v4521)
  t350 = extract<23:16>(v4521)
  t351 = extract<15:8>(v4521)
  t352 = extract<63:56>(v4534)
  t353 = extract<55:48>(v4534)
  t354 = extract<47:40>(v4534)
  t355 = extract<39:32>(v4534)
  t356 = extract<31:24>(v4534)
  t357 = extract<23:16>(v4534)
  t358 = extract<15:8>(v4534)
  t359 = extract<63:56>(v20871)
  t360 = extract<55:48>(v20871)
  t361 = extract<47:40>(v20871)
  t362 = extract<39:32>(v20871)
  t363 = extract<31:24>(v20871)
  t364 = extract<23:16>(v20871)
  t365 = extract<15:8>(v20871)
  t366 = extract<31:0>(v20892)
  t367 = extract<63:56>(v20929)
  t368 = extract<55:48>(v20929)
  t369 = extract<47:40>(v20929)
  t370 = extract<39:32>(v20929)
  t371 = extract<31:24>(v20929)
  t372 = extract<23:16>(v20929)
  t373 = extract<15:8>(v20929)
  t374 = extract<31:0>(v20950)
  t375 = extract<31:0>(v20993)
  t376 = extract<31:0>(v21036)
  t377 = extract<63:56>(v21435)
  t378 = extract<55:48>(v21435)
  t379 = extract<47:40>(v21435)
  t380 = extract<39:32>(v21435)
  t381 = extract<31:24>(v21435)
  t382 = extract<23:16>(v21435)
  t383 = extract<15:8>(v21435)
  t384 = extract<63:56>(v21477)
  t385 = extract<55:48>(v21477)
  t386 = extract<47:40>(v21477)
  t387 = extract<39:32>(v21477)
  t388 = extract<31:24>(v21477)
  t389 = extract<23:16>(v21477)
  t390 = extract<15:8>(v21477)
  t391 = extract<63:56>(v21517)
  t392 = extract<55:48>(v21517)
  t393 = extract<47:40>(v21517)
  t394 = extract<39:32>(v21517)
  t395 = extract<31:24>(v21517)
  t396 = extract<23:16>(v21517)
  t397 = extract<15:8>(v21517)
  t398 = extract<31:0>(v21616)
  t399 = extract<31:0>(v21810)
  t400 = extract<63:56>(v21829)
  t401 = extract<55:48>(v21829)
  t402 = extract<47:40>(v21829)
  t403 = extract<39:32>(v21829)
  t404 = extract<31:24>(v21829)
  t405 = extract<23:16>(v21829)
  t406 = extract<15:8>(v21829)
  t407 = extract<63:56>(v21858)
  t408 = extract<55:48>(v21858)
  t409 = extract<47:40>(v21858)
  t410 = extract<39:32>(v21858)
  t411 = extract<31:24>(v21858)
  t412 = extract<23:16>(v21858)
  t413 = extract<15:8>(v21858)
  t414 = extract<31:0>(v21877)
  t415 = extract<63:56>(v21894)
  t416 = extract<55:48>(v21894)
  t417 = extract<47:40>(v21894)
  t418 = extract<39:32>(v21894)
  t419 = extract<31:24>(v21894)
  t420 = extract<23:16>(v21894)
  t421 = extract<15:8>(v21894)
  t422 = extract<63:56>(v21989)
  t423 = extract<55:48>(v21989)
  t424 = extract<47:40>(v21989)
  t425 = extract<39:32>(v21989)
  t426 = extract<31:24>(v21989)
  t427 = extract<23:16>(v21989)
  t428 = extract<15:8>(v21989)
  t429 = extract<63:56>(v22222)
  t430 = extract<55:48>(v22222)
  t431 = extract<47:40>(v22222)
  t432 = extract<39:32>(v22222)
  t433 = extract<31:24>(v22222)
  t434 = extract<23:16>(v22222)
  t435 = extract<15:8>(v22222)
  t436 = extract<63:56>(v22281)
  t437 = extract<55:48>(v22281)
  t438 = extract<47:40>(v22281)
  t439 = extract<39:32>(v22281)
  t440 = extract<31:24>(v22281)
  t441 = extract<23:16>(v22281)
  t442 = extract<15:8>(v22281)
  t443 = extract<63:56>(v22639)
  t444 = extract<55:48>(v22639)
  t445 = extract<47:40>(v22639)
  t446 = extract<39:32>(v22639)
  t447 = extract<31:24>(v22639)
  t448 = extract<23:16>(v22639)
  t449 = extract<15:8>(v22639)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f974ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18144053d: mov rbp, rsp
    rbp = v2770;

    // 0x181440540: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x18144054e: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181440556: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18144055e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18144057d: mov r8, rax
    r8 = v2805;

    // 0x181440580: mov r14, rax
    r14 = v2805;

    // 0x181440583: xor r8, rsi
    r8 = v2818;

    // 0x181440594: mov rax, r8
    rax = v2831;

    // 0x1814405a4: mov rdi, r8
    rdi = v2831;

    // 0x1814405cb: mov r9, r14
    r9 = v2822;

    // 0x1814405ce: xor r9, r8
    r9 = v2908;

    // 0x1814405d5: mov rax, r9
    rax = v2919;

    // 0x1814405eb: mov rdx, r9
    rdx = v2919;

    // 0x1814405f4: shr rdx, cl
    rdx = v2946;

    // 0x181440624: mov r9, r14
    r9 = v2822;

    // 0x181440627: mov r15, r14
    r15 = v2822;

    // 0x18144062e: xor r9, rdi
    r9 = v3009;

    // 0x181440635: mov rax, r9
    rax = v3033;

    // 0x181440648: mov r10, r9
    r10 = v3033;

    // 0x181440680: or rax, r8
    rax = v2989;

    // 0x181440691: mov r9, r15
    r9 = v3013;

    // 0x181440694: xor r9, r8
    r9 = v3146;

    // 0x18144069b: mov rax, r9
    rax = v3157;

    // 0x1814406a4: mov r10, r9
    r10 = v3157;

    // 0x1814406e8: imul rax, rcx
    rax = v3260;

    // 0x181440744: add r12, rsi
    r12 = v3382;

    // 0x18144077a: mov r15, qword ptr [rbp - 0x320]
    r15 = v2673;

    // 0x181440781: mov rax, qword ptr [r15 + 8]
    rax = v2059;

    // 0x18144078f: mov r8, rax
    r8 = v3475;

    // 0x181440792: mov rsi, rax
    rsi = v3475;

    // 0x181440795: xor r8, rdi
    r8 = t1;

    // 0x181440798: imul r8, rdi
    r8 = t2;

    // 0x18144079f: mov r14, r11
    r14 = v2807;

    // 0x1814407af: mov rax, r8
    rax = v3490;

    // 0x1814407b4: shr rax, cl
    rax = t3;

    // 0x1814407b7: mov r11, r8
    r11 = v3490;

    // 0x1814407ba: shr r11, 0x20
    r11 = t4;

    // 0x1814407be: mov ecx, eax
    rcx = t5;

    // 0x1814407c0: shr r11, cl
    r11 = t6;

    // 0x1814407cd: mov r10, rsi
    r10 = v3481;

    // 0x1814407d0: xor r10, r9
    r10 = t7;

    // 0x1814407d3: imul r10, r9
    r10 = t8;

    // 0x1814407d7: mov rax, r10
    rax = v3565;

    // 0x1814407dc: shr rax, cl
    rax = t9;

    // 0x1814407df: xor r11, r8
    r11 = t10;

    // 0x1814407e2: imul r11, rdi
    r11 = t11;

    // 0x1814407e6: mov r8, r10
    r8 = v3565;

    // 0x1814407e9: shr r8, 0x20
    r8 = t12;

    // 0x1814407ed: mov ecx, eax
    rcx = t13;

    // 0x1814407ef: shr r8, cl
    r8 = t14;

    // 0x1814407f2: xor r8, r10
    r8 = t15;

    // 0x1814407f5: imul r8, r9
    r8 = t16;

    // 0x1814407f9: xor r8, r11
    r8 = t17;

    // 0x181440809: xor rax, r8
    rax = t18;

    // 0x181440813: setne r12b
    r12 = t19;

    // 0x181440821: mov r9, rsi
    r9 = v3481;

    // 0x18144082b: xor r9, r8
    r9 = t20;

    // 0x18144082e: imul r9, r8
    r9 = t21;

    // 0x181440832: mov rax, r9
    rax = v3679;

    // 0x18144083d: shr rax, cl
    rax = t22;

    // 0x181440840: mov r10, r9
    r10 = v3679;

    // 0x181440843: shr r10, 0x20
    r10 = t23;

    // 0x181440847: mov ecx, eax
    rcx = t24;

    // 0x181440849: shr r10, cl
    r10 = t25;

    // 0x18144084c: xor r10, r9
    r10 = t26;

    // 0x18144084f: imul r10, r8
    r10 = t27;

    // 0x181440853: xor r10, r11
    r10 = t28;

    // 0x181440856: mov rbx, r11
    rbx = v3587;

    // 0x18144086d: xor rax, r10
    rax = t29;

    // 0x181440877: setne r8b
    r8 = t30;

    // 0x181440885: mov r10, rsi
    r10 = v3481;

    // 0x181440888: xor r10, r9
    r10 = t31;

    // 0x18144088b: imul r10, r9
    r10 = t32;

    // 0x18144088f: mov rax, r10
    rax = v3788;

    // 0x181440894: shr rax, cl
    rax = t33;

    // 0x181440897: mov r11, r10
    r11 = v3788;

    // 0x18144089a: shr r11, 0x20
    r11 = t34;

    // 0x18144089e: mov ecx, eax
    rcx = t35;

    // 0x1814408a0: shr r11, cl
    r11 = t36;

    // 0x1814408a3: xor r11, r10
    r11 = t37;

    // 0x1814408a6: imul r11, r9
    r11 = t38;

    // 0x1814408aa: xor r11, rbx
    r11 = t39;

    // 0x1814408bf: sete cl
    rcx = t40;

    // 0x1814408c9: setne r9b
    r9 = t41;

    // 0x1814408cd: mov rsi, qword ptr [r15 + 0xb8]
    rsi = v2054;

    // 0x1814408de: mov r11, rsi
    r11 = v3879;

    // 0x1814408e1: xor r11, r10
    r11 = t42;

    // 0x1814408e4: imul r11, r10
    r11 = t43;

    // 0x1814408f1: mov rax, r11
    rax = v3892;

    // 0x1814408f6: shr rax, cl
    rax = t44;

    // 0x1814408f9: mov rdx, r11
    rdx = v3892;

    // 0x1814408fc: shr rdx, 0x20
    rdx = t45;

    // 0x181440900: mov ecx, eax
    rcx = t46;

    // 0x181440902: shr rdx, cl
    rdx = t47;

    // 0x18144090f: mov r15, rsi
    r15 = v3879;

    // 0x181440912: xor r15, rdi
    r15 = t48;

    // 0x181440915: imul r15, rdi
    r15 = t49;

    // 0x181440919: mov rax, r15
    rax = v3954;

    // 0x18144091e: shr rax, cl
    rax = t50;

    // 0x181440921: mov r14, r15
    r14 = v3954;

    // 0x181440924: shr r14, 0x20
    r14 = t51;

    // 0x181440928: mov ecx, eax
    rcx = t52;

    // 0x18144092a: shr r14, cl
    r14 = t53;

    // 0x18144092d: xor rdx, r11
    rdx = t54;

    // 0x181440930: imul rdx, r10
    rdx = t55;

    // 0x181440934: xor r14, r15
    r14 = t56;

    // 0x181440948: mov r11, rsi
    r11 = v3879;

    // 0x18144094b: xor r11, r10
    r11 = t57;

    // 0x18144094e: imul r11, r10
    r11 = t58;

    // 0x181440952: mov rax, r11
    rax = v4028;

    // 0x181440960: shr rax, cl
    rax = t59;

    // 0x181440963: imul r14, rdi
    r14 = t60;

    // 0x181440967: xor r14, rdx
    r14 = t61;

    // 0x18144096a: mov rbx, r11
    rbx = v4028;

    // 0x18144096d: shr rbx, 0x20
    rbx = t62;

    // 0x181440971: mov ecx, eax
    rcx = t63;

    // 0x181440973: shr rbx, cl
    rbx = t64;

    // 0x181440980: xor rax, r14
    rax = t65;

    // 0x181440983: xor rbx, r11
    rbx = t66;

    // 0x181440986: imul rbx, r10
    rbx = t67;

    // 0x18144098a: xor rbx, rdx
    rbx = t68;

    // 0x18144099e: xor rcx, rbx
    rcx = t69;

    // 0x1814409a1: mov r13, qword ptr [rbp - 0x328]
    r13 = v3460;

    // 0x1814409ab: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2807;

    // 0x1814409b5: or rcx, rax
    rcx = t70;

    // 0x1814409b8: sete r10b
    r10 = t71;

    // 0x1814409c6: xor rsi, r11
    rsi = t72;

    // 0x1814409c9: imul rsi, r11
    rsi = t73;

    // 0x1814409cd: mov rax, rsi
    rax = v4157;

    // 0x1814409d3: shr rax, cl
    rax = t74;

    // 0x1814409d6: mov r15, rsi
    r15 = v4157;

    // 0x1814409d9: shr r15, 0x20
    r15 = t75;

    // 0x1814409dd: mov ecx, eax
    rcx = t76;

    // 0x1814409df: shr r15, cl
    r15 = t77;

    // 0x1814409e2: xor r15, rsi
    r15 = t78;

    // 0x1814409e5: imul r15, r11
    r15 = t79;

    // 0x1814409ec: xor r15, rdx
    r15 = t80;

    // 0x181440a01: sete cl
    rcx = t81;

    // 0x181440a11: or r12, qword ptr [rbp - 0x38]
    r12 = t82;

    // 0x181440a15: or r9, r12
    r9 = t83;

    // 0x181440a18: or r8, r9
    r8 = t84;

    // 0x181440a25: or rcx, rax
    rcx = v4271;

    // 0x181440a2f: or r8, rcx
    r8 = v4264;

    // 0x181440a3c: imul rax, r8
    rax = t85;

    // 0x181440a4a: add rsi, rax
    rsi = t86;

    // 0x181440a57: imul rax, r8
    rax = t87;

    // 0x181440a65: add rcx, rax
    rcx = t88;

    // 0x181440a68: mov rdx, qword ptr [rbp - 0x320]
    rdx = v2673;

    // 0x181440a97: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3242;

    // 0x181440a9e: imul rax, r13
    rax = v4373;

    // 0x181440ab4: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x181440abe: mov rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x181440aee: mov rax, qword ptr [rdx + 0x78]
    rax = v2048;

    // 0x181440af9: mov rax, qword ptr [rdx + 0x80]
    rax = v2049;

    // 0x181440b07: mov r9, qword ptr [rdx + 0xa0]
    r9 = v2055;

    // 0x181440b15: mov rax, qword ptr [rdx + 0xc8]
    rax = v2051;

    // 0x181440b23: mov rax, qword ptr [rdx + 0xf0]
    rax = v2247;

    // 0x181440b31: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x181440b65: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3394;

    // 0x181440b77: mov r15, rdi
    r15 = v4130;

    // 0x181440b8a: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v2878;

    // 0x181440b95: imul rdx, r13
    rdx = v4619;

    // 0x181440b99: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3339;

    // 0x181440ba6: mov r8, qword ptr [rbp - 0x58]
    r8 = v2803;

    // 0x181440bb0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3313;

    // 0x181440bbb: add rax, rcx
    rax = v4653;

    // 0x181440bed: mov rdi, rdx
    rdi = v4697;

    // 0x181440c15: imul rdx, r13
    rdx = v4750;

    // 0x181440c29: add rcx, rax
    rcx = v4780;

    // 0x181440c72: imul rsi, r13
    rsi = v4851;

    // 0x181440c86: add rcx, rdx
    rcx = v4881;

    // 0x181440cb5: imul rsi, r13
    rsi = v4933;

    // 0x181440cc9: add rcx, rdx
    rcx = v4963;

    // 0x181440cf8: imul rsi, r13
    rsi = v5023;

    // 0x181440d05: mov rbx, r8
    rbx = v4643;

    // 0x181440d0f: add rcx, rdx
    rcx = v5055;

    // 0x181440d37: mov r8, qword ptr [rbp - 0x48]
    r8 = v2822;

    // 0x181440d52: mov rdi, rsi
    rdi = v5122;

    // 0x181440d6a: add rdx, rbp
    rdx = v2782;

    // 0x181440d74: add rax, r9
    rax = t89;

    // 0x181440d77: sub rdx, rax
    rdx = t90;

    // 0x181440d84: add rsi, rdx
    rsi = t91;

    // 0x181440d87: add rax, rcx
    rax = v5159;

    // 0x181440d8a: mov rcx, qword ptr [rbp - 0x398]
    rcx = v3283;

    // 0x181440d97: imul rsi, rcx
    rsi = v5177;

    // 0x181440d9b: mov rdi, rcx
    rdi = v5202;

    // 0x181440da5: add rax, rsi
    rax = t92;

    // 0x181440dd2: add rax, r12
    rax = v4625;

    // 0x181440dd8: mov r9, rcx
    r9 = v5235;

    // 0x181440def: mov rsi, rcx
    rsi = v5279;

    // 0x181440e06: mov rcx, rax
    rcx = v5304;

    // 0x181440e0d: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x181440e27: imul rsi, rdi
    rsi = v5287;

    // 0x181440e49: add rsi, rdx
    rsi = v5380;

    // 0x181440e81: mov r8, r14
    r8 = v4467;

    // 0x181440eca: mov rcx, r8
    rcx = v5476;

    // 0x181440f5d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5560;

    // 0x181440f74: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2807;

    // 0x181440f91: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5425;

    // 0x181440fd6: mov rax, qword ptr [rbp - 0x18]
    rax = v5304;

    // 0x181441079: mov r9, rsi
    r9 = v6254;

    // 0x18144107c: xor r9, r8
    r9 = v6261;

    // 0x18144108e: mov rax, r9
    rax = v6272;

    // 0x181441097: mov rdi, r9
    rdi = v6272;

    // 0x1814410ad: mov r11, rsi
    r11 = v6254;

    // 0x1814410b0: xor r11, r10
    r11 = v6322;

    // 0x1814410b7: mov rax, r11
    rax = v6333;

    // 0x1814410c0: xor rdi, r9
    rdi = v6272;

    // 0x1814410c3: mov r9, r11
    r9 = v6333;

    // 0x1814410e4: mov r11, rsi
    r11 = v6254;

    // 0x1814410e7: xor r11, r10
    r11 = v6388;

    // 0x1814410ee: mov rax, r11
    rax = v6399;

    // 0x1814410fe: mov rbx, r11
    rbx = v6399;

    // 0x18144112b: xor rsi, r10
    rsi = v6470;

    // 0x181441132: mov rax, rsi
    rax = v6479;

    // 0x181441148: mov r11, rsi
    r11 = v6479;

    // 0x181441157: xor r11, rsi
    r11 = v6479;

    // 0x181441174: mov r8, qword ptr [rbp - 0x40]
    r8 = v5476;

    // 0x18144117b: mov rdi, r13
    rdi = v5289;

    // 0x1814411cb: mov r14, qword ptr [rbp - 0x98]
    r14 = v5842;

    // 0x181441200: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5425;

    // 0x181441210: mov rsi, r13
    rsi = v5289;

    // 0x1814412a3: mov rax, qword ptr [rbp - 0x38]
    rax = v5425;

    // 0x1814412b1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5289;

    // 0x181441311: mov rsi, rax
    rsi = v7237;

    // 0x18144131b: mov rax, rcx
    rax = v7088;

    // 0x181441322: mov r10, qword ptr [rbp - 0x40]
    r10 = v5476;

    // 0x181441326: mov rcx, r10
    rcx = v7266;

    // 0x18144133d: mov rax, qword ptr [rbp - 0x38]
    rax = v5425;

    // 0x18144138c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6957;

    // 0x181441428: mov rdi, rdx
    rdi = v7666;

    // 0x18144142b: xor rdi, rax
    rdi = v7673;

    // 0x181441432: mov rax, rdi
    rax = v7684;

    // 0x18144143e: mov r14, rdi
    r14 = v7684;

    // 0x181441454: mov r9, rdx
    r9 = v7666;

    // 0x181441457: xor r9, rax
    r9 = v7719;

    // 0x18144145e: mov rax, r9
    rax = v7730;

    // 0x181441466: mov r15, r9
    r15 = v7730;

    // 0x18144147c: mov r13, rdx
    r13 = v7666;

    // 0x18144147f: xor r13, rax
    r13 = v7763;

    // 0x181441486: mov rax, r13
    rax = v7774;

    // 0x18144148e: mov r12, r13
    r12 = v7774;

    // 0x1814414a4: xor rdx, rbx
    rdx = v7807;

    // 0x1814414ab: mov rax, rdx
    rax = v7816;

    // 0x1814414bb: mov r8, r10
    r8 = v7266;

    // 0x1814414d9: mov r10, rdx
    r10 = v7816;

    // 0x181441517: xor r12, r13
    r12 = v7774;

    // 0x18144153b: xor r10, rdx
    r10 = v7816;

    // 0x18144157e: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5777;

    // 0x1814415d2: mov rax, qword ptr [rbp - 0x218]
    rax = v7022;

    // 0x1814415e4: mov r15, rax
    r15 = v8198;

    // 0x181441617: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5560;

    // 0x18144165a: mov rax, qword ptr [rbp - 0x160]
    rax = v7216;

    // 0x181441675: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6703;

    // 0x1814416b9: mov r13, r14
    r13 = v8536;

    // 0x1814416bc: xor r13, rax
    r13 = v8543;

    // 0x1814416c3: mov rax, r13
    rax = v8554;

    // 0x1814416ce: mov r10, r13
    r10 = v8554;

    // 0x1814416e4: mov r15, r14
    r15 = v8536;

    // 0x1814416e7: xor r15, rax
    r15 = v8589;

    // 0x1814416ee: mov rax, r15
    rax = v8600;

    // 0x1814416f6: mov r12, r15
    r12 = v8600;

    // 0x18144170c: mov r9, r14
    r9 = v8536;

    // 0x18144170f: xor r9, rax
    r9 = v8633;

    // 0x181441716: mov rax, r9
    rax = v8644;

    // 0x18144171e: mov rbx, r9
    rbx = v8644;

    // 0x181441734: xor r14, rdi
    r14 = v8677;

    // 0x18144173b: mov rax, r14
    rax = v8686;

    // 0x181441743: mov r8, r14
    r8 = v8686;

    // 0x18144175e: mov rax, qword ptr [rbp - 0xd8]
    rax = v2807;

    // 0x1814417b0: xor r12, r15
    r12 = v8600;

    // 0x1814417d1: xor rbx, r9
    rbx = v8644;

    // 0x181441842: mov r8, qword ptr [rbp - 0x10]
    r8 = v5289;

    // 0x181441846: mov r9, r8
    r9 = v9054;

    // 0x18144184d: mov r14, qword ptr [rbp - 0x40]
    r14 = v5476;

    // 0x181441851: mov rcx, r14
    rcx = v9065;

    // 0x18144186c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5425;

    // 0x181441870: mov rcx, rdi
    rcx = v9106;

    // 0x18144188f: mov rdx, rdi
    rdx = v9106;

    // 0x18144189d: mov rdx, r8
    rdx = v9054;

    // 0x1814418ab: mov r8, r14
    r8 = v9065;

    // 0x1814418ae: mov rax, r14
    rax = v9065;

    // 0x1814418f4: mov r13, rcx
    r13 = v9292;

    // 0x1814418fe: mov rsi, rax
    rsi = v9195;

    // 0x181441905: mov rcx, rdi
    rcx = v9106;

    // 0x181441913: mov rax, qword ptr [rbp - 0x10]
    rax = v5289;

    // 0x181441917: mov r10, rax
    r10 = v9341;

    // 0x181441957: mov rbx, rdx
    rbx = v9453;

    // 0x181441980: mov r14, r11
    r14 = v9518;

    // 0x18144198a: mov rdx, rax
    rdx = v9341;

    // 0x181441991: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5476;

    // 0x181441a9c: mov r9, rdx
    r9 = v9952;

    // 0x181441a9f: xor r9, rax
    r9 = v9959;

    // 0x181441aa6: mov rax, r9
    rax = v9970;

    // 0x181441ab3: mov rdi, r9
    rdi = v9970;

    // 0x181441ac9: mov r11, rdx
    r11 = v9952;

    // 0x181441acc: xor r11, rax
    r11 = v10005;

    // 0x181441ad3: mov rax, r11
    rax = v10016;

    // 0x181441adc: mov r14, r11
    r14 = v10016;

    // 0x181441af2: mov r12, rdx
    r12 = v9952;

    // 0x181441af5: xor r12, r15
    r12 = v10049;

    // 0x181441afc: mov rax, r12
    rax = v10060;

    // 0x181441b05: mov r13, r12
    r13 = v10060;

    // 0x181441b1b: xor rdx, r10
    rdx = v10093;

    // 0x181441b22: mov rax, rdx
    rax = v10102;

    // 0x181441b39: mov r8, qword ptr [rbp - 0x100]
    r8 = v7847;

    // 0x181441b50: mov rsi, rdx
    rsi = v10102;

    // 0x181441b5c: xor rdi, r9
    rdi = v9970;

    // 0x181441b6d: xor r14, r11
    r14 = v10016;

    // 0x181441b8e: xor r13, r12
    r13 = v10060;

    // 0x181441bf4: mov rax, qword ptr [rbp - 0x30]
    rax = v6703;

    // 0x181441bf8: mov rdi, qword ptr [rbp - 0x210]
    rdi = v9518;

    // 0x181441c0e: mov r10, qword ptr [rbp - 0x10]
    r10 = v5289;

    // 0x181441c12: mov r11, r10
    r11 = v10419;

    // 0x181441c19: mov r9, qword ptr [rbp - 0x40]
    r9 = v5476;

    // 0x181441c1d: mov r8, r9
    r8 = v10430;

    // 0x181441c5b: mov r12, qword ptr [rbp - 0x38]
    r12 = v5425;

    // 0x181441c5f: mov rax, r12
    rax = v10522;

    // 0x181441c76: mov rdi, r9
    rdi = v10430;

    // 0x181441c7d: mov rax, r12
    rax = v10522;

    // 0x181441c8b: mov rax, r10
    rax = v10419;

    // 0x181441c8e: mov rsi, r10
    rsi = v10419;

    // 0x181441cb6: mov rcx, r14
    rcx = v10609;

    // 0x181441ccb: mov r13, rcx
    r13 = v10684;

    // 0x181441cdf: mov rcx, r12
    rcx = v10522;

    // 0x181441ced: mov r11, rsi
    r11 = v10591;

    // 0x181441cf0: mov r12, rsi
    r12 = v10591;

    // 0x181441cf7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5476;

    // 0x181441cfb: mov r15, rsi
    r15 = v10753;

    // 0x181441d20: mov r10, rdi
    r10 = v10807;

    // 0x181441d6b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5425;

    // 0x181441d6f: mov r13, rdi
    r13 = v10950;

    // 0x181441d82: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4454;

    // 0x181441e7d: mov r9, r12
    r9 = v11338;

    // 0x181441e80: xor r9, rax
    r9 = v11345;

    // 0x181441e87: mov rax, r9
    rax = v11356;

    // 0x181441e92: mov r8, r9
    r8 = v11356;

    // 0x181441ea8: mov rdi, r12
    rdi = v11338;

    // 0x181441eab: xor rdi, rax
    rdi = v11391;

    // 0x181441eb2: mov rax, rdi
    rax = v11402;

    // 0x181441eba: mov r11, rdi
    r11 = v11402;

    // 0x181441ed0: mov r14, r12
    r14 = v11338;

    // 0x181441ed3: xor r14, rax
    r14 = v11435;

    // 0x181441eda: mov rax, r14
    rax = v11446;

    // 0x181441ee2: mov r15, r14
    r15 = v11446;

    // 0x181441ef8: xor r12, r10
    r12 = v11479;

    // 0x181441eff: mov rax, r12
    rax = v11488;

    // 0x181441f10: mov rsi, r12
    rsi = v11488;

    // 0x181441f1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5289;

    // 0x181441f20: mov rax, qword ptr [rbp - 0x38]
    rax = v5425;

    // 0x181441f29: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5476;

    // 0x181441f2d: mov rax, qword ptr [rbp - 0xb0]
    rax = v4454;

    // 0x181441f4c: mov r13, rcx
    r13 = v11565;

    // 0x181441f83: xor r15, r14
    r15 = v11446;

    // 0x181441fc8: mov rax, r13
    rax = v11609;

    // 0x181441fd1: mov rdx, rax
    rdx = v11741;

    // 0x181441ff6: mov rsi, qword ptr [rbp - 0x240]
    rsi = v10918;

    // 0x18144202f: mov r9, r8
    r9 = v11872;

    // 0x181442032: xor r9, rax
    r9 = v11879;

    // 0x181442039: mov rax, r9
    rax = v11890;

    // 0x181442044: mov rsi, r9
    rsi = v11890;

    // 0x18144205a: mov r11, r8
    r11 = v11872;

    // 0x18144205d: xor r11, rax
    r11 = v11925;

    // 0x181442064: mov rax, r11
    rax = v11936;

    // 0x18144206c: mov r10, r11
    r10 = v11936;

    // 0x181442082: mov rdi, r8
    rdi = v11872;

    // 0x181442085: xor rdi, r14
    rdi = v11969;

    // 0x18144208c: mov rax, rdi
    rax = v11980;

    // 0x181442094: mov r12, rdi
    r12 = v11980;

    // 0x1814420aa: xor r8, rbx
    r8 = v12013;

    // 0x1814420b1: mov rax, r8
    rax = v12022;

    // 0x1814420b9: mov rdx, r8
    rdx = v12022;

    // 0x1814420c5: xor rsi, r9
    rsi = v11890;

    // 0x1814420d6: xor r10, r11
    r10 = v11936;

    // 0x181442133: mov rax, qword ptr [rbp - 0xc0]
    rax = v10883;

    // 0x181442141: mov rsi, rax
    rsi = v12185;

    // 0x181442165: mov rsi, qword ptr [rbp - 0x250]
    rsi = v9292;

    // 0x181442193: mov r8, qword ptr [rbp - 0x208]
    r8 = v9453;

    // 0x1814421c4: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v10684;

    // 0x18144221c: mov rax, qword ptr [rbp - 0x100]
    rax = v7847;

    // 0x18144222e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2807;

    // 0x18144229d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5425;

    // 0x1814422a3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4454;

    // 0x1814422c2: mov rax, rsi
    rax = v12732;

    // 0x181442311: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5616;

    // 0x1814423f8: mov r15, rsi
    r15 = v13226;

    // 0x1814423fb: xor r15, rax
    r15 = v13233;

    // 0x181442402: mov rax, r15
    rax = v13244;

    // 0x18144240f: mov rdi, r15
    rdi = v13244;

    // 0x181442425: mov r11, rsi
    r11 = v13226;

    // 0x181442428: xor r11, rax
    r11 = v13279;

    // 0x18144242f: mov rax, r11
    rax = v13290;

    // 0x181442438: mov r12, r11
    r12 = v13290;

    // 0x181442441: shr r12, cl
    r12 = v13307;

    // 0x18144244e: mov r14, rsi
    r14 = v13226;

    // 0x181442451: xor r14, rax
    r14 = v13323;

    // 0x181442458: mov rax, r14
    rax = v13334;

    // 0x181442461: mov rdx, r14
    rdx = v13334;

    // 0x181442477: xor rsi, r9
    rsi = v13367;

    // 0x18144247e: mov rax, rsi
    rax = v13376;

    // 0x181442498: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4454;

    // 0x1814424ba: mov rbx, rsi
    rbx = v13376;

    // 0x181442568: mov rdi, r13
    rdi = v13434;

    // 0x181442570: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6875;

    // 0x1814425be: mov r14, r13
    r14 = v13434;

    // 0x1814425ca: mov r15, qword ptr [rbp - 0x130]
    r15 = v6815;

    // 0x1814425ec: mov r8, r11
    r8 = v13812;

    // 0x181442605: mov r12, r8
    r12 = v13887;

    // 0x181442621: mov rax, r14
    rax = v13792;

    // 0x181442628: mov r14, qword ptr [rbp - 0x220]
    r14 = v7070;

    // 0x18144268f: mov r11, qword ptr [rbp - 0x188]
    r11 = v7309;

    // 0x1814426ce: mov rsi, r14
    rsi = v13936;

    // 0x18144278f: mov r8, r9
    r8 = v14487;

    // 0x181442792: xor r8, rax
    r8 = v14494;

    // 0x181442799: mov rax, r8
    rax = v14505;

    // 0x1814427a5: mov r10, r8
    r10 = v14505;

    // 0x1814427bb: mov rbx, r9
    rbx = v14487;

    // 0x1814427be: xor rbx, rax
    rbx = v14540;

    // 0x1814427c5: mov rax, rbx
    rax = v14551;

    // 0x1814427cd: mov r11, rbx
    r11 = v14551;

    // 0x1814427e3: mov r15, r9
    r15 = v14487;

    // 0x1814427e6: xor r15, rax
    r15 = v14584;

    // 0x1814427ed: mov rax, r15
    rax = v14595;

    // 0x1814427f5: mov r13, r15
    r13 = v14595;

    // 0x18144280b: xor r9, r14
    r9 = v14628;

    // 0x181442812: mov rax, r9
    rax = v14637;

    // 0x18144281d: mov rsi, r9
    rsi = v14637;

    // 0x181442831: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5425;

    // 0x181442835: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4454;

    // 0x181442850: xor r10, r8
    r10 = v14505;

    // 0x1814428a6: xor rsi, r9
    rsi = v14637;

    // 0x1814428fe: mov rsi, qword ptr [rbp - 0x168]
    rsi = v14090;

    // 0x181442910: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v5440;

    // 0x18144299c: mov r8, r14
    r8 = v15004;

    // 0x1814429df: mov r8, rdi
    r8 = v15272;

    // 0x181442a1c: mov rax, qword ptr [rbp - 0x30]
    rax = v6703;

    // 0x181442a61: mov r12, r8
    r12 = v15428;

    // 0x181442a64: xor r12, rsi
    r12 = v15435;

    // 0x181442a6b: mov rax, r12
    rax = v15446;

    // 0x181442a77: mov r11, r12
    r11 = v15446;

    // 0x181442a8d: mov r14, r8
    r14 = v15428;

    // 0x181442a90: xor r14, rax
    r14 = v15481;

    // 0x181442a97: mov rax, r14
    rax = v15492;

    // 0x181442a9f: mov r15, r14
    r15 = v15492;

    // 0x181442ab5: mov r9, r8
    r9 = v15428;

    // 0x181442ab8: xor r9, rax
    r9 = v15525;

    // 0x181442abf: mov rax, r9
    rax = v15536;

    // 0x181442ac7: mov r13, r9
    r13 = v15536;

    // 0x181442add: xor r8, r10
    r8 = v15569;

    // 0x181442ae4: mov rax, r8
    rax = v15578;

    // 0x181442aec: mov rdi, r8
    rdi = v15578;

    // 0x181442af8: xor r11, r12
    r11 = v15446;

    // 0x181442b20: xor r13, r9
    r13 = v15536;

    // 0x181442b44: xor rdi, r8
    rdi = v15578;

    // 0x181442b6d: mov rax, qword ptr [rbp - 0x130]
    rax = v14055;

    // 0x181442b7b: mov r8, rax
    r8 = v15743;

    // 0x181442ba8: mov r9, qword ptr [rbp - 0x188]
    r9 = v15098;

    // 0x181442bdb: mov r8, qword ptr [rbp - 0x118]
    r8 = v15208;

    // 0x181442c04: mov r10, qword ptr [rbp - 0x220]
    r10 = v15237;

    // 0x181442c11: mov r14, qword ptr [rbp - 0x248]
    r14 = v13887;

    // 0x181442c74: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2807;

    // 0x181442d5a: mov rax, qword ptr [rbp - 0x178]
    rax = v12764;

    // 0x181442d6c: mov rcx, qword ptr [rbp - 0x260]
    rcx = v4441;

    // 0x181442d75: mov rsi, rax
    rsi = v16500;

    // 0x181442d85: mov rsi, rcx
    rsi = v16498;

    // 0x181442d93: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4454;

    // 0x181442d9a: mov rdx, r15
    rdx = v16549;

    // 0x181442da1: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9110;

    // 0x181442db4: mov rcx, rax
    rcx = v16573;

    // 0x181442ded: mov rdx, r15
    rdx = v16549;

    // 0x181442df4: mov r12, qword ptr [rbp - 0x160]
    r12 = v9157;

    // 0x181442e3e: mov rdi, r15
    rdi = v16549;

    // 0x181442e45: mov r13, qword ptr [rbp - 0x200]
    r13 = v9323;

    // 0x181442e90: mov r11, r13
    r11 = v16792;

    // 0x181442eab: mov rcx, r8
    rcx = v16956;

    // 0x181442eb9: mov r10, qword ptr [rbp - 0x180]
    r10 = v9587;

    // 0x181442ed6: mov rax, qword ptr [rbp - 0xb8]
    rax = v9110;

    // 0x181442f0e: mov rax, qword ptr [rbp - 0x168]
    rax = v16573;

    // 0x181442fb3: mov rdi, r8
    rdi = v17351;

    // 0x181442fb6: xor rdi, rax
    rdi = v17358;

    // 0x181442fbd: mov rax, rdi
    rax = v17369;

    // 0x181442fc9: mov rdx, rdi
    rdx = v17369;

    // 0x181442fdf: mov r10, r8
    r10 = v17351;

    // 0x181442fe2: xor r10, rax
    r10 = v17404;

    // 0x181442fe9: mov rax, r10
    rax = v17415;

    // 0x181442ff1: mov r11, r10
    r11 = v17415;

    // 0x181443007: mov r15, r8
    r15 = v17351;

    // 0x18144300a: xor r15, r14
    r15 = v17448;

    // 0x181443011: mov rax, r15
    rax = v17459;

    // 0x181443019: mov r12, r15
    r12 = v17459;

    // 0x18144302f: xor r8, r13
    r8 = v17492;

    // 0x181443036: mov rax, r8
    rax = v17501;

    // 0x18144303e: mov rsi, r8
    rsi = v17501;

    // 0x181443050: mov r9, qword ptr [rbp - 0x38]
    r9 = v14703;

    // 0x181443073: xor r11, r10
    r11 = v17415;

    // 0x181443094: xor r12, r15
    r12 = v17459;

    // 0x1814430f8: mov rax, qword ptr [rbp - 0x30]
    rax = v6703;

    // 0x1814430fc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v16956;

    // 0x181443110: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4454;

    // 0x181443117: mov rdx, r15
    rdx = v17810;

    // 0x18144311e: mov r9, qword ptr [rbp - 0x150]
    r9 = v10526;

    // 0x18144315e: mov rsi, r15
    rsi = v17810;

    // 0x181443165: mov r14, qword ptr [rbp - 0x238]
    r14 = v10571;

    // 0x1814431ba: mov rdx, r15
    rdx = v17810;

    // 0x1814431c1: mov r11, qword ptr [rbp - 0x170]
    r11 = v10724;

    // 0x181443206: mov r8, r11
    r8 = v18055;

    // 0x181443229: mov r9, qword ptr [rbp - 0x288]
    r9 = v10961;

    // 0x181443242: mov rax, qword ptr [rbp - 0x150]
    rax = v10526;

    // 0x18144331e: mov rbx, r8
    rbx = v18596;

    // 0x181443321: xor rbx, rax
    rbx = v18603;

    // 0x181443328: mov rax, rbx
    rax = v18614;

    // 0x181443335: mov rdi, rbx
    rdi = v18614;

    // 0x18144334b: mov r15, r8
    r15 = v18596;

    // 0x18144334e: xor r15, rax
    r15 = v18649;

    // 0x181443355: mov rax, r15
    rax = v18660;

    // 0x18144335e: mov r9, r15
    r9 = v18660;

    // 0x181443374: mov r10, r8
    r10 = v18596;

    // 0x181443377: xor r10, rax
    r10 = v18693;

    // 0x18144337e: mov rax, r10
    rax = v18704;

    // 0x181443387: mov rsi, r10
    rsi = v18704;

    // 0x18144339d: xor r8, rdx
    r8 = v18737;

    // 0x1814433a4: mov rax, r8
    rax = v18746;

    // 0x1814433ad: mov r12, r8
    r12 = v18746;

    // 0x1814433d5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14703;

    // 0x1814433e4: mov r14, rcx
    r14 = v18824;

    // 0x181443440: xor r12, r8
    r12 = v18746;

    // 0x1814434b3: mov rbx, r8
    rbx = v19086;

    // 0x1814434b6: xor rbx, rax
    rbx = v19093;

    // 0x1814434bd: mov rax, rbx
    rax = v19104;

    // 0x1814434c8: mov r9, rbx
    r9 = v19104;

    // 0x1814434de: mov r14, r8
    r14 = v19086;

    // 0x1814434e1: xor r14, r11
    r14 = v19139;

    // 0x1814434e8: mov rax, r14
    rax = v19150;

    // 0x1814434f0: mov r10, r14
    r10 = v19150;

    // 0x181443506: mov r15, r8
    r15 = v19086;

    // 0x181443509: xor r15, rsi
    r15 = v19183;

    // 0x181443510: mov rax, r15
    rax = v19194;

    // 0x181443518: mov r13, r15
    r13 = v19194;

    // 0x18144352e: xor r8, rdi
    r8 = v19227;

    // 0x181443535: mov rax, r8
    rax = v19236;

    // 0x18144353d: mov rdx, r8
    rdx = v19236;

    // 0x181443549: xor r9, rbx
    r9 = v19104;

    // 0x18144355a: xor r10, r14
    r10 = v19150;

    // 0x1814435b1: mov rax, qword ptr [rbp - 0xb8]
    rax = v18176;

    // 0x1814435bf: mov rdx, rax
    rdx = v19397;

    // 0x1814435d4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v16893;

    // 0x1814435ee: mov r8, qword ptr [rbp - 0x38]
    r8 = v18847;

    // 0x18144361b: mov rsi, qword ptr [rbp - 0x238]
    rsi = v18008;

    // 0x18144368b: mov rax, qword ptr [rbp - 0xb0]
    rax = v4454;

    // 0x1814436a3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2807;

    // 0x1814436b8: mov rax, qword ptr [rbp - 0x148]
    rax = v16291;

    // 0x1814436f4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17787;

    // 0x181443703: mov rax, rdx
    rax = v19925;

    // 0x18144374b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v16956;

    // 0x181443798: mov rax, qword ptr [rbp - 0x260]
    rax = v4441;

    // 0x1814437e1: mov r9, qword ptr [rbp - 0x138]
    r9 = v5329;

    // 0x1814437e8: mov rsi, r9
    rsi = v20230;

    // 0x1814437eb: xor rsi, rax
    rsi = v20228;

    // 0x1814437f2: mov rax, rsi
    rax = v20241;

    // 0x1814437ff: mov r8, rsi
    r8 = v20241;

    // 0x181443815: mov r10, r9
    r10 = v20230;

    // 0x181443818: xor r10, rdx
    r10 = v20276;

    // 0x18144381f: mov rax, r10
    rax = v20287;

    // 0x181443828: mov r13, r10
    r13 = v20287;

    // 0x181443834: mov r11, r9
    r11 = v20230;

    // 0x181443841: xor r11, rax
    r11 = v20322;

    // 0x181443848: mov rax, r11
    rax = v20331;

    // 0x181443851: mov r14, r11
    r14 = v20331;

    // 0x18144386c: mov r12, qword ptr [rbp - 0x298]
    r12 = v5361;

    // 0x1814438a5: mov rcx, rax
    rcx = v20439;

    // 0x1814438f0: mov rdi, r9
    rdi = v20230;

    // 0x1814438f3: xor rdi, rsi
    rdi = v20526;

    // 0x1814438fa: mov rax, rdi
    rax = v20537;

    // 0x181443907: mov r8, rdi
    r8 = v20537;

    // 0x181443913: mov rax, qword ptr [rbp - 0x290]
    rax = v5344;

    // 0x18144391a: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v5388;

    // 0x181443924: xor r8, rdi
    r8 = v20537;

    // 0x181443950: mov rsi, r12
    rsi = v20398;

    // 0x181443965: sub rax, rsi
    rax = v20651;

    // 0x181443968: add rsi, r15
    rsi = v20386;

    // 0x18144396b: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v5202;

    // 0x181443972: imul rax, r10
    rax = v20670;

    // 0x181443988: mov r8, rdx
    r8 = v20692;

    // 0x1814439a3: or r8, rsi
    r8 = v20707;

    // 0x1814439b9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2822;

    // 0x1814439bd: xor rsi, rax
    rsi = v20794;

    // 0x1814439cb: mov rax, rsi
    rax = v20805;

    // 0x1814439f1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3481;

    // 0x1814439f8: mov r15, rsi
    r15 = v20860;

    // 0x1814439fb: xor r15, rax
    r15 = t93;

    // 0x1814439fe: imul r15, rax
    r15 = t94;

    // 0x181443a09: mov rax, r15
    rax = v20871;

    // 0x181443a12: shr rax, cl
    rax = t95;

    // 0x181443a15: shr r15, 0x20
    r15 = t96;

    // 0x181443a19: mov ecx, eax
    rcx = t97;

    // 0x181443a1b: shr r15, cl
    r15 = t98;

    // 0x181443a28: mov r12, rsi
    r12 = v20860;

    // 0x181443a2b: mov r9, rsi
    r9 = v20860;

    // 0x181443a2e: xor r12, rax
    r12 = t99;

    // 0x181443a31: imul r12, rax
    r12 = t100;

    // 0x181443a3c: mov rax, r12
    rax = v20929;

    // 0x181443a43: shr rax, cl
    rax = t101;

    // 0x181443a46: shr r12, 0x20
    r12 = t102;

    // 0x181443a4a: mov ecx, eax
    rcx = t103;

    // 0x181443a4c: shr r12, cl
    r12 = t104;

    // 0x181443a59: mov rbx, r9
    rbx = v20920;

    // 0x181443a5c: xor rbx, rax
    rbx = t105;

    // 0x181443a5f: imul rbx, rax
    rbx = t106;

    // 0x181443a63: mov rax, rbx
    rax = v20985;

    // 0x181443a68: shr rax, cl
    rax = t107;

    // 0x181443a6b: mov r13, rbx
    r13 = v20985;

    // 0x181443a6e: shr r13, 0x20
    r13 = t108;

    // 0x181443a72: mov ecx, eax
    rcx = t109;

    // 0x181443a74: shr r13, cl
    r13 = t110;

    // 0x181443a81: xor r9, rax
    r9 = t111;

    // 0x181443a84: imul r9, rax
    r9 = t112;

    // 0x181443a88: mov rax, r9
    rax = v21028;

    // 0x181443a8d: shr rax, cl
    rax = t113;

    // 0x181443a90: mov rdi, r9
    rdi = v21028;

    // 0x181443a93: shr rdi, 0x20
    rdi = t114;

    // 0x181443a97: mov ecx, eax
    rcx = t115;

    // 0x181443a99: shr rdi, cl
    rdi = t116;

    // 0x181443ab7: add r14, rdx
    r14 = v21080;

    // 0x181443aba: mov r8, qword ptr [rbp - 0x30]
    r8 = v20625;

    // 0x181443ac2: mov rax, qword ptr [rbp - 0x20]
    rax = v20651;

    // 0x181443ac6: sub rax, r14
    rax = v21102;

    // 0x181443ac9: imul rax, r10
    rax = v21104;

    // 0x181443ad1: add r14, rcx
    r14 = v21078;

    // 0x181443ad4: mov r11, qword ptr [rbp - 0x58]
    r11 = v2803;

    // 0x181443ad8: mov rax, r11
    rax = v21135;

    // 0x181443ae8: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2807;

    // 0x181443b0f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2878;

    // 0x181443b26: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3242;

    // 0x181443b2d: imul rsi, rdx
    rsi = v21197;

    // 0x181443b35: add rcx, rdx
    rcx = v21197;

    // 0x181443b46: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3339;

    // 0x181443b50: sub rax, rcx
    rax = v21245;

    // 0x181443b68: mov rdx, rax
    rdx = v21271;

    // 0x181443b7b: sub rax, rcx
    rax = v21286;

    // 0x181443b7e: sub rax, rdx
    rax = v21294;

    // 0x181443b91: add rsi, rcx
    rsi = v21320;

    // 0x181443b94: add rsi, rdx
    rsi = v21328;

    // 0x181443b9f: add rsi, r8
    rsi = v21336;

    // 0x181443ba6: mov rax, qword ptr [rbp - 0x150]
    rax = v20840;

    // 0x181443bd0: xor r15, qword ptr [rbp - 0x1d8]
    r15 = t117;

    // 0x181443be1: imul r15, rcx
    r15 = t118;

    // 0x181443be5: xor r12, qword ptr [rbp - 0x170]
    r12 = t119;

    // 0x181443bf6: imul r12, rcx
    r12 = t120;

    // 0x181443bfa: xor r15, r12
    r15 = t121;

    // 0x181443c07: xor rcx, r15
    rcx = t122;

    // 0x181443c0a: mov r8, rcx
    r8 = v21435;

    // 0x181443c14: xor r13, rbx
    r13 = t123;

    // 0x181443c21: imul r13, rcx
    r13 = t124;

    // 0x181443c25: xor r13, r12
    r13 = t125;

    // 0x181443c32: xor rcx, r13
    rcx = t126;

    // 0x181443c3c: xor rdi, r9
    rdi = t127;

    // 0x181443c49: imul rdi, rdx
    rdi = t128;

    // 0x181443c4d: xor rdi, r12
    rdi = t129;

    // 0x181443c5a: xor rdx, rdi
    rdx = t130;

    // 0x181443c5d: mov r10, rdx
    r10 = v21517;

    // 0x181443c74: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3242;

    // 0x181443c7b: imul rdi, r9
    rdi = v21539;

    // 0x181443c7f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2807;

    // 0x181443c89: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3313;

    // 0x181443ca3: mov r15, rax
    r15 = v21559;

    // 0x181443cad: mov rax, rcx
    rax = v21477;

    // 0x181443cb0: or rax, r8
    rax = t131;

    // 0x181443cb5: or rax, r10
    rax = t132;

    // 0x181443cb8: sete bl
    rbx = t133;

    // 0x181443cc5: mov r10, qword ptr [rbp - 0x138]
    r10 = v5329;

    // 0x181443ccc: xor r10, r8
    r10 = v21618;

    // 0x181443cd3: mov rax, r10
    rax = v21629;

    // 0x181443cd6: mov cl, byte ptr [rbp - 0x18]
    rcx = t134;

    // 0x181443cdc: mov r11, r10
    r11 = v21629;

    // 0x181443cfb: or ebx, dword ptr [rbp - 0x30]
    rbx = t135;

    // 0x181443d15: add rsi, rdi
    rsi = v21549;

    // 0x181443d2c: add rdi, rsi
    rdi = v21728;

    // 0x181443d40: mov rax, qword ptr [rbp - 0x2b0]
    rax = v3757;

    // 0x181443d47: or rax, qword ptr [rbp - 0x1f0]
    rax = t136;

    // 0x181443d58: mov r13, qword ptr [rbp - 0x90]
    r13 = v3481;

    // 0x181443d5f: sete r8b
    r8 = t137;

    // 0x181443d63: xor r13, rax
    r13 = t138;

    // 0x181443d66: imul r13, rax
    r13 = t139;

    // 0x181443d6a: mov rax, r13
    rax = v21802;

    // 0x181443d73: shr rax, cl
    rax = t140;

    // 0x181443d76: mov rdx, r13
    rdx = v21802;

    // 0x181443d79: shr rdx, 0x20
    rdx = t141;

    // 0x181443d7d: mov ecx, eax
    rcx = t142;

    // 0x181443d7f: shr rdx, cl
    rdx = t143;

    // 0x181443d93: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3879;

    // 0x181443d9a: xor rdx, rax
    rdx = t144;

    // 0x181443d9d: imul rdx, rax
    rdx = t145;

    // 0x181443da8: mov rax, rdx
    rax = v21858;

    // 0x181443dab: mov cl, byte ptr [rbp - 0x2a8]
    rcx = t146;

    // 0x181443db1: shr rax, cl
    rax = t147;

    // 0x181443db4: shr rdx, 0x20
    rdx = t148;

    // 0x181443db8: mov ecx, eax
    rcx = t149;

    // 0x181443dba: shr rdx, cl
    rdx = t150;

    // 0x181443dc4: mov rax, qword ptr [rbp - 0x20]
    rax = v21112;

    // 0x181443dd6: mov rdx, r12
    rdx = v21553;

    // 0x181443df8: or r9, r15
    r9 = v21547;

    // 0x181443e02: mov rax, qword ptr [rbp - 0x190]
    rax = v4415;

    // 0x181443e09: lea r12, [rcx + rax]
    r12 = t151;

    // 0x181443e0d: imul r9, r12
    r9 = v21987;

    // 0x181443e18: mov r15, rcx
    r15 = v21948;

    // 0x181443e1b: sub r15, r9
    r15 = t152;

    // 0x181443e26: lea rbx, [r15 + rsi]
    rbx = v22006;

    // 0x181443e3e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2822;

    // 0x181443e42: mov r9, rsi
    r9 = v22053;

    // 0x181443e45: xor r9, rax
    r9 = v22051;

    // 0x181443e53: mov rax, r9
    rax = v22064;

    // 0x181443e7b: mov r9, rsi
    r9 = v22053;

    // 0x181443e7e: xor r9, rax
    r9 = v22119;

    // 0x181443e8c: mov rax, r9
    rax = v22130;

    // 0x181443eb9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v21348;

    // 0x181443ebd: mov r8, qword ptr [rax + rdx]
    r8 = v4811;

    // 0x181443ec1: mov r11, qword ptr [rbp - 0x268]
    r11 = v3864;

    // 0x181443ec8: and r11d, ecx
    r11 = 0x0;

    // 0x181443ecb: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v21829;

    // 0x181443ed2: xor rcx, r13
    rcx = t153;

    // 0x181443edf: imul rcx, rdx
    rcx = t154;

    // 0x181443ee3: xor rcx, qword ptr [rbp - 0x2f0]
    rcx = t155;

    // 0x181443ef1: sub rcx, rdi
    rcx = t156;

    // 0x181443ef4: sub rcx, r10
    rcx = v22240;

    // 0x181443f01: add rdx, rcx
    rdx = t157;

    // 0x181443f04: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v21894;

    // 0x181443f0b: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t158;

    // 0x181443f1c: imul rcx, rsi
    rcx = t159;

    // 0x181443f20: xor rcx, qword ptr [rbp - 0x2c8]
    rcx = t160;

    // 0x181443f36: add rax, rdi
    rax = v21758;

    // 0x181443f39: sub rcx, rdi
    rcx = t161;

    // 0x181443f3c: sub rcx, r10
    rcx = v22313;

    // 0x181443f3f: sub rcx, rdx
    rcx = v22321;

    // 0x181443f4f: mov r13, qword ptr [rbp - 0x230]
    r13 = v4271;

    // 0x181443f5a: sub rcx, rdx
    rcx = v22329;

    // 0x181443f67: add r14, rcx
    r14 = t162;

    // 0x181443f71: add rax, rdx
    rax = v22371;

    // 0x181443f74: mov r9, qword ptr [rbp - 0x310]
    r9 = v4232;

    // 0x181443f8c: add rax, r14
    rax = v22395;

    // 0x181443fa0: imul rdx, qword ptr [rbp - 0x190]
    rdx = t163;

    // 0x181443fb9: mov rcx, rax
    rcx = v22430;

    // 0x181443fc0: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v21692;

    // 0x181443fcb: mov rax, qword ptr [rbp - 0x1f0]
    rax = v21989;

    // 0x181443fd2: sub r12, rax
    r12 = t164;

    // 0x181443fd5: sub r12, rbx
    r12 = v22459;

    // 0x181443fd8: add rdx, r15
    rdx = t165;

    // 0x181443fdb: sub rdx, rbx
    rdx = v22475;

    // 0x181443fe8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3481;

    // 0x181443fef: imul r14, rdi
    r14 = t166;

    // 0x181443ff3: add r14, r15
    r14 = t167;

    // 0x181443ff6: add r15, rdi
    r15 = t168;

    // 0x181443ff9: sub r15, rbx
    r15 = v22507;

    // 0x181443ffc: sub r14, rbx
    r14 = v22499;

    // 0x181443fff: add rax, rcx
    rax = t169;

    // 0x181444002: add rax, rbx
    rax = v22531;

    // 0x181444005: mov rsi, qword ptr [rbp - 0x88]
    rsi = v21671;

    // 0x18144400c: imul r12, rsi
    r12 = 0x0;

    // 0x181444010: sub rdx, r12
    rdx = v22483;

    // 0x181444013: sub r15, r12
    r15 = v22515;

    // 0x181444016: sub r14, r12
    r14 = v22523;

    // 0x181444019: add rax, r12
    rax = v22539;

    // 0x181444020: sub r15, rdx
    r15 = v22561;

    // 0x181444023: sub r14, rdx
    r14 = v22569;

    // 0x181444026: add rax, rdx
    rax = v22577;

    // 0x181444029: mov rcx, r13
    rcx = v22347;

    // 0x18144402c: imul r15, r13
    r15 = 0x0;

    // 0x181444030: sub r14, r15
    r14 = v22597;

    // 0x181444033: add rax, r15
    rax = v22605;

    // 0x18144403a: add rax, r14
    rax = v22627;

    // 0x181444044: mov r14, qword ptr [rbp - 0x2c0]
    r14 = v4469;

    // 0x18144404f: sub r14, r8
    r14 = t170;

    // 0x181444052: mov r13, qword ptr [rbp - 0xc8]
    r13 = v21967;

    // 0x181444059: mov rdx, r13
    rdx = v22679;

    // 0x18144405c: imul rdx, r14
    rdx = v22671;

    // 0x181444060: lea rbx, [rdx + r8]
    rbx = t171;

    // 0x181444064: mov rax, qword ptr [rbp - 0x270]
    rax = v22033;

    // 0x18144406b: sub rax, rbx
    rax = t172;

    // 0x181444072: add rbx, rax
    rbx = v22687;

    // 0x181444075: add rax, rdx
    rax = v22683;

    // 0x181444078: sub r14, rax
    r14 = t173;

    // 0x18144407b: mov r8, r11
    r8 = v22200;

    // 0x18144407e: mov rdx, r11
    rdx = v22200;

    // 0x181444081: or rdx, rsi
    rdx = v22547;

    // 0x181444088: add r14, rbx
    r14 = v22703;

    // 0x1803bd89d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1803bd8a2;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t174;
    *(uint8_t*)0x7fff001fee4e = t175;
    *(uint8_t*)0x7fff001fee4d = t176;
    *(uint8_t*)0x7fff001fee4c = t177;
    *(uint8_t*)0x7fff001fee4b = t178;
    *(uint8_t*)0x7fff001fee4a = t179;
    *(uint8_t*)0x7fff001fee49 = t180;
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
    *(uint8_t*)0x7fff001fee7f = t181;
    *(uint8_t*)0x7fff001fee7e = t182;
    *(uint8_t*)0x7fff001fee7d = t183;
    *(uint8_t*)0x7fff001fee7c = t184;
    *(uint8_t*)0x7fff001fee7b = t185;
    *(uint8_t*)0x7fff001fee7a = t186;
    *(uint8_t*)0x7fff001fee79 = t187;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001feebf = t195;
    *(uint8_t*)0x7fff001feebe = t196;
    *(uint8_t*)0x7fff001feebd = t197;
    *(uint8_t*)0x7fff001feebc = t198;
    *(uint8_t*)0x7fff001feebb = t199;
    *(uint8_t*)0x7fff001feeba = t200;
    *(uint8_t*)0x7fff001feeb9 = t201;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t202;
    *(uint8_t*)0x7fff001feec6 = t203;
    *(uint8_t*)0x7fff001feec5 = t204;
    *(uint8_t*)0x7fff001feec4 = t205;
    *(uint8_t*)0x7fff001feec3 = t206;
    *(uint8_t*)0x7fff001feec2 = t207;
    *(uint8_t*)0x7fff001feec1 = t208;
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
    *(uint8_t*)0x7fff001feee7 = t209;
    *(uint8_t*)0x7fff001feee6 = t210;
    *(uint8_t*)0x7fff001feee5 = t211;
    *(uint8_t*)0x7fff001feee4 = t212;
    *(uint8_t*)0x7fff001feee3 = t213;
    *(uint8_t*)0x7fff001feee2 = t214;
    *(uint8_t*)0x7fff001feee1 = t215;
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
    *(uint8_t*)0x7fff001feeff = t216;
    *(uint8_t*)0x7fff001feefe = t217;
    *(uint8_t*)0x7fff001feefd = t218;
    *(uint8_t*)0x7fff001feefc = t219;
    *(uint8_t*)0x7fff001feefb = t220;
    *(uint8_t*)0x7fff001feefa = t221;
    *(uint8_t*)0x7fff001feef9 = t222;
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
    *(uint8_t*)0x7fff001fef0f = t223;
    *(uint8_t*)0x7fff001fef0e = t224;
    *(uint8_t*)0x7fff001fef0d = t225;
    *(uint8_t*)0x7fff001fef0c = t226;
    *(uint8_t*)0x7fff001fef0b = t227;
    *(uint8_t*)0x7fff001fef0a = t228;
    *(uint8_t*)0x7fff001fef09 = t229;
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
    *(uint8_t*)0x7fff001fef37 = t230;
    *(uint8_t*)0x7fff001fef36 = t231;
    *(uint8_t*)0x7fff001fef35 = t232;
    *(uint8_t*)0x7fff001fef34 = t233;
    *(uint8_t*)0x7fff001fef33 = t234;
    *(uint8_t*)0x7fff001fef32 = t235;
    *(uint8_t*)0x7fff001fef31 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef7f = t244;
    *(uint8_t*)0x7fff001fef7e = t245;
    *(uint8_t*)0x7fff001fef7d = t246;
    *(uint8_t*)0x7fff001fef7c = t247;
    *(uint8_t*)0x7fff001fef7b = t248;
    *(uint8_t*)0x7fff001fef7a = t249;
    *(uint8_t*)0x7fff001fef79 = t250;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t251;
    *(uint8_t*)0x7fff001fefbe = t252;
    *(uint8_t*)0x7fff001fefbd = t253;
    *(uint8_t*)0x7fff001fefbc = t254;
    *(uint8_t*)0x7fff001fefbb = t255;
    *(uint8_t*)0x7fff001fefba = t256;
    *(uint8_t*)0x7fff001fefb9 = t257;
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

    // 0x1803bd8ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f974bc: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x43;
    *(uint8_t*)0x7fff001fee46 = 0xe9;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xe9;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f974cd: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x4d;
    *(uint8_t*)0x7fff001fefde = 0x3;
    *(uint8_t*)0x7fff001fefdd = 0x8a;
    *(uint8_t*)0x7fff001fefdc = 0x9f;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0xcc;
    *(uint8_t*)0x7fff001fefd9 = 0x27;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18144053c: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181440547: mov qword ptr [rbp - 0x320], r12
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x7f;
    *(uint8_t*)0x7fff001feb14 = 0xff;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x1f;
    *(uint8_t*)0x7fff001feb11 = 0xee;
    *(uint64_t*)0x7fff001feb10 = v2673;

    // 0x1814405b3: mov qword ptr [rbp - 0x1b8], rbx
    *(uint64_t*)0x7fff001fec78 = v2878;

    // 0x181440613: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2996;

    // 0x18144062a: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x18144065e: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v2969;

    // 0x181440677: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3117;

    // 0x1814406c6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814406cc: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3225;

    // 0x1814406dd: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3242;

    // 0x1814406f8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb944ae6b49b854b;

    // 0x1814406ff: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3283;

    // 0x181440712: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb944ae6b49b854c;

    // 0x181440718: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3313;

    // 0x181440726: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2803;

    // 0x18144072d: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v3339;

    // 0x181440747: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3394;

    // 0x181440757: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa35921d6b5a63dd7;

    // 0x18144075d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3430;

    // 0x18144076d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6a57f1972389d3b0;

    // 0x181440773: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3460;

    // 0x1814407a2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x4d;
    *(uint8_t*)0x7fff001fed5e = 0x3;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0x9f;
    *(uint8_t*)0x7fff001fed5b = 0xdf;
    *(uint8_t*)0x7fff001fed5a = 0xcc;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x1814407be: mov ecx, eax
    *(bytes<0>*)<sym> = t258;

    // 0x1814407ed: mov ecx, eax
    *(bytes<0>*)<sym> = t259;

    // 0x18144080c: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t260;
    *(uint8_t*)0x7fff001fec46 = t261;
    *(uint8_t*)0x7fff001fec45 = t262;
    *(uint8_t*)0x7fff001fec44 = t263;
    *(uint8_t*)0x7fff001fec43 = t264;
    *(uint8_t*)0x7fff001fec42 = t265;
    *(uint8_t*)0x7fff001fec41 = t266;
    *(uint64_t*)0x7fff001fec40 = v3637;

    // 0x181440824: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t267;
    *(uint8_t*)0x7fff001feda6 = t268;
    *(uint8_t*)0x7fff001feda5 = t269;
    *(uint8_t*)0x7fff001feda4 = t270;
    *(uint8_t*)0x7fff001feda3 = t271;
    *(uint8_t*)0x7fff001feda2 = t272;
    *(uint8_t*)0x7fff001feda1 = t273;
    *(uint64_t*)0x7fff001feda0 = v3481;

    // 0x181440847: mov ecx, eax
    *(bytes<0>*)<sym> = t274;

    // 0x181440859: mov qword ptr [rbp - 0x2f0], r11
    *(uint8_t*)0x7fff001feb47 = t275;
    *(uint8_t*)0x7fff001feb46 = t276;
    *(uint8_t*)0x7fff001feb45 = t277;
    *(uint8_t*)0x7fff001feb44 = t278;
    *(uint8_t*)0x7fff001feb43 = t279;
    *(uint8_t*)0x7fff001feb42 = t280;
    *(uint8_t*)0x7fff001feb41 = t281;
    *(uint64_t*)0x7fff001feb40 = v3587;

    // 0x181440870: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t282;
    *(uint8_t*)0x7fff001feb86 = t283;
    *(uint8_t*)0x7fff001feb85 = t284;
    *(uint8_t*)0x7fff001feb84 = t285;
    *(uint8_t*)0x7fff001feb83 = t286;
    *(uint8_t*)0x7fff001feb82 = t287;
    *(uint8_t*)0x7fff001feb81 = t288;
    *(uint64_t*)0x7fff001feb80 = v3757;

    // 0x18144089e: mov ecx, eax
    *(bytes<0>*)<sym> = t289;

    // 0x1814408bc: cmp r11, rax
    *(bytes<0>*)<sym> = t290;

    // 0x1814408c2: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3864;

    // 0x181440900: mov ecx, eax
    *(bytes<0>*)<sym> = t291;

    // 0x181440928: mov ecx, eax
    *(bytes<0>*)<sym> = t292;

    // 0x181440941: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v3879;

    // 0x181440971: mov ecx, eax
    *(bytes<0>*)<sym> = t300;

    // 0x18144098d: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = t301;
    *(uint8_t*)0x7fff001feb6e = t302;
    *(uint8_t*)0x7fff001feb6d = t303;
    *(uint8_t*)0x7fff001feb6c = t304;
    *(uint8_t*)0x7fff001feb6b = t305;
    *(uint8_t*)0x7fff001feb6a = t306;
    *(uint8_t*)0x7fff001feb69 = t307;
    *(uint64_t*)0x7fff001feb68 = v3995;

    // 0x1814409dd: mov ecx, eax
    *(bytes<0>*)<sym> = t308;

    // 0x1814409f9: cmp r15, rax
    *(bytes<0>*)<sym> = t309;

    // 0x181440a0a: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v4232;

    // 0x181440a1e: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4271;

    // 0x181440a28: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4284;

    // 0x181440a77: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v4343;

    // 0x181440a86: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v4358;

    // 0x181440aa6: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x54;
    *(uint8_t*)0x7fff001fea56 = 0x43;
    *(uint8_t*)0x7fff001fea55 = 0x56;
    *(uint8_t*)0x7fff001fea54 = 0x67;
    *(uint8_t*)0x7fff001fea53 = 0x5c;
    *(uint8_t*)0x7fff001fea52 = 0x6e;
    *(uint8_t*)0x7fff001fea51 = 0x61;
    *(uint64_t*)0x7fff001fea50 = v4381;

    // 0x181440ab7: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x43;
    *(uint8_t*)0x7fff001feaa6 = 0xe9;
    *(uint8_t*)0x7fff001feaa5 = 0x69;
    *(uint8_t*)0x7fff001feaa4 = 0x33;
    *(uint8_t*)0x7fff001feaa3 = 0x7d;
    *(uint8_t*)0x7fff001feaa2 = 0xd9;
    *(uint8_t*)0x7fff001feaa1 = 0xe9;
    *(uint64_t*)0x7fff001feaa0 = v4402;

    // 0x181440ac2: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t310;
    *(uint8_t*)0x7fff001feca6 = t311;
    *(uint8_t*)0x7fff001feca5 = t312;
    *(uint8_t*)0x7fff001feca4 = t313;
    *(uint8_t*)0x7fff001feca3 = t314;
    *(uint8_t*)0x7fff001feca2 = t315;
    *(uint8_t*)0x7fff001feca1 = t316;
    *(uint64_t*)0x7fff001feca0 = v4415;

    // 0x181440acd: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4428;

    // 0x181440ad8: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4441;

    // 0x181440ae3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4454;

    // 0x181440af2: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t317;
    *(uint8_t*)0x7fff001feb76 = t318;
    *(uint8_t*)0x7fff001feb75 = t319;
    *(uint8_t*)0x7fff001feb74 = t320;
    *(uint8_t*)0x7fff001feb73 = t321;
    *(uint8_t*)0x7fff001feb72 = t322;
    *(uint8_t*)0x7fff001feb71 = t323;
    *(uint64_t*)0x7fff001feb70 = v4469;

    // 0x181440b00: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t324;
    *(uint8_t*)0x7fff001feb5e = t325;
    *(uint8_t*)0x7fff001feb5d = t326;
    *(uint8_t*)0x7fff001feb5c = t327;
    *(uint8_t*)0x7fff001feb5b = t328;
    *(uint8_t*)0x7fff001feb5a = t329;
    *(uint8_t*)0x7fff001feb59 = t330;
    *(uint64_t*)0x7fff001feb58 = v4482;

    // 0x181440b0e: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = t331;
    *(uint8_t*)0x7fff001fea7e = t332;
    *(uint8_t*)0x7fff001fea7d = t333;
    *(uint8_t*)0x7fff001fea7c = t334;
    *(uint8_t*)0x7fff001fea7b = t335;
    *(uint8_t*)0x7fff001fea7a = t336;
    *(uint8_t*)0x7fff001fea79 = t337;
    *(uint64_t*)0x7fff001fea78 = v4495;

    // 0x181440b1c: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = t338;
    *(uint8_t*)0x7fff001feb66 = t339;
    *(uint8_t*)0x7fff001feb65 = t340;
    *(uint8_t*)0x7fff001feb64 = t341;
    *(uint8_t*)0x7fff001feb63 = t342;
    *(uint8_t*)0x7fff001feb62 = t343;
    *(uint8_t*)0x7fff001feb61 = t344;
    *(uint64_t*)0x7fff001feb60 = v4508;

    // 0x181440b2a: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t345;
    *(uint8_t*)0x7fff001feb56 = t346;
    *(uint8_t*)0x7fff001feb55 = t347;
    *(uint8_t*)0x7fff001feb54 = t348;
    *(uint8_t*)0x7fff001feb53 = t349;
    *(uint8_t*)0x7fff001feb52 = t350;
    *(uint8_t*)0x7fff001feb51 = t351;
    *(uint64_t*)0x7fff001feb50 = v4521;

    // 0x181440b38: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t352;
    *(uint8_t*)0x7fff001feb2e = t353;
    *(uint8_t*)0x7fff001feb2d = t354;
    *(uint8_t*)0x7fff001feb2c = t355;
    *(uint8_t*)0x7fff001feb2b = t356;
    *(uint8_t*)0x7fff001feb2a = t357;
    *(uint8_t*)0x7fff001feb29 = t358;
    *(uint64_t*)0x7fff001feb28 = v4534;

    // 0x181440b46: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v4547;

    // 0x181440b54: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v4560;

    // 0x181440bcb: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x16;
    *(uint8_t*)0x7fff001feb36 = 0x51;
    *(uint8_t*)0x7fff001feb35 = 0xab;
    *(uint8_t*)0x7fff001feb34 = 0xf5;
    *(uint8_t*)0x7fff001feb33 = 0xf;
    *(uint8_t*)0x7fff001feb32 = 0xc;
    *(uint8_t*)0x7fff001feb31 = 0xbc;
    *(uint64_t*)0x7fff001feb30 = v4677;

    // 0x181440be9: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fea40 = v4697;

    // 0x181440bf0: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4697;

    // 0x181440c50: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fea40 = v4811;

    // 0x181440c93: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fea40 = v4718;

    // 0x181440cd6: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint8_t*)0x7fff001fea48 = 0x0;
    *(uint128_t*)0x7fff001fea40 = 0x0;

    // 0x181440d1c: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v4811;

    // 0x181440d4b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa35921d6b5a63dd8;

    // 0x181440d55: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5122;

    // 0x181440d9e: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v5202;

    // 0x181440ddb: mov qword ptr [rbp - 0x2a0], rcx
    *(uint64_t*)0x7fff001feb90 = v5235;

    // 0x181440e09: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5304;

    // 0x181440e20: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5329;

    // 0x181440e2b: mov qword ptr [rbp - 0x290], rsi
    *(uint64_t*)0x7fff001feba0 = v5344;

    // 0x181440e3f: mov qword ptr [rbp - 0x298], rsi
    *(uint64_t*)0x7fff001feb98 = v5361;

    // 0x181440e4c: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v5388;

    // 0x181440e66: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5425;

    // 0x181440e6d: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5440;

    // 0x181440e92: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440e9d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440eb8: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5560;

    // 0x181440ecd: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5476;

    // 0x181440ed9: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v5616;

    // 0x181440eed: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440ef7: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440f05: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440f12: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440f3a: mov qword ptr [rbp - 0x158], r14
    *(uint64_t*)0x7fff001fecd8 = v5777;

    // 0x181440f52: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x181440f6d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5842;

    // 0x181440faa: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fbb: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fc5: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fe0: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181440fe6: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181441001: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18144100e: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441014: mov byte ptr [rbp - 0x21], r8b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x181441020: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144102e: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181441034: mov dword ptr [rbp - 0x374], ecx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint32_t*)0x7fff001feabc = 0x0;

    // 0x18144103d: mov dword ptr [rbp - 0x370], esi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x181441056: mov dword ptr [rbp - 0x378], eax
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint32_t*)0x7fff001feab8 = 0x0;

    // 0x1814411a3: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1814411bf: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814411c7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6703;

    // 0x181441209: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6815;

    // 0x181441213: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5289;

    // 0x181441231: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6875;

    // 0x18144124c: mov dword ptr [rbp - 0x100], edi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x181441258: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441266: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6957;

    // 0x181441275: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144128c: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v7022;

    // 0x1814412aa: mov qword ptr [rbp - 0x220], rax
    *(uint64_t*)0x7fff001fec10 = v7070;

    // 0x1814412c2: cmp r10b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814412cb: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814412d9: cmp sil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814412e5: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441300: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v7216;

    // 0x181441314: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7237;

    // 0x181441345: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v7309;

    // 0x18144135c: cmp r14b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144136f: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441378: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144139a: mov byte ptr [rbp - 0x75], r9b
    *(uint8_t*)0x7fff001fedbb = 0x0;

    // 0x1814413a3: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814413b3: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814413bd: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814413c0: mov byte ptr [rbp - 0x74], r8b
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x1814413cc: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814413da: cmp al, r8b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1814413e1: mov dword ptr [rbp - 0x368], eax
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0x0;

    // 0x1814413eb: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x0;

    // 0x1814413fb: mov dword ptr [rbp - 0x364], edx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x1814414c2: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v7847;

    // 0x181441567: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7865;

    // 0x18144158c: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8089;

    // 0x1814415f4: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8208;

    // 0x181441606: mov byte ptr [rbp - 0x72], r9b
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x181441649: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181441654: cmp dil, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x18144167c: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0xdfcc2772;

    // 0x18144169a: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181441758: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x181441769: mov byte ptr [rbp - 0x76], dl
    *(uint8_t*)0x7fff001fedba = 0x67;

    // 0x18144185c: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181441877: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9110;

    // 0x181441896: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9157;

    // 0x1814418bc: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814418c2: mov byte ptr [rbp - 0x77], r10b
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x1814418c6: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814418dc: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v9262;

    // 0x1814418f7: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9292;

    // 0x18144190c: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v9323;

    // 0x181441924: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144192e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144193f: cmp r12b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144194a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144195a: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v9453;

    // 0x181441983: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9518;

    // 0x1814419af: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9587;

    // 0x1814419c6: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419d8: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419e2: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814419fe: mov byte ptr [rbp - 0x73], sil
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x181441a02: cmp sil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181441a0a: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a15: mov qword ptr [rbp - 0x318], r11
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v9749;

    // 0x181441a27: mov byte ptr [rbp - 0x71], al
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x181441a35: cmp sil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a3d: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a49: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a54: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441a65: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x181441a79: mov dword ptr [rbp - 0x360], eax
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x181441bd1: mov qword ptr [rbp - 0x380], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v10148;

    // 0x181441bf1: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181441c28: mov dword ptr [rbp - 0xe8], r14d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181441c4e: mov dword ptr [rbp - 0x248], ecx
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x181441c66: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10526;

    // 0x181441c84: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v10571;

    // 0x181441ca3: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441cb0: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441cce: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10684;

    // 0x181441ce6: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v10724;

    // 0x181441d08: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d12: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d23: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d2e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441d47: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v10883;

    // 0x181441d5b: mov qword ptr [rbp - 0x240], r13
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10918;

    // 0x181441d7b: mov qword ptr [rbp - 0x288], rdi
    *(uint64_t*)0x7fff001feba8 = v10961;

    // 0x181441da5: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441db8: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441dc2: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441dda: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441ded: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441df4: mov dword ptr [rbp - 0x354], r10d
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x181441e04: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441e1b: cmp r11b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181441e2c: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441e36: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181441e3c: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v11266;

    // 0x181441e57: mov dword ptr [rbp - 0x358], eax
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x181441fd4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11741;

    // 0x181441fed: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x181442013: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x181442144: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12185;

    // 0x18144219e: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12305;

    // 0x1814421f6: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1814421ff: test r12b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x18144220e: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442227: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12522;

    // 0x18144223a: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x67;

    // 0x1814422bb: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v12764;

    // 0x1814422c9: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v12784;

    // 0x18144230e: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144231c: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v12903;

    // 0x181442332: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144233d: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442351: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12964;

    // 0x18144235c: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181442363: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442368: mov byte ptr [rbp - 0x6f], bl
    *(uint8_t*)0x7fff001fedc1 = 0x0;

    // 0x181442377: mov byte ptr [rbp - 0x70], dl
    *(uint8_t*)0x7fff001fedc0 = 0x0;

    // 0x18144237a: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442387: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144239e: cmp r11b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814423b0: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814423b7: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814423bd: mov dword ptr [rbp - 0x34c], eax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x1814423d5: mov dword ptr [rbp - 0x350], eax
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x181442547: mov dword ptr [rbp - 0x50], r8d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1814425d8: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814425e6: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442608: mov qword ptr [rbp - 0x248], r8
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13887;

    // 0x181442635: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144263f: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144264d: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442658: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442670: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v14055;

    // 0x181442684: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v14090;

    // 0x1814426b7: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426c7: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426d4: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814426ef: mov dword ptr [rbp - 0x340], r11d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1814426f9: mov byte ptr [rbp - 0x6d], bl
    *(uint8_t*)0x7fff001fedc3 = 0x0;

    // 0x1814426fc: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144270f: mov byte ptr [rbp - 0x6e], dl
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x181442712: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x181442723: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442729: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442734: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442740: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442752: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x181442769: mov dword ptr [rbp - 0x348], eax
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x18144283f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v14703;

    // 0x1814428ce: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14721;

    // 0x18144292e: cmp byte ptr [rbp - 0x118], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442940: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144296b: mov byte ptr [rbp - 0x22], r10b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x181442979: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v15098;

    // 0x181442980: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144298a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442996: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814429a5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814429ba: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v15208;

    // 0x1814429cc: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15237;

    // 0x1814429e2: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15272;

    // 0x1814429f3: mov byte ptr [rbp - 0x6c], dil
    *(uint8_t*)0x7fff001fedc4 = 0x89;

    // 0x181442a05: mov qword ptr [rbp - 0x3a8], r9
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0xdf;
    *(uint8_t*)0x7fff001fea8a = 0xcc;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v15325;

    // 0x181442a31: mov byte ptr [rbp - 0x6b], al
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x181442a3f: mov dword ptr [rbp - 0x33c], eax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x181442b7e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v15743;

    // 0x181442be5: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15865;

    // 0x181442c45: cmp al, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x181442c4e: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x181442c5d: cmp r8b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442c71: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x181442cf7: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16291;

    // 0x181442d38: mov byte ptr [rbp - 0x69], al
    *(uint8_t*)0x7fff001fedc7 = 0x0;

    // 0x181442d49: mov byte ptr [rbp - 0x6a], r9b
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x181442d54: mov byte ptr [rbp - 0x68], al
    *(uint8_t*)0x7fff001fedc8 = 0x0;

    // 0x181442d8d: mov dword ptr [rbp - 0x338], edx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x181442db7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16573;

    // 0x181442dc5: mov dword ptr [rbp - 0x334], ebx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x181442dce: mov dword ptr [rbp - 0x330], r8d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x181442dd9: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v16624;

    // 0x181442e09: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e16: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e33: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x181442e52: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e5c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e68: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e74: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442e85: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v16893;

    // 0x181442e95: mov byte ptr [rbp - 0x67], al
    *(uint8_t*)0x7fff001fedc9 = 0x0;

    // 0x181442e9b: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181442eae: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16956;

    // 0x181442ee3: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442ef4: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442efe: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f1b: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f35: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x181442f42: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f4f: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181442f60: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x181442f66: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v17260;

    // 0x181442f70: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x181442f7c: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1814430d7: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v17550;

    // 0x1814430e2: mov byte ptr [rbp - 0x65], al
    *(uint8_t*)0x7fff001fedcb = 0x0;

    // 0x18144310a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17787;

    // 0x181443142: mov byte ptr [rbp - 0x66], al
    *(uint8_t*)0x7fff001fedca = 0x0;

    // 0x181443147: mov dword ptr [rbp - 0x32c], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x18144317a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443186: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431a1: mov qword ptr [rbp - 0x238], r10
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v18008;

    // 0x1814431cd: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431d7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431e4: cmp r13b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814431f1: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144320f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v18176;

    // 0x18144324f: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144325f: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443268: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443286: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181443296: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144329c: mov dword ptr [rbp - 0x194], esi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1814432a9: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432b6: cmp dl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1814432bc: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v18475;

    // 0x1814432cc: cmp cl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432d6: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814432dc: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v18524;

    // 0x1814432f8: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18144346a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18847;

    // 0x181443497: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1814435c2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xdf;
    *(uint8_t*)0x7fff001fed7a = 0xcc;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19397;

    // 0x1814435df: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19436;

    // 0x181443666: cmp cl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x181443678: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18144367f: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x18144369c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19746;

    // 0x1814437c0: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814437cd: cmp eax, dword ptr [rbp - 0x334]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814438a8: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x40;
    *(uint8_t*)0x7fff001feb9e = 0xb;
    *(uint8_t*)0x7fff001feb9d = 0x7b;
    *(uint8_t*)0x7fff001feb9c = 0x32;
    *(uint8_t*)0x7fff001feb9b = 0xe7;
    *(uint8_t*)0x7fff001feb9a = 0x55;
    *(uint8_t*)0x7fff001feb99 = 0xda;
    *(uint64_t*)0x7fff001feb98 = v20439;

    // 0x1814438c3: mov qword ptr [rbp - 0x1d0], r13
    *(uint64_t*)0x7fff001fec60 = v20426;

    // 0x1814438d7: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0xf3;
    *(uint8_t*)0x7fff001feb96 = 0xc6;
    *(uint8_t*)0x7fff001feb95 = 0xcf;
    *(uint8_t*)0x7fff001feb94 = 0xf4;
    *(uint8_t*)0x7fff001feb93 = 0x23;
    *(uint8_t*)0x7fff001feb92 = 0xa;
    *(uint8_t*)0x7fff001feb91 = 0xed;
    *(uint64_t*)0x7fff001feb90 = v20492;

    // 0x181443921: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint8_t*)0x7fff001fea30 = 0x0;
    *(uint32_t*)0x7fff001fea30 = 0x0;

    // 0x18144393b: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x5;
    *(uint8_t*)0x7fff001feba6 = 0x7;
    *(uint8_t*)0x7fff001feba5 = 0x18;
    *(uint8_t*)0x7fff001feba4 = 0x8c;
    *(uint8_t*)0x7fff001feba3 = 0xc8;
    *(uint8_t*)0x7fff001feba2 = 0xc2;
    *(uint8_t*)0x7fff001feba1 = 0x6;
    *(uint64_t*)0x7fff001feba0 = v20603;

    // 0x18144394c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v20625;

    // 0x181443961: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v20651;

    // 0x181443994: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1814439aa: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814439c4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v20805;

    // 0x1814439e0: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v20840;

    // 0x181443a02: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = t359;
    *(uint8_t*)0x7fff001fec5e = t360;
    *(uint8_t*)0x7fff001fec5d = t361;
    *(uint8_t*)0x7fff001fec5c = t362;
    *(uint8_t*)0x7fff001fec5b = t363;
    *(uint8_t*)0x7fff001fec5a = t364;
    *(uint8_t*)0x7fff001fec59 = t365;
    *(uint64_t*)0x7fff001fec58 = v20871;

    // 0x181443a19: mov ecx, eax
    *(bytes<0>*)<sym> = t366;

    // 0x181443a35: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t367;
    *(uint8_t*)0x7fff001fecc6 = t368;
    *(uint8_t*)0x7fff001fecc5 = t369;
    *(uint8_t*)0x7fff001fecc4 = t370;
    *(uint8_t*)0x7fff001fecc3 = t371;
    *(uint8_t*)0x7fff001fecc2 = t372;
    *(uint8_t*)0x7fff001fecc1 = t373;
    *(uint64_t*)0x7fff001fecc0 = v20929;

    // 0x181443a4a: mov ecx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x181443a72: mov ecx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x181443a97: mov ecx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x181443acd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v21112;

    // 0x181443ba2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21348;

    // 0x181443bc9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xd5;
    *(uint8_t*)0x7fff001fece6 = 0x4a;
    *(uint8_t*)0x7fff001fece5 = 0x93;
    *(uint8_t*)0x7fff001fece4 = 0xe5;
    *(uint8_t*)0x7fff001fece3 = 0x46;
    *(uint8_t*)0x7fff001fece2 = 0x9d;
    *(uint8_t*)0x7fff001fece1 = 0xab;
    *(uint64_t*)0x7fff001fece0 = v21382;

    // 0x181443c0d: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t377;
    *(uint8_t*)0x7fff001fecc6 = t378;
    *(uint8_t*)0x7fff001fecc5 = t379;
    *(uint8_t*)0x7fff001fecc4 = t380;
    *(uint8_t*)0x7fff001fecc3 = t381;
    *(uint8_t*)0x7fff001fecc2 = t382;
    *(uint8_t*)0x7fff001fecc1 = t383;
    *(uint64_t*)0x7fff001fecc0 = v21435;

    // 0x181443c35: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t384;
    *(uint8_t*)0x7fff001fec5e = t385;
    *(uint8_t*)0x7fff001fec5d = t386;
    *(uint8_t*)0x7fff001fec5c = t387;
    *(uint8_t*)0x7fff001fec5b = t388;
    *(uint8_t*)0x7fff001fec5a = t389;
    *(uint8_t*)0x7fff001fec59 = t390;
    *(uint64_t*)0x7fff001fec58 = v21477;

    // 0x181443c60: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = t391;
    *(uint8_t*)0x7fff001febae = t392;
    *(uint8_t*)0x7fff001febad = t393;
    *(uint8_t*)0x7fff001febac = t394;
    *(uint8_t*)0x7fff001febab = t395;
    *(uint8_t*)0x7fff001febaa = t396;
    *(uint8_t*)0x7fff001feba9 = t397;
    *(uint64_t*)0x7fff001feba8 = v21517;

    // 0x181443ca6: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21559;

    // 0x181443cf4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21671;

    // 0x181443cfb: or ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t398;

    // 0x181443d00: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21692;

    // 0x181443d7d: mov ecx, eax
    *(bytes<0>*)<sym> = t399;

    // 0x181443d82: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t400;
    *(uint8_t*)0x7fff001fec86 = t401;
    *(uint8_t*)0x7fff001fec85 = t402;
    *(uint8_t*)0x7fff001fec84 = t403;
    *(uint8_t*)0x7fff001fec83 = t404;
    *(uint8_t*)0x7fff001fec82 = t405;
    *(uint8_t*)0x7fff001fec81 = t406;
    *(uint64_t*)0x7fff001fec80 = v21829;

    // 0x181443da1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v21858;

    // 0x181443db8: mov ecx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x181443dbd: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t415;
    *(uint8_t*)0x7fff001fec3e = t416;
    *(uint8_t*)0x7fff001fec3d = t417;
    *(uint8_t*)0x7fff001fec3c = t418;
    *(uint8_t*)0x7fff001fec3b = t419;
    *(uint8_t*)0x7fff001fec3a = t420;
    *(uint8_t*)0x7fff001fec39 = t421;
    *(uint64_t*)0x7fff001fec38 = v21894;

    // 0x181443de0: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0xb6;
    *(uint8_t*)0x7fff001feb7e = 0x37;
    *(uint8_t*)0x7fff001feb7d = 0xb7;
    *(uint8_t*)0x7fff001feb7c = 0xaf;
    *(uint8_t*)0x7fff001feb7b = 0xef;
    *(uint8_t*)0x7fff001feb7a = 0x1;
    *(uint8_t*)0x7fff001feb79 = 0xac;
    *(uint64_t*)0x7fff001feb78 = v21927;

    // 0x181443df4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xff;
    *(uint8_t*)0x7fff001fee05 = 0x80;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xe0;
    *(uint8_t*)0x7fff001fee01 = 0xf;
    *(uint64_t*)0x7fff001fee00 = v21948;

    // 0x181443dfb: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21967;

    // 0x181443e11: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t422;
    *(uint8_t*)0x7fff001fec46 = t423;
    *(uint8_t*)0x7fff001fec45 = t424;
    *(uint8_t*)0x7fff001fec44 = t425;
    *(uint8_t*)0x7fff001fec43 = t426;
    *(uint8_t*)0x7fff001fec42 = t427;
    *(uint8_t*)0x7fff001fec41 = t428;
    *(uint64_t*)0x7fff001fec40 = v21989;

    // 0x181443e2d: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v22033;

    // 0x181443e4c: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = 0xf0;
    *(uint8_t*)0x7fff001feb86 = 0x49;
    *(uint8_t*)0x7fff001feb85 = 0x4a;
    *(uint8_t*)0x7fff001feb84 = 0x5b;
    *(uint8_t*)0x7fff001feb83 = 0xc7;
    *(uint8_t*)0x7fff001feb82 = 0xea;
    *(uint8_t*)0x7fff001feb81 = 0x85;
    *(uint64_t*)0x7fff001feb80 = v22064;

    // 0x181443e6a: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x1;
    *(uint8_t*)0x7fff001feb89 = 0xe0;
    *(uint64_t*)0x7fff001feb88 = v22101;

    // 0x181443e85: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0xde;
    *(uint8_t*)0x7fff001fec66 = 0x83;
    *(uint8_t*)0x7fff001fec65 = 0xab;
    *(uint8_t*)0x7fff001fec64 = 0x81;
    *(uint8_t*)0x7fff001fec63 = 0x3d;
    *(uint8_t*)0x7fff001fec62 = 0x44;
    *(uint8_t*)0x7fff001fec61 = 0xc6;
    *(uint64_t*)0x7fff001fec60 = v22130;

    // 0x181443e9d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x6;
    *(uint8_t*)0x7fff001fed09 = 0xf4;
    *(uint64_t*)0x7fff001fed08 = v22165;

    // 0x181443eea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t429;
    *(uint8_t*)0x7fff001fec86 = t430;
    *(uint8_t*)0x7fff001fec85 = t431;
    *(uint8_t*)0x7fff001fec84 = t432;
    *(uint8_t*)0x7fff001fec83 = t433;
    *(uint8_t*)0x7fff001fec82 = t434;
    *(uint8_t*)0x7fff001fec81 = t435;
    *(uint64_t*)0x7fff001fec80 = v22222;

    // 0x181443f27: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t436;
    *(uint8_t*)0x7fff001fec3e = t437;
    *(uint8_t*)0x7fff001fec3d = t438;
    *(uint8_t*)0x7fff001fec3c = t439;
    *(uint8_t*)0x7fff001fec3b = t440;
    *(uint8_t*)0x7fff001fec3a = t441;
    *(uint8_t*)0x7fff001fec39 = t442;
    *(uint64_t*)0x7fff001fec38 = v22281;

    // 0x181443f8f: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x1f;
    *(uint8_t*)0x7fff001feb46 = 0xb6;
    *(uint8_t*)0x7fff001feb45 = 0x1e;
    *(uint8_t*)0x7fff001feb44 = 0x4a;
    *(uint8_t*)0x7fff001feb43 = 0x9d;
    *(uint8_t*)0x7fff001feb42 = 0x83;
    *(uint8_t*)0x7fff001feb41 = 0x9d;
    *(uint64_t*)0x7fff001feb40 = v22403;

    // 0x181443fbc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v22430;

    // 0x18144403d: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t443;
    *(uint8_t*)0x7fff001fec46 = t444;
    *(uint8_t*)0x7fff001fec45 = t445;
    *(uint8_t*)0x7fff001fec44 = t446;
    *(uint8_t*)0x7fff001fec43 = t447;
    *(uint8_t*)0x7fff001fec42 = t448;
    *(uint8_t*)0x7fff001fec41 = t449;
    *(uint64_t*)0x7fff001fec40 = v22639;

    // 0x18144404b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22196;
```
