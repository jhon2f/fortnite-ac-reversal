# Devirtualized pseudocode — chain driver_1403eedf0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eedf0` |
| seed | `0xfee24608fe38ac1e` |
| insns_emulated | `4000` |
| expected_insns | `2615` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce548` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2421 |
| raw mem_writes | 4939 |
| stmts after lifting | 7360 |
| constant-only writes before fold | 5531 |
| constant-only writes after fold  | 5531 |
| byte-stores coalesced | 249 |
| stmts killed by DCE | 4705 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce54a
```

## CSE common sub-expressions

```
    t1 = (v2945 - v2943)
    t2 = (v2958 + v2925)
    t3 = (v2966 + v2968)
    t4 = (v3392 + v2958)
    t5 = (v3407 + v3399)
    t6 = (v3419 + v2958)
    t7 = (v3434 + v3426)
    t8 = (v2870 - v3514)
    t9 = (v3507 + v3516)
   t10 = (v3602 + v3524)
   t11 = (v4004 + v3516)
   t12 = (v4087 + v3516)
   t13 = (v4102 + v4094)
   t14 = (v4114 + v3516)
   t15 = (v4129 + v4121)
   t16 = (v4388 + v3516)
   t17 = (v4403 + v4395)
   t18 = (v4458 + v3516)
   t19 = (v4473 + v4465)
   t20 = (v4487 + v3516)
   t21 = (v4502 + v4494)
   t22 = (v4673 ^ v4669)
   t23 = (v4675 * v4669)
   t24 = (v4686 >> 0x3c)
   t25 = (v4712 >> 0x20)
   t26 = zext<?>(v4723)
   t27 = (v4716 >> (zext<64>(extract<7:0>(v4688)) & 0x3f))
   t28 = (v4726 ^ v4682)
   t29 = (v4742 ^ v4740)
   t30 = (v4744 * v4740)
   t31 = (v4755 >> 0x3c)
   t32 = (v4764 >> 0x20)
   t33 = zext<?>(v4775)
   t34 = (v4768 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t35 = (v4733 * v4669)
   t36 = (v4778 ^ v4751)
   t37 = (v4789 * v4740)
   t38 = (v4796 ^ v4785)
   t39 = (v4809 ^ v4807)
   t40 = (v4811 * v4807)
   t41 = (v4822 >> 0x3c)
   t42 = (v4831 >> 0x20)
   t43 = zext<?>(v4842)
   t44 = (v4835 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t45 = (v4852 + v4800)
   t46 = (v4845 ^ v4818)
   t47 = (v4862 * v4807)
   t48 = (v4869 ^ v4785)
   t49 = (v4882 ^ v4880)
   t50 = (v4884 * v4880)
   t51 = (v4895 >> 0x3c)
   t52 = (v4904 >> 0x20)
   t53 = zext<?>(v4915)
   t54 = (v4908 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t55 = (v4925 ^ v4873)
   t56 = (v4918 ^ v4891)
   t57 = (v4934 * v4880)
   t58 = (v4941 ^ v4785)
   t59 = (v4952 ^ v4945)
   t60 = (v4954 | v4927)
   t61 = concat(0x0, ((v5054 == 1) ? 0x1 : 0x0))
   t62 = (v5060 ^ v5058)
   t63 = (v5062 * v5058)
   t64 = (v5073 >> 0x3c)
   t65 = (v5082 >> 0x20)
   t66 = zext<?>(v5095)
   t67 = (v5088 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t68 = (v5098 ^ v5084)
   t69 = (v5105 * v5058)
   t70 = (v5112 ^ v4785)
   t71 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v5137)
   t73 = (v4854 * v5138)
   t74 = (v5380 - v5156)
   t75 = (v5768 - v5760)
   t76 = (v5824 + v5770)
   t77 = (v6253 - v6245)
   t78 = (v6311 + v6255)
   t79 = (v6405 - v6403)
   t80 = (v6332 - v6245)
   t81 = (v6456 + v6448)
   t82 = (v6472 ^ v6468)
   t83 = (v6474 * v6468)
   t84 = (v6485 >> 0x3c)
   t85 = (v6494 >> 0x1e)
   t86 = zext<?>(v6505)
   t87 = (v6498 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t88 = (v6508 ^ v6481)
   t89 = (v6515 * v6468)
   t90 = (v6526 ^ v6528)
   t91 = (v6530 * v6528)
   t92 = (v6541 >> 0x3c)
   t93 = (v6550 >> 0x1e)
   t94 = zext<?>(v6563)
   t95 = (v6556 >> (zext<64>(extract<7:0>(v6543)) & 0x3f))
   t96 = (v6566 ^ v6537)
   t97 = (v6573 * v6528)
   t98 = (v6580 ^ v6522)
   t99 = concat(0x0, ((v6641 == 1) ? 0x1 : 0x0))
  t100 = (v6658 ^ v6656)
  t101 = (v6660 * v6656)
  t102 = (v6671 >> 0x3c)
  t103 = (v6680 >> 0x1e)
  t104 = zext<?>(v6693)
  t105 = (v6686 >> (zext<64>(extract<7:0>(v6673)) & 0x3f))
  t106 = (v6696 ^ v6667)
  t107 = (v6703 * v6656)
  t108 = (v6710 ^ v6522)
  t109 = concat(0x0, ((v6736 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6740)
  t111 = (v6752 ^ v6750)
  t112 = (v6756 * v6750)
  t113 = (v6767 >> 0x3c)
  t114 = (v6776 >> 0x1e)
  t115 = zext<?>(v6787)
  t116 = (v6780 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
  t117 = (v6790 ^ v6763)
  t118 = (v6814 * v6750)
  t119 = zext<?>(v6825)
  t120 = concat(extract<63:8>(v6826), (((v6641 == 1) ? 0x1 : 0x0) & ((v6736 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v6826), 0x0)
  t122 = (v6821 ^ v6522)
  t123 = concat(0x0, ((v6864 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6874)
  t125 = (v6754 ^ v6877)
  t126 = (v6879 * v6877)
  t127 = (v6890 >> 0x3c)
  t128 = (v6899 >> 0x1e)
  t129 = zext<?>(v6910)
  t130 = (v6903 >> (zext<64>(extract<7:0>(v6892)) & 0x3f))
  t131 = (v6913 ^ v6886)
  t132 = (v6933 * v6877)
  t133 = (v6940 ^ v6522)
  t134 = (v6962 - v6245)
  t135 = (v6998 + v6990)
  t136 = (v6403 + v2831)
  t137 = (v7032 + v7024)
  t138 = (v7112 + v2870)
  t139 = (v7141 * v7094)
  t140 = (v7194 >> 0x3a)
  t141 = -(v7094)
  t142 = (v7205 + v7196)
  t143 = (v7315 - v7313)
  t144 = (v7325 + v7313)
  t145 = zext<?>(v7402)
  t146 = zext<?>(v7416)
  t147 = (v7617 - v7619)
  t148 = (v7636 + v7619)
  t149 = (v7763 - v7761)
  t150 = (v7773 + v7761)
  t151 = concat(extract<63:8>(v8007), 0x0)
  t152 = (v8018 + v6944)
  t153 = zext<?>(v8068)
  t154 = concat(extract<63:8>(v8069), extract<7:0>(v8026))
  t155 = concat(extract<63:8>(v8069), (extract<7:0>(v8026) + 0x93))
  t156 = zext<?>(v8162)
  t157 = concat(extract<63:16>(v8163), 0x0)
  t158 = zext<?>(v8169)
  t159 = zext<?>(v8254)
  t160 = -(v8264)
  t161 = (v8292 + v8255)
  t162 = zext<?>(v8358)
  t163 = zext<?>(v8361)
  t164 = concat(extract<63:8>(v8362), extract<7:0>(v8361))
  t165 = concat(extract<63:8>(v8362), (extract<7:0>(v8361) + 0x2c))
  t166 = zext<?>(v8445)
  t167 = concat(extract<63:16>(v8446), 0x0)
  t168 = concat(extract<63:8>(v8170), 0x0)
  t169 = zext<?>(v8555)
  t170 = concat(extract<63:16>(v8556), 0x0)
  t171 = zext<?>(v8562)
  t172 = zext<?>(v8577)
  t173 = concat(extract<63:16>(v8578), 0x0)
  t174 = zext<?>(v8584)
  t175 = concat(extract<63:8>(v8585), 0x0)
  t176 = concat(extract<63:8>(v8580), 0x97)
  t177 = zext<?>(v8609)
  t178 = concat(extract<63:8>(v8610), 0x0)
  t179 = concat(extract<63:8>(v8605), 0xd9)
  t180 = zext<?>(v8651)
  t181 = zext<?>(v8654)
  t182 = concat(extract<63:16>(v8655), 0x0)
  t183 = zext<?>(v8661)
  t184 = concat(extract<63:8>(v8585), 0x57)
  t185 = zext<?>(v8674)
  t186 = concat(extract<63:16>(v8675), 0x0)
  t187 = zext<?>(v8681)
  t188 = (v8026 >> 0x10)
  t189 = (v9028 + v8929)
  t190 = concat(extract<63:8>(v8652), 0x0)
  t191 = concat(extract<63:8>(v8652), 0xde)
  t192 = concat(extract<63:8>(v8682), 0x0)
  t193 = zext<?>(v9443)
  t194 = concat(extract<63:16>(v9444), 0x0)
  t195 = zext<?>(v9450)
  t196 = concat(extract<63:8>(v9446), 0xfd)
  t197 = zext<?>(v9469)
  t198 = concat(extract<63:8>(v9470), 0x0)
  t199 = concat(extract<63:8>(v9465), 0x4)
  t200 = concat(extract<63:8>(v9492), 0x0)
  t201 = concat(extract<63:8>(v9492), 0xe6)
  t202 = zext<?>(v9531)
  t203 = concat(extract<63:16>(v9532), 0x0)
  t204 = zext<?>(v9538)
  t205 = concat(extract<63:8>(v9534), 0x1)
  t206 = concat(extract<63:8>(v9539), 0x0)
  t207 = concat(extract<63:8>(v9539), 0x41)
  t208 = (v9786 * v9788)
  t209 = (v9794 * v9788)
  t210 = (v9800 + v9796)
  t211 = (v9822 + v9814)
  t212 = (v9844 + v9836)
  t213 = (v9866 + v9858)
  t214 = (v9888 + v9880)
  t215 = (v9910 + v9902)
  t216 = (v9790 + v3084)
  t217 = (v9972 + v8686)
  t218 = (v9988 + v9980)
  t219 = (v10149 - v10147)
  t220 = (v10140 + v10151)
  t221 = (v10167 + v10159)
  t222 = (v10417 + v10151)
  t223 = (v10432 + v10424)
  t224 = (v10459 + v10151)
  t225 = (v10474 + v10466)
  t226 = (v10520 + v10151)
  t227 = (v10535 + v10527)
  t228 = (v10605 + v10085)
  t229 = (v10689 + v10679)
  t230 = (v10696 - v10675)
  t231 = (v10712 + v10704)
  t232 = (v10085 + v10911)
  t233 = -(v10929)
  t234 = (v10937 + v10023)
  t235 = (v10945 + 0xfffffffffffffea8)
  t236 = (v10955 + v10947)
  t237 = (v10911 + v10679)
  t238 = (v11323 - v10884)
  t239 = (v11331 - v11222)
  t240 = (v11347 + v11339)
  t241 = (v11390 + v11400)
  t242 = (v12517 ^ v12513)
  t243 = (v12519 * v12513)
  t244 = (v12530 >> 0x3c)
  t245 = (v12539 >> 0x26)
  t246 = zext<?>(v12550)
  t247 = (v12543 >> (zext<64>(extract<7:0>(v12532)) & 0x3f))
  t248 = (v12553 ^ v12526)
  t249 = (v12560 * v12513)
  t250 = (v12573 ^ v12571)
  t251 = (v12575 * v12571)
  t252 = (v12586 >> 0x3c)
  t253 = (v12595 >> 0x26)
  t254 = zext<?>(v12606)
  t255 = (v12599 >> (zext<64>(extract<7:0>(v12588)) & 0x3f))
  t256 = (v12609 ^ v12582)
  t257 = (v12616 * v12571)
  t258 = (v12623 ^ v12567)
  t259 = (v12634 ^ v12627)
  t260 = (v12645 ^ v12643)
  t261 = (v12647 * v12643)
  t262 = (v12658 >> 0x3c)
  t263 = (v12667 >> 0x26)
  t264 = zext<?>(v12678)
  t265 = (v12671 >> (zext<64>(extract<7:0>(v12660)) & 0x3f))
  t266 = (v12681 ^ v12654)
  t267 = (v12688 * v12643)
  t268 = (v12695 ^ v12567)
  t269 = (v12706 ^ v12699)
  t270 = (v12708 | v12636)
  t271 = concat(extract<63:8>(v12636), ((v12737 == 1) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v12636), (((v12737 == 1) ? 0x1 : 0x0) & v10666))
  t273 = (v12750 ^ v12748)
  t274 = (v12752 * v12748)
  t275 = (v12763 >> 0x3c)
  t276 = (v12772 >> 0x26)
  t277 = zext<?>(v12783)
  t278 = (v12776 >> (zext<64>(extract<7:0>(v12765)) & 0x3f))
  t279 = (v12786 ^ v12759)
  t280 = (v12793 * v12748)
  t281 = (v12800 ^ v12567)
  t282 = concat(0x0, ((v12819 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v12826)
  t284 = zext<?>(v12829)
  t285 = (v12852 ^ v12850)
  t286 = (v12854 * v12850)
  t287 = (v12865 >> 0x3c)
  t288 = (v12874 >> 0x26)
  t289 = zext<?>(v12885)
  t290 = (v12878 >> (zext<64>(extract<7:0>(v12867)) & 0x3f))
  t291 = (v12888 ^ v12861)
  t292 = (v12895 * v12850)
  t293 = (v12902 ^ v12567)
  t294 = (v12932 - v12924)
  t295 = (v12942 + v12934)
  t296 = (v12944 * v12837)
  t297 = (v12969 - v12952)
  t298 = concat(extract<63:8>(v12906), 0x20)
  t299 = zext<?>(v13013)
  t300 = (v13102 - v12952)
  t301 = (v13110 - v13085)
  t302 = (v13126 + v13118)
  t303 = zext<?>(v13164)
  t304 = zext<?>(v13167)
  t305 = zext<?>(v13223)
  t306 = (v13571 - v12952)
  t307 = (v13579 - v13587)
  t308 = (v13605 + v13597)
  t309 = (v12151 + v13619)
  t310 = (v13646 + v12952)
  t311 = (v13654 + v13587)
  t312 = (v13678 + v13670)
  t313 = (v13815 - v13806)
  t314 = (v13825 + v13817)
  t315 = (v13846 | v12830)
  t316 = (v13867 * v13827)
  t317 = (v13880 + v13874)
  t318 = (v14162 - v14169)
  t319 = (v14225 + v14171)
  t320 = (v14227 + v14316)
  t321 = (v14169 + v14331)
  t322 = concat(extract<63:8>(v14603), 0x0)
  t323 = concat(extract<63:8>(v14603), 0x1)
  t324 = (v14707 - v14711)
  t325 = (v14721 + v14713)
  t326 = -(v14743)
  t327 = (v14788 | v14795)
  t328 = (v14829 * v14813)
  t329 = (v14833 + v10588)
  t330 = (v14918 | v14900)
  t331 = (v14920 * v14890)
  t332 = (v14878 + v14927)
  t333 = (v14941 - v14927)
  t334 = (v14890 - v14927)
  t335 = (v14931 + v14965)
  t336 = (v14957 - v14965)
  t337 = (v15012 * v14813)
  t338 = (v15098 & 0xffffffffffffff00)
  t339 = (v15122 | v15100)
  t340 = (v15100 - v15096)
  t341 = (v15131 + v15141)
  t342 = (v15151 * v15124)
  t343 = (v15161 + v15157)
  t344 = (v15153 - v15163)
  t345 = -(v15193)
  t346 = (v15252 - v15250)
  t347 = (v15243 * v15254)
  t348 = (v15254 - v15262)
  t349 = (v15262 + v15250)
  t350 = (v14316 - v15274)
  t351 = (v15274 + v15290)
  t352 = (v15266 - v15290)
  t353 = (v15387 - v15367)
  t354 = (v15377 + v15389)
  t355 = (v15389 + v13043)
  t356 = (v15435 * v15451)
  t357 = (v15427 + v15453)
  t358 = (v15443 - v15453)
  t359 = (v15473 + v15465)
  t360 = (v15562 * v15451)
  t361 = (v15580 + v15588)
  t362 = (v15633 + v15385)
  t363 = (v15508 + v15385)
  t364 = (v15643 + v15645)
  t365 = (v15625 - v15649)
  t366 = (v15665 + v15657)
  t367 = (v15675 + v15508)
  t368 = (v15677 + v15645)
  t369 = (v15693 + v15685)
  t370 = (v15667 * v15451)
  t371 = (v15695 + v15703)
  t372 = (v15635 + v12906)
  t373 = (v15783 * v15451)
  t374 = (v15773 - v15791)
  t375 = (v15803 + v15795)
  t376 = (v15795 - v15813)
  t377 = (v15827 + v15825)
  t378 = (v15849 + v15841)
  t379 = (v15871 + v15791)
  t380 = (v15879 + v15813)
  t381 = (v15911 + v15903)
  t382 = (v15913 + v13705)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2050)
  t391 = extract<55:48>(v2050)
  t392 = extract<47:40>(v2050)
  t393 = extract<39:32>(v2050)
  t394 = extract<31:24>(v2050)
  t395 = extract<23:16>(v2050)
  t396 = extract<15:8>(v2050)
  t397 = extract<63:56>(v2054)
  t398 = extract<55:48>(v2054)
  t399 = extract<47:40>(v2054)
  t400 = extract<39:32>(v2054)
  t401 = extract<31:24>(v2054)
  t402 = extract<23:16>(v2054)
  t403 = extract<15:8>(v2054)
  t404 = extract<63:56>(v2058)
  t405 = extract<55:48>(v2058)
  t406 = extract<47:40>(v2058)
  t407 = extract<39:32>(v2058)
  t408 = extract<31:24>(v2058)
  t409 = extract<23:16>(v2058)
  t410 = extract<15:8>(v2058)
  t411 = extract<63:56>(v2056)
  t412 = extract<55:48>(v2056)
  t413 = extract<47:40>(v2056)
  t414 = extract<39:32>(v2056)
  t415 = extract<31:24>(v2056)
  t416 = extract<23:16>(v2056)
  t417 = extract<15:8>(v2056)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2053)
  t426 = extract<55:48>(v2053)
  t427 = extract<47:40>(v2053)
  t428 = extract<39:32>(v2053)
  t429 = extract<31:24>(v2053)
  t430 = extract<23:16>(v2053)
  t431 = extract<15:8>(v2053)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2403)
  t447 = extract<55:48>(v2403)
  t448 = extract<47:40>(v2403)
  t449 = extract<39:32>(v2403)
  t450 = extract<31:24>(v2403)
  t451 = extract<23:16>(v2403)
  t452 = extract<15:8>(v2403)
  t453 = extract<63:56>(v2059)
  t454 = extract<55:48>(v2059)
  t455 = extract<47:40>(v2059)
  t456 = extract<39:32>(v2059)
  t457 = extract<31:24>(v2059)
  t458 = extract<23:16>(v2059)
  t459 = extract<15:8>(v2059)
  t460 = extract<63:56>(v2049)
  t461 = extract<55:48>(v2049)
  t462 = extract<47:40>(v2049)
  t463 = extract<39:32>(v2049)
  t464 = extract<31:24>(v2049)
  t465 = extract<23:16>(v2049)
  t466 = extract<15:8>(v2049)
  t467 = extract<63:56>(v2844)
  t468 = extract<55:48>(v2844)
  t469 = extract<47:40>(v2844)
  t470 = extract<39:32>(v2844)
  t471 = extract<31:24>(v2844)
  t472 = extract<23:16>(v2844)
  t473 = extract<15:8>(v2844)
  t474 = extract<63:56>(v2857)
  t475 = extract<55:48>(v2857)
  t476 = extract<47:40>(v2857)
  t477 = extract<39:32>(v2857)
  t478 = extract<31:24>(v2857)
  t479 = extract<23:16>(v2857)
  t480 = extract<15:8>(v2857)
  t481 = extract<63:56>(v2870)
  t482 = extract<55:48>(v2870)
  t483 = extract<47:40>(v2870)
  t484 = extract<39:32>(v2870)
  t485 = extract<31:24>(v2870)
  t486 = extract<23:16>(v2870)
  t487 = extract<15:8>(v2870)
  t488 = extract<63:56>(v2993)
  t489 = extract<55:48>(v2993)
  t490 = extract<47:40>(v2993)
  t491 = extract<39:32>(v2993)
  t492 = extract<31:24>(v2993)
  t493 = extract<23:16>(v2993)
  t494 = extract<15:8>(v2993)
  t495 = extract<63:56>(v3032)
  t496 = extract<55:48>(v3032)
  t497 = extract<47:40>(v3032)
  t498 = extract<39:32>(v3032)
  t499 = extract<31:24>(v3032)
  t500 = extract<23:16>(v3032)
  t501 = extract<15:8>(v3032)
  t502 = extract<63:56>(v3097)
  t503 = extract<55:48>(v3097)
  t504 = extract<47:40>(v3097)
  t505 = extract<39:32>(v3097)
  t506 = extract<31:24>(v3097)
  t507 = extract<23:16>(v3097)
  t508 = extract<15:8>(v3097)
  t509 = extract<63:56>(v3149)
  t510 = extract<55:48>(v3149)
  t511 = extract<47:40>(v3149)
  t512 = extract<39:32>(v3149)
  t513 = extract<31:24>(v3149)
  t514 = extract<23:16>(v3149)
  t515 = extract<15:8>(v3149)
  t516 = extract<63:56>(v3162)
  t517 = extract<55:48>(v3162)
  t518 = extract<47:40>(v3162)
  t519 = extract<39:32>(v3162)
  t520 = extract<31:24>(v3162)
  t521 = extract<23:16>(v3162)
  t522 = extract<15:8>(v3162)
  t523 = extract<31:0>(v4688)
  t524 = extract<31:0>(v4757)
  t525 = extract<31:0>(v4824)
  t526 = extract<31:0>(v4897)
  t527 = extract<31:0>(v5075)
  t528 = (v5116 - v5123)
  t529 = (extract<31:0>(v5135) & extract<31:0>(v5056))
  t530 = extract<63:56>(v5138)
  t531 = extract<55:48>(v5138)
  t532 = extract<47:40>(v5138)
  t533 = extract<39:32>(v5138)
  t534 = extract<31:24>(v5137)
  t535 = extract<23:16>(v5137)
  t536 = extract<15:8>(v5137)
  t537 = extract<63:56>(v6245)
  t538 = extract<55:48>(v6245)
  t539 = extract<47:40>(v6245)
  t540 = extract<39:32>(v6245)
  t541 = extract<31:24>(v6245)
  t542 = extract<23:16>(v6245)
  t543 = extract<15:8>(v6245)
  t544 = extract<31:0>(v6487)
  t545 = extract<31:0>(v6543)
  t546 = (v6619 - v6626)
  t547 = extract<31:0>(v6673)
  t548 = (v6714 - v6721)
  t549 = extract<31:0>(v6738)
  t550 = ((v6736 == 1) ? 0x1 : 0x0)
  t551 = extract<31:0>(v6769)
  t552 = extract<31:0>(v6643)
  t553 = (v6842 - v6849)
  t554 = extract<31:0>(v6872)
  t555 = extract<31:0>(v6892)
  t556 = extract<63:56>(v6944)
  t557 = extract<55:48>(v6944)
  t558 = extract<47:40>(v6944)
  t559 = extract<39:32>(v6944)
  t560 = extract<31:24>(v6944)
  t561 = extract<23:16>(v6944)
  t562 = extract<15:8>(v6944)
  t563 = extract<63:56>(v7073)
  t564 = extract<55:48>(v7073)
  t565 = extract<47:40>(v7073)
  t566 = extract<39:32>(v7073)
  t567 = extract<31:24>(v7073)
  t568 = extract<23:16>(v7073)
  t569 = extract<15:8>(v7073)
  t570 = extract<63:56>(v7114)
  t571 = extract<55:48>(v7114)
  t572 = extract<47:40>(v7114)
  t573 = extract<39:32>(v7114)
  t574 = extract<31:24>(v7114)
  t575 = extract<23:16>(v7114)
  t576 = extract<15:8>(v7114)
  t577 = extract<63:56>(v7258)
  t578 = extract<55:48>(v7258)
  t579 = extract<47:40>(v7258)
  t580 = extract<39:32>(v7258)
  t581 = extract<31:24>(v7258)
  t582 = extract<23:16>(v7258)
  t583 = extract<15:8>(v7258)
  t584 = extract<63:56>(v7329)
  t585 = extract<55:48>(v7329)
  t586 = extract<47:40>(v7329)
  t587 = extract<39:32>(v7329)
  t588 = extract<31:24>(v7329)
  t589 = extract<23:16>(v7329)
  t590 = extract<15:8>(v7329)
  t591 = (extract<31:0>(v7414) & v6874)
  t592 = extract<63:56>(v7640)
  t593 = extract<55:48>(v7640)
  t594 = extract<47:40>(v7640)
  t595 = extract<39:32>(v7640)
  t596 = extract<31:24>(v7640)
  t597 = extract<23:16>(v7640)
  t598 = extract<15:8>(v7640)
  t599 = extract<63:56>(v7777)
  t600 = extract<55:48>(v7777)
  t601 = extract<47:40>(v7777)
  t602 = extract<39:32>(v7777)
  t603 = extract<31:24>(v7777)
  t604 = extract<23:16>(v7777)
  t605 = extract<15:8>(v7777)
  t606 = extract<31:0>(v8026)
  t607 = extract<31:0>(v8139)
  t608 = extract<31:0>(v8165)
  t609 = (extract<31:0>(v8252) & 0x4604a18d)
  t610 = (v8358 >> 0x8)
  t611 = extract<31:0>(v8437)
  t612 = extract<31:0>(v8553)
  t613 = extract<31:0>(v8558)
  t614 = extract<31:0>(v8575)
  t615 = extract<31:0>(v8580)
  t616 = extract<31:0>(v8605)
  t617 = extract<31:0>(v8647)
  t618 = extract<31:0>(v8657)
  t619 = extract<31:0>(v8677)
  t620 = extract<63:56>(v8686)
  t621 = extract<55:48>(v8686)
  t622 = extract<47:40>(v8686)
  t623 = extract<39:32>(v8686)
  t624 = extract<31:24>(v8686)
  t625 = extract<23:16>(v8686)
  t626 = extract<15:8>(v8686)
  t627 = extract<63:56>(v8699)
  t628 = extract<55:48>(v8699)
  t629 = extract<47:40>(v8699)
  t630 = extract<39:32>(v8699)
  t631 = extract<31:24>(v8699)
  t632 = extract<23:16>(v8699)
  t633 = extract<15:8>(v8699)
  t634 = extract<63:56>(v8712)
  t635 = extract<55:48>(v8712)
  t636 = extract<47:40>(v8712)
  t637 = extract<39:32>(v8712)
  t638 = extract<31:24>(v8712)
  t639 = extract<23:16>(v8712)
  t640 = extract<15:8>(v8712)
  t641 = extract<63:56>(v8751)
  t642 = extract<55:48>(v8751)
  t643 = extract<47:40>(v8751)
  t644 = extract<39:32>(v8751)
  t645 = extract<31:24>(v8751)
  t646 = extract<23:16>(v8751)
  t647 = extract<15:8>(v8751)
  t648 = extract<63:56>(v8790)
  t649 = extract<55:48>(v8790)
  t650 = extract<47:40>(v8790)
  t651 = extract<39:32>(v8790)
  t652 = extract<31:24>(v8790)
  t653 = extract<23:16>(v8790)
  t654 = extract<15:8>(v8790)
  t655 = extract<63:56>(v8332)
  t656 = extract<55:48>(v8332)
  t657 = extract<47:40>(v8332)
  t658 = extract<39:32>(v8332)
  t659 = extract<31:24>(v8332)
  t660 = extract<23:16>(v8332)
  t661 = extract<15:8>(v8332)
  t662 = extract<31:0>(v9441)
  t663 = extract<31:0>(v9446)
  t664 = extract<31:0>(v9465)
  t665 = extract<31:0>(v9534)
  t666 = extract<63:56>(v10006)
  t667 = extract<55:48>(v10006)
  t668 = extract<47:40>(v10006)
  t669 = extract<39:32>(v10006)
  t670 = extract<31:24>(v10006)
  t671 = extract<23:16>(v10006)
  t672 = extract<15:8>(v10006)
  t673 = extract<63:56>(v10033)
  t674 = extract<55:48>(v10033)
  t675 = extract<47:40>(v10033)
  t676 = extract<39:32>(v10033)
  t677 = extract<31:24>(v10033)
  t678 = extract<23:16>(v10033)
  t679 = extract<15:8>(v10033)
  t680 = extract<63:56>(v10046)
  t681 = extract<55:48>(v10046)
  t682 = extract<47:40>(v10046)
  t683 = extract<39:32>(v10046)
  t684 = extract<31:24>(v10046)
  t685 = extract<23:16>(v10046)
  t686 = extract<15:8>(v10046)
  t687 = extract<63:56>(v10059)
  t688 = extract<55:48>(v10059)
  t689 = extract<47:40>(v10059)
  t690 = extract<39:32>(v10059)
  t691 = extract<31:24>(v10059)
  t692 = extract<23:16>(v10059)
  t693 = extract<15:8>(v10059)
  t694 = extract<63:56>(v10072)
  t695 = extract<55:48>(v10072)
  t696 = extract<47:40>(v10072)
  t697 = extract<39:32>(v10072)
  t698 = extract<31:24>(v10072)
  t699 = extract<23:16>(v10072)
  t700 = extract<15:8>(v10072)
  t701 = extract<63:56>(v10209)
  t702 = extract<55:48>(v10209)
  t703 = extract<47:40>(v10209)
  t704 = extract<39:32>(v10209)
  t705 = extract<31:24>(v10209)
  t706 = extract<23:16>(v10209)
  t707 = extract<15:8>(v10209)
  t708 = extract<63:56>(v10222)
  t709 = extract<55:48>(v10222)
  t710 = extract<47:40>(v10222)
  t711 = extract<39:32>(v10222)
  t712 = extract<31:24>(v10222)
  t713 = extract<23:16>(v10222)
  t714 = extract<15:8>(v10222)
  t715 = extract<63:56>(v10235)
  t716 = extract<55:48>(v10235)
  t717 = extract<47:40>(v10235)
  t718 = extract<39:32>(v10235)
  t719 = extract<31:24>(v10235)
  t720 = extract<23:16>(v10235)
  t721 = extract<15:8>(v10235)
  t722 = extract<31:0>(v12532)
  t723 = extract<31:0>(v12588)
  t724 = extract<31:0>(v12660)
  t725 = extract<31:0>(v12765)
  t726 = (v12804 - v12811)
  t727 = (((v12737 == 1) ? 0x1 : 0x0) & v10666)
  t728 = zext<?>(v12825)
  t729 = (extract<31:0>(v12823) & v12826)
  t730 = extract<63:56>(v12830)
  t731 = extract<55:48>(v12830)
  t732 = extract<47:40>(v12830)
  t733 = extract<39:32>(v12830)
  t734 = extract<31:24>(v12829)
  t735 = extract<23:16>(v12829)
  t736 = extract<15:8>(v12829)
  t737 = extract<31:0>(v12867)
  t738 = extract<63:56>(v12906)
  t739 = extract<55:48>(v12906)
  t740 = extract<47:40>(v12906)
  t741 = extract<39:32>(v12906)
  t742 = extract<31:24>(v12906)
  t743 = extract<23:16>(v12906)
  t744 = extract<15:8>(v12906)
  t745 = extract<31:0>(v13011)
  t746 = extract<63:56>(v13085)
  t747 = extract<55:48>(v13085)
  t748 = extract<47:40>(v13085)
  t749 = extract<39:32>(v13085)
  t750 = extract<31:24>(v13085)
  t751 = extract<23:16>(v13085)
  t752 = extract<15:8>(v13085)
  t753 = extract<63:56>(v13619)
  t754 = extract<55:48>(v13619)
  t755 = extract<47:40>(v13619)
  t756 = extract<39:32>(v13619)
  t757 = extract<31:24>(v13619)
  t758 = extract<23:16>(v13619)
  t759 = extract<15:8>(v13619)
  t760 = extract<63:56>(v13705)
  t761 = extract<55:48>(v13705)
  t762 = extract<47:40>(v13705)
  t763 = extract<39:32>(v13705)
  t764 = extract<31:24>(v13705)
  t765 = extract<23:16>(v13705)
  t766 = extract<15:8>(v13705)
  t767 = extract<63:56>(v13888)
  t768 = extract<55:48>(v13888)
  t769 = extract<47:40>(v13888)
  t770 = extract<39:32>(v13888)
  t771 = extract<31:24>(v13888)
  t772 = extract<23:16>(v13888)
  t773 = extract<15:8>(v13888)
  t774 = extract<63:56>(v14335)
  t775 = extract<55:48>(v14335)
  t776 = extract<47:40>(v14335)
  t777 = extract<39:32>(v14335)
  t778 = extract<31:24>(v14335)
  t779 = extract<23:16>(v14335)
  t780 = extract<15:8>(v14335)
  t781 = extract<63:56>(v14577)
  t782 = extract<55:48>(v14577)
  t783 = extract<47:40>(v14577)
  t784 = extract<39:32>(v14577)
  t785 = extract<31:24>(v14577)
  t786 = extract<23:16>(v14577)
  t787 = extract<15:8>(v14577)
  t788 = extract<63:56>(v14603)
  t789 = extract<55:48>(v14603)
  t790 = extract<47:40>(v14603)
  t791 = extract<39:32>(v14603)
  t792 = extract<31:24>(v14603)
  t793 = extract<23:16>(v14603)
  t794 = extract<15:8>(v14603)
  t795 = extract<63:56>(v14765)
  t796 = extract<55:48>(v14765)
  t797 = extract<47:40>(v14765)
  t798 = extract<39:32>(v14765)
  t799 = extract<31:24>(v14765)
  t800 = extract<23:16>(v14765)
  t801 = extract<15:8>(v14765)
  t802 = extract<63:56>(v14837)
  t803 = extract<55:48>(v14837)
  t804 = extract<47:40>(v14837)
  t805 = extract<39:32>(v14837)
  t806 = extract<31:24>(v14837)
  t807 = extract<23:16>(v14837)
  t808 = extract<15:8>(v14837)
  t809 = extract<63:56>(v14900)
  t810 = extract<55:48>(v14900)
  t811 = extract<47:40>(v14900)
  t812 = extract<39:32>(v14900)
  t813 = extract<63:56>(v14991)
  t814 = extract<55:48>(v14991)
  t815 = extract<47:40>(v14991)
  t816 = extract<39:32>(v14991)
  t817 = extract<31:24>(v14991)
  t818 = extract<23:16>(v14991)
  t819 = extract<15:8>(v14991)
  t820 = extract<63:56>(v15024)
  t821 = extract<55:48>(v15024)
  t822 = extract<47:40>(v15024)
  t823 = extract<39:32>(v15024)
  t824 = extract<31:24>(v15024)
  t825 = extract<23:16>(v15024)
  t826 = extract<15:8>(v15024)
  t827 = extract<63:56>(v15213)
  t828 = extract<55:48>(v15213)
  t829 = extract<47:40>(v15213)
  t830 = extract<39:32>(v15213)
  t831 = extract<31:24>(v15213)
  t832 = extract<23:16>(v15213)
  t833 = extract<15:8>(v15213)
  t834 = extract<63:56>(v15314)
  t835 = extract<55:48>(v15314)
  t836 = extract<47:40>(v15314)
  t837 = extract<39:32>(v15314)
  t838 = extract<31:24>(v15314)
  t839 = extract<23:16>(v15314)
  t840 = extract<15:8>(v15314)
  t841 = extract<63:56>(v15489)
  t842 = extract<55:48>(v15489)
  t843 = extract<47:40>(v15489)
  t844 = extract<39:32>(v15489)
  t845 = extract<31:24>(v15489)
  t846 = extract<23:16>(v15489)
  t847 = extract<15:8>(v15489)
  t848 = extract<63:56>(v15592)
  t849 = extract<55:48>(v15592)
  t850 = extract<47:40>(v15592)
  t851 = extract<39:32>(v15592)
  t852 = extract<31:24>(v15592)
  t853 = extract<23:16>(v15592)
  t854 = extract<15:8>(v15592)
  t855 = extract<63:56>(v15707)
  t856 = extract<55:48>(v15707)
  t857 = extract<47:40>(v15707)
  t858 = extract<39:32>(v15707)
  t859 = extract<31:24>(v15707)
  t860 = extract<23:16>(v15707)
  t861 = extract<15:8>(v15707)
  t862 = extract<63:56>(v15726)
  t863 = extract<55:48>(v15726)
  t864 = extract<47:40>(v15726)
  t865 = extract<39:32>(v15726)
  t866 = extract<31:24>(v15726)
  t867 = extract<23:16>(v15726)
  t868 = extract<15:8>(v15726)
  t869 = extract<63:56>(v15977)
  t870 = extract<55:48>(v15977)
  t871 = extract<47:40>(v15977)
  t872 = extract<39:32>(v15977)
  t873 = extract<31:24>(v15977)
  t874 = extract<23:16>(v15977)
  t875 = extract<15:8>(v15977)
  t876 = extract<63:56>(v16009)
  t877 = extract<55:48>(v16009)
  t878 = extract<47:40>(v16009)
  t879 = extract<39:32>(v16009)
  t880 = extract<31:24>(v16009)
  t881 = extract<23:16>(v16009)
  t882 = extract<15:8>(v16009)
  t883 = extract<63:56>(v16007)
  t884 = extract<55:48>(v16007)
  t885 = extract<47:40>(v16007)
  t886 = extract<39:32>(v16007)
  t887 = extract<31:24>(v16007)
  t888 = extract<23:16>(v16007)
  t889 = extract<15:8>(v16007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f410a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ced1f3: mov rbp, rsp
    rbp = v2809;

    // 0x141ced1fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ced205: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ced211: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ced21d: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x141ced225: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x141ced272: mov rcx, r13
    rcx = v2870;

    // 0x141ced27c: sub rcx, rsi
    rcx = t1;

    // 0x141ced27f: lea rdx, [rcx + rax]
    rdx = t2;

    // 0x141ced28d: add rdx, rax
    rdx = t3;

    // 0x141ced29b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141ced2bc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ced2c8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141ced2f2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141ced301: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141ced310: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ced33d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141ced34c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141ced35b: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141ced36a: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x141ced384: mov r8, rdx
    r8 = v3201;

    // 0x141ced396: mov r9, r8
    r9 = v3240;

    // 0x141ced39d: or rdi, r9
    rdi = v3207;

    // 0x141ced3a0: mov r9, rdx
    r9 = v3201;

    // 0x141ced3d0: add rdi, r8
    rdi = v3315;

    // 0x141ced409: add rdi, rcx
    rdi = t4;

    // 0x141ced416: add r8, rdi
    r8 = t5;

    // 0x141ced426: add rdi, rcx
    rdi = t6;

    // 0x141ced433: add rcx, rdi
    rcx = t7;

    // 0x141ced471: sub r13, rax
    r13 = t8;

    // 0x141ced474: add r11, r13
    r11 = t9;

    // 0x141ced488: mov r10, r12
    r10 = v3539;

    // 0x141ced48b: xor r10, r9
    r10 = v3541;

    // 0x141ced492: mov rdx, r10
    rdx = v3552;

    // 0x141ced4a4: mov rdi, r10
    rdi = v3552;

    // 0x141ced4bb: add r8, r11
    r8 = t10;

    // 0x141ced4c8: mov rdx, r12
    rdx = v3539;

    // 0x141ced4cb: xor rdx, r11
    rdx = v3612;

    // 0x141ced4d2: mov rax, rdx
    rax = v3623;

    // 0x141ced4d9: mov rbx, rdx
    rbx = v3623;

    // 0x141ced508: mov rax, rdi
    rax = v3663;

    // 0x141ced539: mov r10, r12
    r10 = v3539;

    // 0x141ced53c: xor r10, rbx
    r10 = v3740;

    // 0x141ced543: mov rdx, r10
    rdx = v3762;

    // 0x141ced54a: mov r11, r10
    r11 = v3762;

    // 0x141ced591: xor r12, r9
    r12 = v3867;

    // 0x141ced598: mov rdx, r12
    rdx = v3876;

    // 0x141ced59f: mov r11, r12
    r11 = v3876;

    // 0x141ced5dc: mov rcx, rdx
    rcx = v3978;

    // 0x141ced60f: add r8, r14
    r8 = v3682;

    // 0x141ced612: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2921;

    // 0x141ced625: lea rax, [rdx + r13]
    rax = t11;

    // 0x141ced62d: add rax, r14
    rax = v3682;

    // 0x141ced634: mov r8, rdi
    r8 = v4044;

    // 0x141ced648: add rax, r13
    rax = t12;

    // 0x141ced655: add rdx, rax
    rdx = t13;

    // 0x141ced665: add rax, r13
    rax = t14;

    // 0x141ced672: add rdi, rax
    rdi = t15;

    // 0x141ced679: add rdx, r14
    rdx = v3682;

    // 0x141ced680: mov rdx, qword ptr [rdx + r10]
    rdx = v4052;

    // 0x141ced688: add rdi, r14
    rdi = v3682;

    // 0x141ced6a4: mov r8, rcx
    r8 = v4052;

    // 0x141ced6ab: mov r10, rdx
    r10 = v4155;

    // 0x141ced6d2: or rdi, r10
    rdi = v4197;

    // 0x141ced709: or rdi, rax
    rdi = v4352;

    // 0x141ced720: add rax, r13
    rax = t16;

    // 0x141ced72d: add rcx, rax
    rcx = t17;

    // 0x141ced730: mov r8, rcx
    r8 = v4405;

    // 0x141ced733: mov r9, qword ptr [rbp - 0x18]
    r9 = v3045;

    // 0x141ced75e: mov rdi, rcx
    rdi = v4446;

    // 0x141ced76e: add rax, r13
    rax = t18;

    // 0x141ced77b: add rcx, rax
    rcx = t19;

    // 0x141ced77e: mov rdx, rcx
    rdx = v4475;

    // 0x141ced78e: add rax, r13
    rax = t20;

    // 0x141ced79b: add rcx, rax
    rcx = t21;

    // 0x141ced79e: mov rax, r9
    rax = v4419;

    // 0x141ced7ba: add r8, r14
    r8 = v3682;

    // 0x141ced7c5: add rdi, r14
    rdi = v3682;

    // 0x141ced7d0: add rdx, r14
    rdx = v3682;

    // 0x141ced7d3: mov r13, rdx
    r13 = v4593;

    // 0x141ced7da: add rcx, r14
    rcx = v3682;

    // 0x141ced7dd: mov r12, rcx
    r12 = v4607;

    // 0x141ced7e4: add rax, r14
    rax = v3682;

    // 0x141ced7e7: mov rdi, rax
    rdi = v4621;

    // 0x141ced81c: mov r14, qword ptr [rbp - 0x40]
    r14 = v2993;

    // 0x141ced820: mov rax, r14
    rax = v4671;

    // 0x141ced823: xor rax, r9
    rax = t22;

    // 0x141ced826: imul rax, r9
    rax = t23;

    // 0x141ced82a: mov rsi, rax
    rsi = v4682;

    // 0x141ced82d: shr rsi, 0x3c
    rsi = t24;

    // 0x141ced83a: mov r8, rax
    r8 = v4682;

    // 0x141ced83f: shr r8, cl
    r8 = t25;

    // 0x141ced842: mov ecx, esi
    rcx = t26;

    // 0x141ced844: shr r8, cl
    r8 = t27;

    // 0x141ced847: xor r8, rax
    r8 = t28;

    // 0x141ced854: mov r10, r14
    r10 = v4671;

    // 0x141ced857: xor r10, rax
    r10 = t29;

    // 0x141ced85a: imul r10, rax
    r10 = t30;

    // 0x141ced85e: mov rsi, r10
    rsi = v4751;

    // 0x141ced861: shr rsi, 0x3c
    rsi = t31;

    // 0x141ced865: mov r11, r10
    r11 = v4751;

    // 0x141ced86a: shr r11, cl
    r11 = t32;

    // 0x141ced86d: mov ecx, esi
    rcx = t33;

    // 0x141ced86f: shr r11, cl
    r11 = t34;

    // 0x141ced872: imul r8, r9
    r8 = t35;

    // 0x141ced876: xor r11, r10
    r11 = t36;

    // 0x141ced879: imul r11, rax
    r11 = t37;

    // 0x141ced87d: xor r11, r8
    r11 = t38;

    // 0x141ced88a: mov rbx, r14
    rbx = v4671;

    // 0x141ced88d: xor rbx, rax
    rbx = t39;

    // 0x141ced890: imul rbx, rax
    rbx = t40;

    // 0x141ced894: mov rsi, rbx
    rsi = v4818;

    // 0x141ced897: shr rsi, 0x3c
    rsi = t41;

    // 0x141ced89b: mov r10, rbx
    r10 = v4818;

    // 0x141ced8a0: shr r10, cl
    r10 = t42;

    // 0x141ced8a3: mov ecx, esi
    rcx = t43;

    // 0x141ced8a5: shr r10, cl
    r10 = t44;

    // 0x141ced8b2: add r9, r11
    r9 = t45;

    // 0x141ced8b5: xor r10, rbx
    r10 = t46;

    // 0x141ced8b8: imul r10, rax
    r10 = t47;

    // 0x141ced8bc: xor r10, r8
    r10 = t48;

    // 0x141ced8c9: mov r11, r14
    r11 = v4671;

    // 0x141ced8cc: xor r11, rax
    r11 = t49;

    // 0x141ced8cf: imul r11, rax
    r11 = t50;

    // 0x141ced8d3: mov rsi, r11
    rsi = v4891;

    // 0x141ced8d6: shr rsi, 0x3c
    rsi = t51;

    // 0x141ced8da: mov rbx, r11
    rbx = v4891;

    // 0x141ced8df: shr rbx, cl
    rbx = t52;

    // 0x141ced8e2: mov ecx, esi
    rcx = t53;

    // 0x141ced8e4: shr rbx, cl
    rbx = t54;

    // 0x141ced8f1: xor rcx, r10
    rcx = t55;

    // 0x141ced8f4: xor rbx, r11
    rbx = t56;

    // 0x141ced8f7: imul rbx, rax
    rbx = t57;

    // 0x141ced8fb: xor rbx, r8
    rbx = t58;

    // 0x141ced908: xor rax, rbx
    rax = t59;

    // 0x141ced90b: mov r10, qword ptr [rbp - 0x30]
    r10 = v2921;

    // 0x141ced90f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4547;

    // 0x141ced91b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4570;

    // 0x141ced947: or rax, rcx
    rax = t60;

    // 0x141ced94a: sete bl
    rbx = t61;

    // 0x141ced957: mov rcx, r14
    rcx = v4671;

    // 0x141ced95a: xor rcx, rax
    rcx = t62;

    // 0x141ced95d: imul rcx, rax
    rcx = t63;

    // 0x141ced961: mov rsi, rcx
    rsi = v5069;

    // 0x141ced964: shr rsi, 0x3c
    rsi = t64;

    // 0x141ced968: mov r10, rcx
    r10 = v5069;

    // 0x141ced96b: mov rdi, rcx
    rdi = v5069;

    // 0x141ced970: shr r10, cl
    r10 = t65;

    // 0x141ced973: mov ecx, esi
    rcx = t66;

    // 0x141ced975: shr r10, cl
    r10 = t67;

    // 0x141ced978: xor r10, rdi
    r10 = t68;

    // 0x141ced97b: imul r10, rax
    r10 = t69;

    // 0x141ced97f: xor r10, r8
    r10 = t70;

    // 0x141ced994: sete al
    rax = t71;

    // 0x141ced997: and eax, ebx
    rax = t72;

    // 0x141ced9a0: imul r9, rax
    r9 = t73;

    // 0x141ced9db: mov r12, qword ptr [rbp - 0x38]
    r12 = v3188;

    // 0x141ced9df: mov r8, r12
    r8 = v5213;

    // 0x141ced9e9: mov rsi, r8
    rsi = v5224;

    // 0x141ced9fd: mov r11, r8
    r11 = v5224;

    // 0x141ceda07: shr r11, cl
    r11 = v5269;

    // 0x141ceda1b: mov r8, r12
    r8 = v5213;

    // 0x141ceda25: mov rsi, r8
    rsi = v5307;

    // 0x141ceda2c: mov r10, r8
    r10 = v5307;

    // 0x141ceda5b: sub r8, r9
    r8 = t74;

    // 0x141ceda84: mov r13, rcx
    r13 = v5438;

    // 0x141ceda98: mov r10, r12
    r10 = v5213;

    // 0x141cedaa2: mov rsi, r10
    rsi = v5464;

    // 0x141cedaa9: mov rbx, r10
    rbx = v5464;

    // 0x141cedaf1: mov r10, r12
    r10 = v5213;

    // 0x141cedafb: mov rsi, r10
    rsi = v5574;

    // 0x141cedb02: mov r14, r10
    r14 = v5574;

    // 0x141cedb4e: mov r10, r12
    r10 = v5213;

    // 0x141cedb58: mov rsi, r10
    rsi = v5698;

    // 0x141cedb5f: mov r14, r10
    r14 = v5698;

    // 0x141cedb7d: add r8, r9
    r8 = v5156;

    // 0x141cedb80: mov rax, r14
    rax = v5742;

    // 0x141cedb83: sub rax, r8
    rax = t75;

    // 0x141cedb90: mov r13, r12
    r13 = v5213;

    // 0x141cedb93: mov r15, r12
    r15 = v5213;

    // 0x141cedb9d: mov rsi, r15
    rsi = v5791;

    // 0x141cedba4: mov r11, r15
    r11 = v5791;

    // 0x141cedbbb: add r12, rax
    r12 = t76;

    // 0x141cedbc8: mov rsi, r13
    rsi = v5780;

    // 0x141cedbd2: mov r14, rsi
    r14 = v5845;

    // 0x141cedbd9: mov r10, rsi
    r10 = v5845;

    // 0x141cedc20: mov rdi, rcx
    rdi = v5955;

    // 0x141cedc34: mov r11, r13
    r11 = v5780;

    // 0x141cedc3e: mov rsi, r11
    rsi = v5981;

    // 0x141cedc45: mov rbx, r11
    rbx = v5981;

    // 0x141cedc7e: mov r11, r13
    r11 = v5780;

    // 0x141cedc88: mov rsi, r11
    rsi = v6071;

    // 0x141cedc8f: mov r14, r11
    r14 = v6071;

    // 0x141cedcd2: mov rcx, r13
    rcx = v5780;

    // 0x141cedcdc: mov rsi, rcx
    rsi = v6181;

    // 0x141cedce3: mov r9, rcx
    r9 = v6181;

    // 0x141cedce6: mov r11, rcx
    r11 = v6181;

    // 0x141cedd04: add r12, r8
    r12 = v5760;

    // 0x141cedd07: mov rax, r9
    rax = v6227;

    // 0x141cedd0a: sub rax, r12
    rax = t77;

    // 0x141cedd17: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3539;

    // 0x141cedd1b: xor rcx, r8
    rcx = v6263;

    // 0x141cedd22: mov rdx, rcx
    rdx = v6274;

    // 0x141cedd29: mov rsi, rcx
    rsi = v6274;

    // 0x141cedd2c: mov r9, rcx
    r9 = v6274;

    // 0x141cedd48: add rcx, rax
    rcx = t78;

    // 0x141cedd70: mov rax, qword ptr [rbp - 0x50]
    rax = v2872;

    // 0x141cedd74: mov r13, qword ptr [rbp - 0x30]
    r13 = v2921;

    // 0x141cedd82: lea r8, [r12 + rcx]
    r8 = v6245;

    // 0x141cedd90: sub r11, r8
    r11 = t79;

    // 0x141cedd9e: sub rsi, r12
    rsi = t80;

    // 0x141cedda1: sub rsi, rcx
    rsi = v6432;

    // 0x141cedda4: sub rsi, r11
    rsi = v6440;

    // 0x141ceddb1: add rax, rsi
    rax = t81;

    // 0x141ceddb4: mov r12, rax
    r12 = v6458;

    // 0x141ceddc1: mov r9, qword ptr [rbp - 0x78]
    r9 = v3032;

    // 0x141ceddc5: mov rsi, r9
    rsi = v6470;

    // 0x141ceddc8: xor rsi, rax
    rsi = t82;

    // 0x141ceddcb: imul rsi, rax
    rsi = t83;

    // 0x141ceddcf: mov rdx, rsi
    rdx = v6481;

    // 0x141ceddd2: shr rdx, 0x3c
    rdx = t84;

    // 0x141ceddd6: mov r10, rsi
    r10 = v6481;

    // 0x141cedddc: shr r10, cl
    r10 = t85;

    // 0x141cedddf: mov ecx, edx
    rcx = t86;

    // 0x141cedde1: shr r10, cl
    r10 = t87;

    // 0x141cedde4: xor r10, rsi
    r10 = t88;

    // 0x141cedde7: imul r10, rax
    r10 = t89;

    // 0x141ceddeb: mov rax, r9
    rax = v6470;

    // 0x141ceddf8: xor rax, rbx
    rax = t90;

    // 0x141ceddfb: imul rax, rbx
    rax = t91;

    // 0x141ceddff: mov rdx, rax
    rdx = v6537;

    // 0x141cede02: shr rdx, 0x3c
    rdx = t92;

    // 0x141cede06: mov rsi, rax
    rsi = v6537;

    // 0x141cede0f: shr rsi, cl
    rsi = t93;

    // 0x141cede12: mov ecx, edx
    rcx = t94;

    // 0x141cede14: shr rsi, cl
    rsi = t95;

    // 0x141cede17: xor rsi, rax
    rsi = t96;

    // 0x141cede1a: imul rsi, rbx
    rsi = t97;

    // 0x141cede1e: mov rax, qword ptr [rbp - 0x58]
    rax = v4025;

    // 0x141cede34: xor rsi, r10
    rsi = t98;

    // 0x141cede47: sete r12b
    r12 = t99;

    // 0x141cede59: mov rsi, r9
    rsi = v6470;

    // 0x141cede5c: xor rsi, rdi
    rsi = t100;

    // 0x141cede5f: imul rsi, rdi
    rsi = t101;

    // 0x141cede63: mov rdx, rsi
    rdx = v6667;

    // 0x141cede66: shr rdx, 0x3c
    rdx = t102;

    // 0x141cede6a: mov r14, rsi
    r14 = v6667;

    // 0x141cede73: shr r14, cl
    r14 = t103;

    // 0x141cede76: mov ecx, edx
    rcx = t104;

    // 0x141cede78: shr r14, cl
    r14 = t105;

    // 0x141cede7b: xor r14, rsi
    r14 = t106;

    // 0x141cede7e: imul r14, rdi
    r14 = t107;

    // 0x141cede82: xor r14, r10
    r14 = t108;

    // 0x141cede94: sete cl
    rcx = t109;

    // 0x141cede97: mov r15d, ecx
    r15 = t110;

    // 0x141cedeaa: mov rdx, r9
    rdx = v6470;

    // 0x141cedead: mov rdi, r9
    rdi = v6470;

    // 0x141cedeb0: xor rdx, rbx
    rdx = t111;

    // 0x141cedeb3: imul rdx, rbx
    rdx = t112;

    // 0x141cedeb7: mov r9, rdx
    r9 = v6763;

    // 0x141cedeba: shr r9, 0x3c
    r9 = t113;

    // 0x141cedebe: mov r14, rdx
    r14 = v6763;

    // 0x141cedec3: shr r14, cl
    r14 = t114;

    // 0x141cedec6: mov ecx, r9d
    rcx = t115;

    // 0x141cedec9: shr r14, cl
    r14 = t116;

    // 0x141ceded3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4169;

    // 0x141cededa: mov r9, qword ptr [rbp - 0x90]
    r9 = v4368;

    // 0x141cedee5: xor r14, rdx
    r14 = t117;

    // 0x141cedee8: imul r14, rbx
    r14 = t118;

    // 0x141cedeec: mov ebx, r12d
    rbx = t119;

    // 0x141cedeef: and bl, r15b
    rbx = t120;

    // 0x141cedef2: and bl, r13b
    rbx = t121;

    // 0x141cedef5: xor r14, r10
    r14 = t122;

    // 0x141cedf07: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4965;

    // 0x141cedf0b: mov r15, qword ptr [rcx + rsi]
    r15 = v6801;

    // 0x141cedf0f: mov r14, rsi
    r14 = v6797;

    // 0x141cedf12: sete dl
    rdx = t123;

    // 0x141cedf15: mov r12d, edx
    r12 = t124;

    // 0x141cedf22: xor rdi, rsi
    rdi = t125;

    // 0x141cedf25: imul rdi, rsi
    rdi = t126;

    // 0x141cedf29: mov rax, rdi
    rax = v6886;

    // 0x141cedf2c: shr rax, 0x3c
    rax = t127;

    // 0x141cedf30: mov rdx, rdi
    rdx = v6886;

    // 0x141cedf36: shr rdx, cl
    rdx = t128;

    // 0x141cedf39: mov ecx, eax
    rcx = t129;

    // 0x141cedf3b: shr rdx, cl
    rdx = t130;

    // 0x141cedf3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4982;

    // 0x141cedf46: xor rdx, rdi
    rdx = t131;

    // 0x141cedf49: imul rdx, rsi
    rdx = t132;

    // 0x141cedf4d: xor rdx, r10
    rdx = t133;

    // 0x141cedf57: mov rcx, rdx
    rcx = v6944;

    // 0x141cedf5a: sub rcx, qword ptr [rbp - 0x158]
    rcx = t134;

    // 0x141cedf61: sub rcx, qword ptr [rbp - 0x148]
    rcx = v6964;

    // 0x141cedf68: sub rcx, r11
    rcx = v6972;

    // 0x141cedf6b: mov rax, qword ptr [rbp - 0x150]
    rax = v6604;

    // 0x141cedf72: sub rcx, rax
    rcx = v6980;

    // 0x141cedf7f: add rdx, rcx
    rdx = t135;

    // 0x141cedf82: add r8, qword ptr [rbp - 0x80]
    r8 = t136;

    // 0x141cedf86: add r8, r11
    r8 = v7008;

    // 0x141cedf89: add r8, rax
    r8 = v7016;

    // 0x141cedf96: add rcx, r8
    rcx = t137;

    // 0x141cedfa2: mov r11d, r12d
    r11 = t124;

    // 0x141cedfb3: mov r9, rax
    r9 = v7060;

    // 0x141cedfb6: add rcx, rdx
    rcx = v7034;

    // 0x141cedfbd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6348;

    // 0x141cedfc4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2844;

    // 0x141cedfeb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4004;

    // 0x141cedff2: add rdi, qword ptr [rbp - 0xa0]
    rdi = t138;

    // 0x141cee000: add rax, r8
    rax = v7094;

    // 0x141cee00d: imul rcx, r8
    rcx = t139;

    // 0x141cee011: add rcx, rsi
    rcx = v7143;

    // 0x141cee019: add rax, rcx
    rax = v7133;

    // 0x141cee01c: sub rsi, rcx
    rsi = v7108;

    // 0x141cee01f: mov r12, qword ptr [rbp - 0x50]
    r12 = v2872;

    // 0x141cee02c: mov rdx, rdi
    rdx = v7114;

    // 0x141cee02f: shr rdx, cl
    rdx = t140;

    // 0x141cee032: mov rcx, rsi
    rcx = v7167;

    // 0x141cee035: sub rcx, r8
    rcx = t141;

    // 0x141cee038: add rcx, rdx
    rcx = t142;

    // 0x141cee03b: mov r10, qword ptr [rbp - 0x58]
    r10 = v6586;

    // 0x141cee043: add rax, rcx
    rax = v7159;

    // 0x141cee046: sub rsi, rcx
    rsi = v7167;

    // 0x141cee051: add rsi, rax
    rsi = v7227;

    // 0x141cee05b: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3723;

    // 0x141cee069: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2891;

    // 0x141cee070: or rdi, r9
    rdi = v7286;

    // 0x141cee073: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v3965;

    // 0x141cee07d: or rbx, rax
    rbx = v7297;

    // 0x141cee080: mov rax, qword ptr [rbp - 0x180]
    rax = v4997;

    // 0x141cee087: mov rax, qword ptr [rax + r14]
    rax = v6868;

    // 0x141cee08b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2857;

    // 0x141cee092: sub rcx, rax
    rcx = t143;

    // 0x141cee095: imul rcx, rbx
    rcx = v7317;

    // 0x141cee099: add rcx, rax
    rcx = t144;

    // 0x141cee0b0: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5177;

    // 0x141cee0b7: or rcx, rax
    rcx = v7368;

    // 0x141cee0ba: mov rax, qword ptr [rbp - 0x168]
    rax = v5539;

    // 0x141cee0c4: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5665;

    // 0x141cee0d2: or rdx, rax
    rdx = v7388;

    // 0x141cee0d5: mov eax, dword ptr [rbp - 0x10c]
    rax = t145;

    // 0x141cee0de: mov rsi, r13
    rsi = v6383;

    // 0x141cee0e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6643;

    // 0x141cee0e5: and ecx, r11d
    rcx = t146;

    // 0x141cee0fe: or rdx, rcx
    rdx = v7395;

    // 0x141cee101: or rdx, rax
    rdx = v7462;

    // 0x141cee104: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3978;

    // 0x141cee115: or r11, rdx
    r11 = v7469;

    // 0x141cee122: imul rcx, r11
    rcx = v7499;

    // 0x141cee130: mov rax, r11
    rax = v7492;

    // 0x141cee133: mul rdx
    rax = v7505;

    // 0x141cee136: add rdx, rcx
    rdx = v7501;

    // 0x141cee153: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3019;

    // 0x141cee15e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3006;

    // 0x141cee173: add rdx, r8
    rdx = v7550;

    // 0x141cee176: add rdx, rcx
    rdx = v7544;

    // 0x141cee18b: or rdx, rdi
    rdx = v7288;

    // 0x141cee18e: mov rax, qword ptr [rbp - 0x78]
    rax = v3032;

    // 0x141cee192: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3149;

    // 0x141cee199: sub rax, rcx
    rax = t147;

    // 0x141cee19c: or rdx, r10
    rdx = v7610;

    // 0x141cee19f: imul rdx, rax
    rdx = v7621;

    // 0x141cee1a3: add rdx, rcx
    rdx = t148;

    // 0x141cee1b4: imul rcx, r11
    rcx = v7659;

    // 0x141cee1c2: mov rax, r11
    rax = v7492;

    // 0x141cee1c5: mul rdx
    rax = v7665;

    // 0x141cee1c8: add rdx, rcx
    rdx = v7661;

    // 0x141cee1e5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3071;

    // 0x141cee1f0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3058;

    // 0x141cee205: add rdx, rdi
    rdx = v7710;

    // 0x141cee208: add rdx, rcx
    rdx = v7704;

    // 0x141cee212: mov rax, qword ptr [rbp - 0x188]
    rax = v5012;

    // 0x141cee219: mov r8, r14
    r8 = v6870;

    // 0x141cee21c: mov rax, qword ptr [rax + r14]
    rax = v6868;

    // 0x141cee220: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3097;

    // 0x141cee227: sub rcx, rax
    rcx = t149;

    // 0x141cee22a: imul rcx, rbx
    rcx = v7765;

    // 0x141cee22e: add rcx, rax
    rcx = t150;

    // 0x141cee238: mov rax, qword ptr [rbp - 0xf8]
    rax = v3110;

    // 0x141cee242: imul rax, rbx
    rax = v7798;

    // 0x141cee25a: imul rcx, r11
    rcx = v7829;

    // 0x141cee268: mov rax, r11
    rax = v7492;

    // 0x141cee26b: mul rdx
    rax = v7835;

    // 0x141cee26e: mov r14, rax
    r14 = v7839;

    // 0x141cee271: add rdx, rcx
    rdx = v7831;

    // 0x141cee28e: mov rax, qword ptr [rbp - 0x190]
    rax = v4650;

    // 0x141cee295: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5027;

    // 0x141cee2aa: mov rax, r14
    rax = v7856;

    // 0x141cee2cc: mov rax, qword ptr [rbp - 0x88]
    rax = v3175;

    // 0x141cee2fb: mov rsi, r12
    rsi = v7987;

    // 0x141cee302: mov r12d, dword ptr [rbp - 0x110]
    r12 = t124;

    // 0x141cee309: and r12b, byte ptr [rbp - 0x98]
    r12 = t151;

    // 0x141cee31e: add rcx, qword ptr [rbp - 0x90]
    rcx = t152;

    // 0x141cee336: mov r13d, ecx
    r13 = t153;

    // 0x141cee339: sub r13b, r8b
    r13 = t154;

    // 0x141cee345: sub r13b, al
    r13 = t154;

    // 0x141cee360: sub r13b, al
    r13 = t154;

    // 0x141cee363: add r13b, 0x93
    r13 = t155;

    // 0x141cee36f: mov eax, r13d
    rax = t156;

    // 0x141cee372: mul r12b
    rax = t157;

    // 0x141cee375: mov r13d, eax
    r13 = t158;

    // 0x141cee397: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3123;

    // 0x141cee3a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v7903;

    // 0x141cee3a6: add r9, rax
    r9 = v8204;

    // 0x141cee3a9: add r9, rdi
    r9 = v8198;

    // 0x141cee3be: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7114;

    // 0x141cee3c5: and r9d, r11d
    r9 = t159;

    // 0x141cee3c8: mov rax, qword ptr [rbp - 0x48]
    rax = v6415;

    // 0x141cee3cc: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v3162;

    // 0x141cee3f3: add rdi, r11
    rdi = v8264;

    // 0x141cee3f6: mov rax, r14
    rax = v8278;

    // 0x141cee3f9: sub rax, r11
    rax = t160;

    // 0x141cee3fc: add rax, r9
    rax = t161;

    // 0x141cee404: add rdi, rax
    rdi = v8282;

    // 0x141cee407: sub r14, rax
    r14 = v8278;

    // 0x141cee40f: add r14, rdi
    r14 = v8312;

    // 0x141cee41a: mov r10d, ecx
    r10 = t162;

    // 0x141cee41d: shr r10d, 8
    r10 = t163;

    // 0x141cee421: sub r10b, r8b
    r10 = t164;

    // 0x141cee42f: sub r10b, al
    r10 = t164;

    // 0x141cee440: mov r15, qword ptr [rbp - 0x50]
    r15 = v7987;

    // 0x141cee44a: sub r10b, al
    r10 = t164;

    // 0x141cee44d: add r10b, 0x2c
    r10 = t165;

    // 0x141cee451: mov eax, r10d
    rax = t166;

    // 0x141cee454: mul r12b
    rax = t167;

    // 0x141cee465: mov r11, rdx
    r11 = v8108;

    // 0x141cee46c: mov rax, qword ptr [rbp - 0x88]
    rax = v3175;

    // 0x141cee485: mov rax, qword ptr [rbp - 0x100]
    rax = v3084;

    // 0x141cee48c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x141cee4a3: mov r13b, byte ptr [rbp - 0xa0]
    r13 = t168;

    // 0x141cee4aa: mov eax, r13d
    rax = t169;

    // 0x141cee4ad: mul bl
    rax = t170;

    // 0x141cee4af: mov r8d, eax
    r8 = t171;

    // 0x141cee4b6: mov r12b, byte ptr [rbp - 0x28]
    r12 = t151;

    // 0x141cee4ba: mov eax, r12d
    rax = t172;

    // 0x141cee4bd: mul bl
    rax = t173;

    // 0x141cee4bf: mov r10d, eax
    r10 = t174;

    // 0x141cee4c2: add r10b, r8b
    r10 = t175;

    // 0x141cee4c5: mov al, 0x97
    rax = t176;

    // 0x141cee4c7: sub al, r10b
    rax = t176;

    // 0x141cee4ca: mul r9b
    rax = t173;

    // 0x141cee4cd: mov r8d, eax
    r8 = t177;

    // 0x141cee4d0: add r8b, r10b
    r8 = t178;

    // 0x141cee4d3: mov al, 0xd9
    rax = t179;

    // 0x141cee4d5: sub al, r8b
    rax = t179;

    // 0x141cee4e0: mul r15b
    rax = t173;

    // 0x141cee4e3: mov r15d, eax
    r15 = t180;

    // 0x141cee4e6: mov eax, r13d
    rax = t181;

    // 0x141cee4e9: mul bl
    rax = t182;

    // 0x141cee4eb: mov ebx, eax
    rbx = t183;

    // 0x141cee4ed: mov r10b, 0x57
    r10 = t184;

    // 0x141cee4f0: sub r10b, al
    r10 = t184;

    // 0x141cee4f3: mov eax, r12d
    rax = t185;

    // 0x141cee4f6: mul r10b
    rax = t186;

    // 0x141cee4f9: mov r13d, eax
    r13 = t187;

    // 0x141cee4fc: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x141cee503: mov rax, qword ptr [rbp - 0x70]
    rax = v7073;

    // 0x141cee50b: mov rax, qword ptr [rbp - 0xa8]
    rax = v7258;

    // 0x141cee517: mov rax, qword ptr [rbp - 0xe8]
    rax = v7329;

    // 0x141cee523: mov rax, qword ptr [rbp - 0xb8]
    rax = v7578;

    // 0x141cee52f: mov rax, qword ptr [rbp - 0xc0]
    rax = v7554;

    // 0x141cee53b: mov rax, qword ptr [rbp - 0x78]
    rax = v7640;

    // 0x141cee547: mov rax, qword ptr [rbp - 0xd0]
    rax = v7738;

    // 0x141cee556: mov rax, qword ptr [rbp - 0xd8]
    rax = v7714;

    // 0x141cee565: mov rax, qword ptr [rbp - 0xf0]
    rax = v7777;

    // 0x141cee574: mov rax, qword ptr [rbp - 0xf8]
    rax = v7810;

    // 0x141cee583: mov rax, qword ptr [rbp - 0x18]
    rax = v8218;

    // 0x141cee58f: mov rax, qword ptr [rbp - 0xc8]
    rax = v7902;

    // 0x141cee5b6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8510;

    // 0x141cee5c4: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v5438;

    // 0x141cee5e2: mov r11, qword ptr [rbp - 0x198]
    r11 = v5955;

    // 0x141cee5fd: mov r9, qword ptr [rbp - 0x128]
    r9 = v5353;

    // 0x141cee612: sub rsi, rdi
    rsi = v8945;

    // 0x141cee619: add rsi, rdi
    rsi = v8941;

    // 0x141cee626: sub rdi, rsi
    rdi = v8967;

    // 0x141cee62d: shr rcx, 0x10
    rcx = t188;

    // 0x141cee631: sub rcx, rsi
    rcx = v8981;

    // 0x141cee634: add rsi, rdi
    rsi = v8977;

    // 0x141cee637: sub rcx, rdi
    rcx = v8988;

    // 0x141cee644: sub rdi, rsi
    rdi = v9012;

    // 0x141cee647: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7350;

    // 0x141cee652: sub rcx, rdi
    rcx = v9004;

    // 0x141cee655: add rcx, rax
    rcx = t189;

    // 0x141cee65d: add rdi, rsi
    rdi = v8996;

    // 0x141cee66a: add rax, rdi
    rax = v9056;

    // 0x141cee66d: add rax, rcx
    rax = v9058;

    // 0x141cee6a4: sub rcx, rax
    rcx = v9114;

    // 0x141cee6ab: add rcx, rax
    rcx = v9110;

    // 0x141cee6b8: sub rax, rcx
    rax = v9136;

    // 0x141cee6bf: add rax, rcx
    rax = v9128;

    // 0x141cee6cc: sub rdx, rax
    rdx = v9158;

    // 0x141cee6d9: add rcx, rax
    rcx = v9168;

    // 0x141cee6e0: mov r9, r14
    r9 = v9022;

    // 0x141cee6e3: add rcx, rdx
    rcx = v9170;

    // 0x141cee6e6: add r15b, r8b
    r15 = t190;

    // 0x141cee6e9: add r15b, 0xde
    r15 = t191;

    // 0x141cee6f5: add r13b, bl
    r13 = t192;

    // 0x141cee709: mov r13, qword ptr [rbp - 0x50]
    r13 = v7987;

    // 0x141cee73b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2831;

    // 0x141cee778: sub rdi, rax
    rdi = v9330;

    // 0x141cee790: mov r11, rdx
    r11 = v9378;

    // 0x141cee79a: sub r11, r10
    r11 = v9395;

    // 0x141cee7a1: add r10, rax
    r10 = v9340;

    // 0x141cee7ae: add r9, r10
    r9 = v9423;

    // 0x141cee7b1: add r9, r11
    r9 = v9425;

    // 0x141cee7b4: mov r15b, byte ptr [rbp - 0x28]
    r15 = t190;

    // 0x141cee7b8: mov eax, r15d
    rax = t193;

    // 0x141cee7bb: mul cl
    rax = t194;

    // 0x141cee7bd: mov ebx, eax
    rbx = t195;

    // 0x141cee7bf: mov al, 0xfd
    rax = t196;

    // 0x141cee7c1: sub al, bl
    rax = t196;

    // 0x141cee7c7: mul r11b
    rax = t194;

    // 0x141cee7ca: mov edi, eax
    rdi = t197;

    // 0x141cee7cc: add dil, bl
    rdi = t198;

    // 0x141cee7cf: mov al, 4
    rax = t199;

    // 0x141cee7d1: sub al, dil
    rax = t199;

    // 0x141cee7d4: mov r10, r13
    r10 = v9254;

    // 0x141cee7d7: mul r10b
    rax = t194;

    // 0x141cee7da: add al, dil
    rax = t200;

    // 0x141cee7dd: add al, 0xe6
    rax = t201;

    // 0x141cee7ef: mov eax, r15d
    rax = t202;

    // 0x141cee7f2: mul r8b
    rax = t203;

    // 0x141cee7f5: mov ecx, eax
    rcx = t204;

    // 0x141cee7f7: mov al, 1
    rax = t205;

    // 0x141cee7f9: sub al, cl
    rax = t205;

    // 0x141cee7ff: mul r11b
    rax = t203;

    // 0x141cee804: add cl, al
    rcx = t206;

    // 0x141cee80e: mov r8, r13
    r8 = v9254;

    // 0x141cee811: add cl, al
    rcx = t206;

    // 0x141cee813: add cl, 0x41
    rcx = t207;

    // 0x141cee840: mov rcx, rsi
    rcx = v9354;

    // 0x141cee88a: mov rax, rdi
    rax = v9638;

    // 0x141cee8b0: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v5138;

    // 0x141cee8b7: imul rax, rcx
    rax = t208;

    // 0x141cee8c5: imul rdx, rcx
    rdx = t209;

    // 0x141cee8d3: add rcx, rdx
    rcx = t210;

    // 0x141cee8de: sub rdx, rcx
    rdx = v9796;

    // 0x141cee8eb: add rsi, rdx
    rsi = t211;

    // 0x141cee8f6: sub rdx, rsi
    rdx = v9814;

    // 0x141cee903: add rdi, rdx
    rdi = t212;

    // 0x141cee90e: sub rdx, rdi
    rdx = v9836;

    // 0x141cee91b: add r8, rdx
    r8 = t213;

    // 0x141cee923: sub rdx, r8
    rdx = v9858;

    // 0x141cee930: add r9, rdx
    r9 = t214;

    // 0x141cee938: sub rdx, r9
    rdx = v9880;

    // 0x141cee945: add r10, rdx
    r10 = t215;

    // 0x141cee94d: add rax, qword ptr [rbp - 0x100]
    rax = t216;

    // 0x141cee954: add rax, rcx
    rax = v9924;

    // 0x141cee957: add rax, rsi
    rax = v9932;

    // 0x141cee95a: add rax, rdi
    rax = v9940;

    // 0x141cee95d: add rax, r8
    rax = v9948;

    // 0x141cee960: add rax, r9
    rax = v9956;

    // 0x141cee963: add rax, r10
    rax = v9964;

    // 0x141cee966: add rax, qword ptr [r12]
    rax = t217;

    // 0x141cee974: add rcx, rax
    rcx = t218;

    // 0x141cee97e: pop rbp
    rbp = v2057;

    // 0x141a5498c: mov rbp, rsp
    rbp = v10011;

    // 0x141a54996: mov rax, qword ptr [r12]
    rax = v8686;

    // 0x141a549a1: mov rax, qword ptr [r12 + 8]
    rax = v8699;

    // 0x141a549aa: mov rax, qword ptr [r12 + 0x30]
    rax = v8712;

    // 0x141a549b3: mov rax, qword ptr [r12 + 0x88]
    rax = v8751;

    // 0x141a549c2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141a54a14: mov rsi, rax
    rsi = v10085;

    // 0x141a54a17: sub rsi, r8
    rsi = t219;

    // 0x141a54a1a: add rcx, rsi
    rcx = t220;

    // 0x141a54a27: add rdx, rcx
    rdx = t221;

    // 0x141a54a2a: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141a54a32: imul rdx, r15
    rdx = v10169;

    // 0x141a54a36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141a54a45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8803;

    // 0x141a54a54: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141a54a63: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141a54a72: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8332;

    // 0x141a54abc: mov r9, rdx
    r9 = v10287;

    // 0x141a54ace: mov r10, r9
    r10 = v10326;

    // 0x141a54ad5: or rdi, r10
    rdi = v10293;

    // 0x141a54b04: add rdi, r9
    rdi = v10399;

    // 0x141a54b14: add r9, rsi
    r9 = t222;

    // 0x141a54b21: add r10, r9
    r10 = t223;

    // 0x141a54b24: imul rdi, r15
    rdi = v10407;

    // 0x141a54b2d: imul r10, r15
    r10 = v10434;

    // 0x141a54b43: add rdi, rsi
    rdi = t224;

    // 0x141a54b50: add r9, rdi
    r9 = t225;

    // 0x141a54b6d: imul r9, r15
    r9 = v10476;

    // 0x141a54b82: add rdi, rsi
    rdi = t226;

    // 0x141a54b8f: add rsi, rdi
    rsi = t227;

    // 0x141a54b92: imul rsi, r15
    rsi = v10537;

    // 0x141a54b96: mov r13, r15
    r13 = v10136;

    // 0x141a54ba8: mov r9, r8
    r9 = v10147;

    // 0x141a54c0b: mov r15, r9
    r15 = v10568;

    // 0x141a54c0e: mov rdi, r8
    rdi = v10656;

    // 0x141a54c11: imul rdi, r10
    rdi = v10669;

    // 0x141a54c15: add r11, rax
    r11 = t228;

    // 0x141a54c25: add r9, r11
    r9 = t229;

    // 0x141a54c28: sub r9, rdi
    r9 = t230;

    // 0x141a54c35: add rbx, r9
    rbx = t231;

    // 0x141a54c3b: imul rbx, r13
    rbx = v10714;

    // 0x141a54c4d: mov rdi, r8
    rdi = v10745;

    // 0x141a54c65: mov r9, rdi
    r9 = v10793;

    // 0x141a54c6c: or rbx, r9
    rbx = v10749;

    // 0x141a54c6f: mov r9, r8
    r9 = v10745;

    // 0x141a54c93: add rbx, rcx
    rbx = v10866;

    // 0x141a54cc4: add rax, r10
    rax = t232;

    // 0x141a54cc7: neg rax
    rax = t233;

    // 0x141a54cca: lea rcx, [rax + rbp]
    rcx = t234;

    // 0x141a54cce: add rcx, -0x158
    rcx = t235;

    // 0x141a54cdf: add r8, rcx
    r8 = t236;

    // 0x141a54ce2: imul rbx, r13
    rbx = v10874;

    // 0x141a54cf5: mov r15, rax
    r15 = v10969;

    // 0x141a54cf8: xor r15, rbx
    r15 = v10971;

    // 0x141a54cff: mov rdx, r15
    rdx = v10982;

    // 0x141a54d11: mov r14, r15
    r14 = v10982;

    // 0x141a54d36: mov r12, rax
    r12 = v10969;

    // 0x141a54d39: xor r12, r15
    r12 = v11043;

    // 0x141a54d40: mov rdx, r12
    rdx = v11065;

    // 0x141a54d47: mov rbx, r12
    rbx = v11065;

    // 0x141a54d51: shr rbx, cl
    rbx = v11082;

    // 0x141a54d75: mov r12, rax
    r12 = v10969;

    // 0x141a54d7f: xor r12, r14
    r12 = v11125;

    // 0x141a54d86: mov rdx, r12
    rdx = v11147;

    // 0x141a54d8d: mov r13, r12
    r13 = v11147;

    // 0x141a54db9: imul r9, qword ptr [rbp - 0x10]
    r9 = v10901;

    // 0x141a54dd2: xor rax, r15
    rax = v11242;

    // 0x141a54dd9: mov rdx, rax
    rdx = v11251;

    // 0x141a54de0: mov r13, rax
    r13 = v11251;

    // 0x141a54e0f: add r10, r11
    r10 = t237;

    // 0x141a54e12: sub r10, rdi
    r10 = t238;

    // 0x141a54e15: sub r10, r9
    r10 = t239;

    // 0x141a54e22: add rcx, r10
    rcx = t240;

    // 0x141a54e29: mov r10, rax
    r10 = v11316;

    // 0x141a54e30: add rcx, r8
    rcx = v11349;

    // 0x141a54e3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v10549;

    // 0x141a54e41: imul rcx, r11
    rcx = v11374;

    // 0x141a54e45: add rdi, rcx
    rdi = t241;

    // 0x141a54e60: mov r8, qword ptr [rbp - 0x48]
    r8 = v10087;

    // 0x141a54e67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10177;

    // 0x141a54e89: mov rcx, rsi
    rcx = v11427;

    // 0x141a54eaa: add rax, rdx
    rax = v11487;

    // 0x141a54ead: mov r12, rax
    r12 = v11499;

    // 0x141a54ec7: mov r10, r14
    r10 = v11414;

    // 0x141a54eca: xor r10, rdi
    r10 = v11518;

    // 0x141a54ed1: mov rsi, r10
    rsi = v11529;

    // 0x141a54edb: mov rbx, r8
    rbx = v11418;

    // 0x141a54ee4: mov r9, r10
    r9 = v11529;

    // 0x141a54f1a: mov r10, r14
    r10 = v11414;

    // 0x141a54f1d: xor r10, rax
    r10 = v11621;

    // 0x141a54f24: mov rsi, r10
    rsi = v11632;

    // 0x141a54f2b: mov rdi, r10
    rdi = v11632;

    // 0x141a54f59: mov r10, r14
    r10 = v11414;

    // 0x141a54f5c: mov r8, r14
    r8 = v11414;

    // 0x141a54f5f: xor r10, r9
    r10 = v11693;

    // 0x141a54f66: mov rsi, r10
    rsi = v11706;

    // 0x141a54f6d: mov r14, r10
    r14 = v11706;

    // 0x141a54f9b: mov r14, r8
    r14 = v11697;

    // 0x141a54fa5: xor r14, r9
    r14 = v11766;

    // 0x141a54fac: mov rsi, r14
    rsi = v11788;

    // 0x141a54fb3: mov r15, r14
    r15 = v11788;

    // 0x141a54fd7: imul r12, r11
    r12 = v11507;

    // 0x141a54ff3: mov r14, r8
    r14 = v11697;

    // 0x141a54ff6: xor r14, r10
    r14 = v11879;

    // 0x141a54ffd: mov rsi, r14
    rsi = v11890;

    // 0x141a55004: mov r15, r14
    r15 = v11890;

    // 0x141a55039: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10274;

    // 0x141a55040: mov r14, r15
    r14 = v11962;

    // 0x141a5504a: mov rsi, r14
    rsi = v11973;

    // 0x141a55059: mov rdi, r14
    rdi = v11973;

    // 0x141a55063: shr rdi, cl
    rdi = v12007;

    // 0x141a5507e: mov r10, r15
    r10 = v11962;

    // 0x141a55088: mov rsi, r10
    rsi = v12056;

    // 0x141a5508f: mov rax, r10
    rax = v12056;

    // 0x141a550a5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10656;

    // 0x141a550bc: sub r14, r8
    r14 = v12122;

    // 0x141a550cd: imul r14, rcx
    r14 = v12143;

    // 0x141a550f7: mov r10, r15
    r10 = v11962;

    // 0x141a550fa: mov r11, r15
    r11 = v11962;

    // 0x141a55104: mov rsi, r10
    rsi = v12204;

    // 0x141a5510b: mov r15, r10
    r15 = v12204;

    // 0x141a5514d: mov r10, r11
    r10 = v12195;

    // 0x141a55157: mov rsi, r10
    rsi = v12304;

    // 0x141a5515e: mov r15, r10
    r15 = v12304;

    // 0x141a551ae: mov r9, r11
    r9 = v12195;

    // 0x141a551b8: mov rsi, r9
    rsi = v12427;

    // 0x141a551bf: mov r10, r9
    r10 = v12427;

    // 0x141a551dd: lea r13, [r8 + r14]
    r13 = v12151;

    // 0x141a551e1: mov rax, r10
    rax = v12471;

    // 0x141a551f4: mov rdi, rcx
    rdi = v12503;

    // 0x141a55201: mov r8, qword ptr [rbp - 0x40]
    r8 = v10059;

    // 0x141a55205: mov r10, r8
    r10 = v12515;

    // 0x141a55208: xor r10, r9
    r10 = t242;

    // 0x141a5520b: imul r10, r9
    r10 = t243;

    // 0x141a5520f: mov rsi, r10
    rsi = v12526;

    // 0x141a55212: shr rsi, 0x3c
    rsi = t244;

    // 0x141a55216: mov rax, r10
    rax = v12526;

    // 0x141a5521b: shr rax, cl
    rax = t245;

    // 0x141a5521e: mov ecx, esi
    rcx = t246;

    // 0x141a55220: shr rax, cl
    rax = t247;

    // 0x141a55223: xor rax, r10
    rax = t248;

    // 0x141a55226: imul rax, r9
    rax = t249;

    // 0x141a55234: mov r10, r8
    r10 = v12515;

    // 0x141a55237: xor r10, r9
    r10 = t250;

    // 0x141a5523a: imul r10, r9
    r10 = t251;

    // 0x141a5523e: mov rsi, r10
    rsi = v12582;

    // 0x141a55241: shr rsi, 0x3c
    rsi = t252;

    // 0x141a55245: mov r15, r10
    r15 = v12582;

    // 0x141a5524a: shr r15, cl
    r15 = t253;

    // 0x141a5524d: mov ecx, esi
    rcx = t254;

    // 0x141a5524f: shr r15, cl
    r15 = t255;

    // 0x141a55252: xor r15, r10
    r15 = t256;

    // 0x141a55255: imul r15, r9
    r15 = t257;

    // 0x141a55259: xor r15, rax
    r15 = t258;

    // 0x141a55266: xor r9, r15
    r9 = t259;

    // 0x141a55273: mov r15, r8
    r15 = v12515;

    // 0x141a55276: xor r15, r10
    r15 = t260;

    // 0x141a55279: imul r15, r10
    r15 = t261;

    // 0x141a5527d: mov rsi, r15
    rsi = v12654;

    // 0x141a55280: shr rsi, 0x3c
    rsi = t262;

    // 0x141a55284: mov r12, r15
    r12 = v12654;

    // 0x141a55289: shr r12, cl
    r12 = t263;

    // 0x141a5528c: mov ecx, esi
    rcx = t264;

    // 0x141a5528e: shr r12, cl
    r12 = t265;

    // 0x141a55291: xor r12, r15
    r12 = t266;

    // 0x141a55294: imul r12, r10
    r12 = t267;

    // 0x141a55298: xor r12, rax
    r12 = t268;

    // 0x141a552a5: xor rcx, r12
    rcx = t269;

    // 0x141a552a8: mov r12, rdi
    r12 = v12511;

    // 0x141a552b3: or rcx, r9
    rcx = t270;

    // 0x141a552b6: sete r9b
    r9 = t271;

    // 0x141a552ba: and r9b, byte ptr [rbp - 0x10]
    r9 = t272;

    // 0x141a552c8: mov r11, r8
    r11 = v12515;

    // 0x141a552cb: xor r11, r10
    r11 = t273;

    // 0x141a552ce: imul r11, r10
    r11 = t274;

    // 0x141a552d2: mov rsi, r11
    rsi = v12759;

    // 0x141a552d5: shr rsi, 0x3c
    rsi = t275;

    // 0x141a552d9: mov r15, r11
    r15 = v12759;

    // 0x141a552de: shr r15, cl
    r15 = t276;

    // 0x141a552e1: mov ecx, esi
    rcx = t277;

    // 0x141a552e3: shr r15, cl
    r15 = t278;

    // 0x141a552e6: xor r15, r11
    r15 = t279;

    // 0x141a552e9: imul r15, r10
    r15 = t280;

    // 0x141a552ed: xor r15, rax
    r15 = t281;

    // 0x141a55302: sete sil
    rsi = t282;

    // 0x141a55306: movzx ecx, r9b
    rcx = t283;

    // 0x141a5530a: and esi, ecx
    rsi = t284;

    // 0x141a5530c: mov rdi, rsi
    rdi = v12830;

    // 0x141a5531d: mov r10, r8
    r10 = v12515;

    // 0x141a55320: xor r10, r9
    r10 = t285;

    // 0x141a55323: imul r10, r9
    r10 = t286;

    // 0x141a55327: mov rsi, r10
    rsi = v12861;

    // 0x141a5532a: shr rsi, 0x3c
    rsi = t287;

    // 0x141a5532e: mov r8, r10
    r8 = v12861;

    // 0x141a55333: shr r8, cl
    r8 = t288;

    // 0x141a55336: mov ecx, esi
    rcx = t289;

    // 0x141a55338: shr r8, cl
    r8 = t290;

    // 0x141a5533b: xor r8, r10
    r8 = t291;

    // 0x141a5533e: imul r8, r9
    r8 = t292;

    // 0x141a55342: xor r8, rax
    r8 = t293;

    // 0x141a5534c: add r13, r12
    r13 = v12489;

    // 0x141a5534f: mov rax, r8
    rax = v12906;

    // 0x141a55352: sub rax, r13
    rax = t294;

    // 0x141a5535f: add r11, rax
    r11 = t295;

    // 0x141a55362: imul r11, rdi
    r11 = t296;

    // 0x141a55377: sub r9, r11
    r9 = t297;

    // 0x141a55384: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10969;

    // 0x141a5538b: xor rsi, rax
    rsi = v12985;

    // 0x141a55392: mov rdx, rsi
    rdx = v12996;

    // 0x141a55399: mov rdi, rsi
    rdi = v12996;

    // 0x141a5539c: mov r8b, byte ptr [rbp - 1]
    r8 = t298;

    // 0x141a553a0: mov ecx, r8d
    rcx = t299;

    // 0x141a553bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v10549;

    // 0x141a553ce: imul r9, rax
    r9 = v12977;

    // 0x141a553d6: mov rcx, rdi
    rcx = v13043;

    // 0x141a553dc: sub rcx, r11
    rcx = t300;

    // 0x141a553df: sub rcx, r9
    rcx = t301;

    // 0x141a553ec: add r13, rcx
    r13 = t302;

    // 0x141a553f9: mov r12, qword ptr [rbp - 0xb0]
    r12 = v10196;

    // 0x141a55400: mov rbx, r12
    rbx = v13138;

    // 0x141a55403: xor rbx, rsi
    rbx = v13136;

    // 0x141a5540a: mov rdx, rbx
    rdx = v13149;

    // 0x141a55411: mov r9, rbx
    r9 = v13149;

    // 0x141a55414: mov ecx, r8d
    rcx = t303;

    // 0x141a55417: mov edi, r8d
    rdi = t304;

    // 0x141a55433: mov r15, r12
    r15 = v13138;

    // 0x141a55436: xor r15, rbx
    r15 = v13197;

    // 0x141a5543d: mov rdx, r15
    rdx = v13208;

    // 0x141a55444: mov rsi, r15
    rsi = v13208;

    // 0x141a55447: mov ecx, r8d
    rcx = t305;

    // 0x141a55459: mov rax, qword ptr [rbp - 0x28]
    rax = v11316;

    // 0x141a5545d: mov r8, r10
    r8 = v13061;

    // 0x141a5548a: mov rax, r12
    rax = v13138;

    // 0x141a5548d: mov r15, r12
    r15 = v13138;

    // 0x141a55490: xor r15, r9
    r15 = v13305;

    // 0x141a55497: mov rdx, r15
    rdx = v13318;

    // 0x141a5549e: mov r12, r15
    r12 = v13318;

    // 0x141a554a1: mov ecx, edi
    rcx = t304;

    // 0x141a554a3: mov r10d, edi
    r10 = t304;

    // 0x141a554d9: mov r15, rax
    r15 = v13307;

    // 0x141a554dc: mov rdi, rax
    rdi = v13307;

    // 0x141a554df: xor r15, r9
    r15 = v13397;

    // 0x141a554e6: mov rdx, r15
    rdx = v13410;

    // 0x141a554ed: mov r12, r15
    r12 = v13410;

    // 0x141a554f0: mov ecx, r10d
    rcx = t304;

    // 0x141a55502: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11591;

    // 0x141a55506: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11848;

    // 0x141a55534: xor rdi, r9
    rdi = v13497;

    // 0x141a5553b: mov rdx, rdi
    rdx = v13506;

    // 0x141a55542: mov r12, rdi
    r12 = v13506;

    // 0x141a55545: mov ecx, r10d
    rcx = t304;

    // 0x141a55563: sub r12, r11
    r12 = t306;

    // 0x141a55566: mov rdi, qword ptr [rbp - 0x58]
    rdi = v13085;

    // 0x141a5556a: sub r12, rdi
    r12 = t307;

    // 0x141a5556d: sub r12, r13
    r12 = v13589;

    // 0x141a5557a: add rcx, r12
    rcx = t308;

    // 0x141a5557d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10033;

    // 0x141a55584: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12030;

    // 0x141a5558b: add rdx, rsi
    rdx = v13615;

    // 0x141a55592: add r14, rdx
    r14 = t309;

    // 0x141a55595: add r14, qword ptr [rbp - 0x68]
    r14 = v13638;

    // 0x141a55599: add r14, r11
    r14 = t310;

    // 0x141a5559c: add r14, rdi
    r14 = t311;

    // 0x141a5559f: add r14, r13
    r14 = v13662;

    // 0x141a555ac: add rdx, r14
    rdx = t312;

    // 0x141a555af: mov rdi, rax
    rdi = v13546;

    // 0x141a555ba: add rdx, rcx
    rdx = v13680;

    // 0x141a555c1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10087;

    // 0x141a555c9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11697;

    // 0x141a555d0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10046;

    // 0x141a555d4: sub rdx, rsi
    rdx = v13732;

    // 0x141a555df: mov r8, qword ptr [rbp - 0x28]
    r8 = v13257;

    // 0x141a555e3: or r8, rdi
    r8 = v13688;

    // 0x141a555e6: mov rax, qword ptr [rbp - 0x88]
    rax = v10106;

    // 0x141a555ed: or rax, r9
    rax = v13744;

    // 0x141a555f4: or rax, r8
    rax = v13753;

    // 0x141a555ff: mov rdi, rax
    rdi = v13798;

    // 0x141a5560f: mov rbx, rcx
    rbx = v13724;

    // 0x141a55612: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10059;

    // 0x141a55616: sub rdx, rax
    rdx = t313;

    // 0x141a55623: add rcx, rdx
    rcx = t314;

    // 0x141a55626: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10626;

    // 0x141a5562a: or rdx, r9
    rdx = v13744;

    // 0x141a5562d: mov r12, qword ptr [rbp - 0x20]
    r12 = v13072;

    // 0x141a55631: or rdx, r12
    rdx = v13844;

    // 0x141a55634: or rdx, qword ptr [rbp - 0x10]
    rdx = t315;

    // 0x141a55638: or rdx, qword ptr [rbp - 0x78]
    rdx = v13853;

    // 0x141a5563c: or rdx, r8
    rdx = v13860;

    // 0x141a5563f: imul rdx, rcx
    rdx = t316;

    // 0x141a55650: add rcx, rdx
    rcx = t317;

    // 0x141a55657: add rdi, rsi
    rdi = v13730;

    // 0x141a55661: mov r11, qword ptr [rbp - 0xa8]
    r11 = v10969;

    // 0x141a55708: mov r14, qword ptr [rbp - 0x90]
    r14 = v10072;

    // 0x141a5570f: sub rax, r14
    rax = t318;

    // 0x141a5571c: mov rbx, r11
    rbx = v13926;

    // 0x141a5571f: xor rbx, rdi
    rbx = v14179;

    // 0x141a55726: mov rdx, rbx
    rdx = v14190;

    // 0x141a5572d: mov r15, rbx
    r15 = v14190;

    // 0x141a55748: add r9, rax
    r9 = t319;

    // 0x141a55752: mov rdi, r15
    rdi = v14242;

    // 0x141a55763: mov rbx, r11
    rbx = v13926;

    // 0x141a55766: xor rbx, rax
    rbx = v14259;

    // 0x141a5576d: mov rdx, rbx
    rdx = v14270;

    // 0x141a55774: mov r15, rbx
    r15 = v14270;

    // 0x141a55790: add r9, r13
    r9 = t320;

    // 0x141a55793: imul r9, r12
    r9 = v14323;

    // 0x141a55797: add r14, r9
    r14 = t321;

    // 0x141a557a1: mov r14, rdi
    r14 = v14246;

    // 0x141a55825: mov r11, qword ptr [rbp - 0x128]
    r11 = v8684;

    // 0x141a5582c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13705;

    // 0x141a55833: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13907;

    // 0x141a5583e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13888;

    // 0x141a5584d: sete sil
    rsi = t322;

    // 0x141a55851: and sil, dl
    rsi = t322;

    // 0x141a55854: or sil, bl
    rsi = t322;

    // 0x141a55857: xor sil, cl
    rsi = t323;

    // 0x141a55893: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14335;

    // 0x141a5589a: sub rcx, rdx
    rcx = t324;

    // 0x141a558a7: add rax, rcx
    rax = t325;

    // 0x141a558af: add rdx, rax
    rdx = v14711;

    // 0x141a558b2: add rax, r9
    rax = v14331;

    // 0x141a558b5: neg rax
    rax = t326;

    // 0x141a558b8: mov r12, qword ptr [rbp - 0x38]
    r12 = v13546;

    // 0x141a558c0: add rax, rdx
    rax = v14735;

    // 0x141a558ca: mov r9, qword ptr [rbp - 0x20]
    r9 = v13072;

    // 0x141a558ce: mov rax, r9
    rax = v14784;

    // 0x141a558d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v12830;

    // 0x141a558dc: or rax, r8
    rax = t327;

    // 0x141a558df: or rax, qword ptr [rbp - 0x78]
    rax = v14797;

    // 0x141a558e3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13753;

    // 0x141a558e7: or rax, rdi
    rax = v14804;

    // 0x141a558fc: imul rcx, rax
    rcx = t328;

    // 0x141a55900: add rcx, qword ptr [rbp - 0xd0]
    rcx = t329;

    // 0x141a5590e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12379;

    // 0x141a5591c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v12271;

    // 0x141a55930: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v10261;

    // 0x141a55949: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10196;

    // 0x141a55950: add rsi, rdx
    rsi = v14884;

    // 0x141a55953: mov r14, qword ptr [rbp - 0x50]
    r14 = v10626;

    // 0x141a55957: or r14, r8
    r14 = v14795;

    // 0x141a5595e: mov r10, rbx
    r10 = v14867;

    // 0x141a55961: or r10, r14
    r10 = t330;

    // 0x141a55964: imul r10, rsi
    r10 = t331;

    // 0x141a55968: add rcx, r10
    rcx = t332;

    // 0x141a5596b: mov r8, qword ptr [rbp - 0x130]
    r8 = v10745;

    // 0x141a55972: add rdx, r8
    rdx = v14884;

    // 0x141a55975: sub rdx, r10
    rdx = t333;

    // 0x141a55978: sub rsi, r10
    rsi = t334;

    // 0x141a5597b: imul rdx, r9
    rdx = v14949;

    // 0x141a5597f: mov r14, r9
    r14 = v14784;

    // 0x141a55982: add rcx, rdx
    rcx = t335;

    // 0x141a55985: sub rsi, rdx
    rsi = t336;

    // 0x141a5598c: add rsi, rcx
    rsi = v14971;

    // 0x141a55996: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10209;

    // 0x141a5599d: sub rcx, r8
    rcx = v15010;

    // 0x141a559a0: imul rcx, rax
    rcx = t337;

    // 0x141a559a4: add rcx, r8
    rcx = v15020;

    // 0x141a559bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10087;

    // 0x141a559e5: mov r8, qword ptr [rbp - 0x140]
    r8 = v10222;

    // 0x141a559ec: mov rsi, r8
    rsi = v15096;

    // 0x141a559ef: and rsi, 0xffffffffffffff00
    rsi = t338;

    // 0x141a55a02: or rdi, rsi
    rdi = t339;

    // 0x141a55a05: sub rsi, r8
    rsi = t340;

    // 0x141a55a08: mov r9, r8
    r9 = v15096;

    // 0x141a55a0f: add rsi, r8
    rsi = t341;

    // 0x141a55a1c: imul r8, rdi
    r8 = t342;

    // 0x141a55a20: imul rsi, r14
    rsi = v15143;

    // 0x141a55a24: mov rdi, r9
    rdi = v15139;

    // 0x141a55a27: add rdi, rsi
    rdi = t343;

    // 0x141a55a2a: sub r8, rdi
    r8 = t344;

    // 0x141a55a2d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13257;

    // 0x141a55a35: add rdi, r8
    rdi = v15163;

    // 0x141a55a38: add r8, rsi
    r8 = v15157;

    // 0x141a55a3b: neg r8
    r8 = t345;

    // 0x141a55a42: add r8, rdi
    r8 = v15185;

    // 0x141a55a4c: mov r12, qword ptr [rbp - 0x78]
    r12 = v12398;

    // 0x141a55a50: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13744;

    // 0x141a55a54: or rsi, r12
    rsi = v15232;

    // 0x141a55a57: or rsi, qword ptr [rbp - 0x50]
    rsi = v14900;

    // 0x141a55a5b: mov r9, qword ptr [rbp - 0x148]
    r9 = v10248;

    // 0x141a55a62: mov rdi, qword ptr [rbp - 0x150]
    rdi = v10235;

    // 0x141a55a69: sub rdi, r9
    rdi = t346;

    // 0x141a55a6c: imul rsi, rdi
    rsi = t347;

    // 0x141a55a70: sub rdi, rsi
    rdi = t348;

    // 0x141a55a73: add rsi, r9
    rsi = t349;

    // 0x141a55a76: sub r13, rsi
    r13 = t350;

    // 0x141a55a79: imul r13, r14
    r13 = v15282;

    // 0x141a55a7d: add rsi, r13
    rsi = t351;

    // 0x141a55a80: sub rdi, r13
    rdi = t352;

    // 0x141a55a88: add rdi, rsi
    rdi = v15294;

    // 0x141a55a96: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11697;

    // 0x141a55a9d: sub rax, rdi
    rax = v15333;

    // 0x141a55aad: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v12104;

    // 0x141a55ab4: imul rsi, rbx
    rsi = v15353;

    // 0x141a55ab8: add rsi, rdi
    rsi = v15363;

    // 0x141a55acc: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10033;

    // 0x141a55ad3: mov rdi, r8
    rdi = v15385;

    // 0x141a55ad6: sub rdi, rsi
    rdi = t353;

    // 0x141a55ad9: add rax, rdi
    rax = t354;

    // 0x141a55adc: add rdi, qword ptr [rbp - 0x100]
    rdi = t355;

    // 0x141a55ae7: mov r14, r12
    r14 = v15232;

    // 0x141a55aed: add rsi, rax
    rsi = v15367;

    // 0x141a55af0: sub r9, rax
    r9 = v15419;

    // 0x141a55af3: sub rdi, rax
    rdi = v15405;

    // 0x141a55af6: mov r15, qword ptr [rbp - 0x10]
    r15 = v12830;

    // 0x141a55afa: imul r9, r15
    r9 = t356;

    // 0x141a55afe: add rsi, r9
    rsi = t357;

    // 0x141a55b01: sub rdi, r9
    rdi = t358;

    // 0x141a55b0e: add rax, rdi
    rax = t359;

    // 0x141a55b15: mov r12, rcx
    r12 = v15179;

    // 0x141a55b18: add rax, rsi
    rax = v15457;

    // 0x141a55b22: mov r9, qword ptr [rbp - 0xe0]
    r9 = v10183;

    // 0x141a55b3c: imul rax, rbx
    rax = v15528;

    // 0x141a55b40: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10261;

    // 0x141a55b4d: mov rdi, rdx
    rdi = v15550;

    // 0x141a55b6d: imul rdx, r15
    rdx = t360;

    // 0x141a55b71: add rcx, rdx
    rcx = t361;

    // 0x141a55b80: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12030;

    // 0x141a55b87: sub rax, rcx
    rax = v15611;

    // 0x141a55b8a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10274;

    // 0x141a55b91: sub rdi, rcx
    rdi = v15623;

    // 0x141a55b9e: add rcx, r8
    rcx = t362;

    // 0x141a55ba1: lea rdx, [r9 + r8]
    rdx = t363;

    // 0x141a55ba5: imul rax, rbx
    rax = v15615;

    // 0x141a55ba9: add rdx, rax
    rdx = t364;

    // 0x141a55bac: sub rdi, rdx
    rdi = t365;

    // 0x141a55bb9: add rdx, rdi
    rdx = t366;

    // 0x141a55bbc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13619;

    // 0x141a55bc0: add rdi, r9
    rdi = t367;

    // 0x141a55bc3: add rdi, rax
    rdi = t368;

    // 0x141a55bd0: add rax, rdi
    rax = t369;

    // 0x141a55bd3: imul rdx, r15
    rdx = t370;

    // 0x141a55bd7: add rax, rdx
    rax = t371;

    // 0x141a55be1: add rcx, qword ptr [rbp - 0x118]
    rcx = t372;

    // 0x141a55bf9: mov rdi, rbx
    rdi = v15361;

    // 0x141a55bfc: imul rax, rbx
    rax = v15745;

    // 0x141a55c0a: imul rdi, rcx
    rdi = v15753;

    // 0x141a55c1f: sub rdi, rcx
    rdi = v15755;

    // 0x141a55c2f: imul rdx, r15
    rdx = t373;

    // 0x141a55c33: sub rdi, rdx
    rdi = t374;

    // 0x141a55c40: add rsi, rdi
    rsi = t375;

    // 0x141a55c43: imul rsi, qword ptr [rbp - 0x20]
    rsi = v15805;

    // 0x141a55c48: sub rdi, rsi
    rdi = t376;

    // 0x141a55c4b: mov r10, rdi
    r10 = v15817;

    // 0x141a55c58: add rdi, r10
    rdi = t377;

    // 0x141a55c5f: sub r10, rdi
    r10 = v15825;

    // 0x141a55c6c: add r8, r10
    r8 = t378;

    // 0x141a55c77: add rax, rcx
    rax = v15863;

    // 0x141a55c7a: add rax, rdx
    rax = t379;

    // 0x141a55c7d: add rax, rsi
    rax = t380;

    // 0x141a55c80: add rax, rdi
    rax = v15887;

    // 0x141a55c83: add rax, r8
    rax = v15895;

    // 0x141a55c90: add rcx, rax
    rcx = t381;

    // 0x141a55c93: add rcx, qword ptr [rbp - 0x18]
    rcx = t382;

    // 0x141a55c97: mov r12, r11
    r12 = v14575;

    // 0x141a55ca1: pop rbp
    rbp = v10006;

    // 0x14042a09c: mov rsp, r12
    rsp = v15929;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14590;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14603;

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
    rsi = v14765;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8790;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14991;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15024;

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
    rbx = v15213;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v16013;

    // 0x1401b0888: mov rdi, rcx
    rdi = v15957;

    // 0x1401b0895: mov rdx, rcx
    rdx = v15957;

    // 0x1401b089c: mov rbx, rdx
    rbx = v16087;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v16087;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v16109;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v16123;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v16140;

    // 0x1401b08d2: xor rcx, rax
    rcx = v16142;

    // 0x1401b08ed: xor r8, rax
    r8 = v16162;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v16177;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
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
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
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
    *(uint8_t*)0x7fff001fee97 = t397;
    *(uint8_t*)0x7fff001fee96 = t398;
    *(uint8_t*)0x7fff001fee95 = t399;
    *(uint8_t*)0x7fff001fee94 = t400;
    *(uint8_t*)0x7fff001fee93 = t401;
    *(uint8_t*)0x7fff001fee92 = t402;
    *(uint8_t*)0x7fff001fee91 = t403;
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
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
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
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t425;
    *(uint8_t*)0x7fff001fef3e = t426;
    *(uint8_t*)0x7fff001fef3d = t427;
    *(uint8_t*)0x7fff001fef3c = t428;
    *(uint8_t*)0x7fff001fef3b = t429;
    *(uint8_t*)0x7fff001fef3a = t430;
    *(uint8_t*)0x7fff001fef39 = t431;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t432;
    *(uint8_t*)0x7fff001fef46 = t433;
    *(uint8_t*)0x7fff001fef45 = t434;
    *(uint8_t*)0x7fff001fef44 = t435;
    *(uint8_t*)0x7fff001fef43 = t436;
    *(uint8_t*)0x7fff001fef42 = t437;
    *(uint8_t*)0x7fff001fef41 = t438;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t439;
    *(uint8_t*)0x7fff001fef66 = t440;
    *(uint8_t*)0x7fff001fef65 = t441;
    *(uint8_t*)0x7fff001fef64 = t442;
    *(uint8_t*)0x7fff001fef63 = t443;
    *(uint8_t*)0x7fff001fef62 = t444;
    *(uint8_t*)0x7fff001fef61 = t445;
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
    *(uint8_t*)0x7fff001fef97 = t446;
    *(uint8_t*)0x7fff001fef96 = t447;
    *(uint8_t*)0x7fff001fef95 = t448;
    *(uint8_t*)0x7fff001fef94 = t449;
    *(uint8_t*)0x7fff001fef93 = t450;
    *(uint8_t*)0x7fff001fef92 = t451;
    *(uint8_t*)0x7fff001fef91 = t452;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t453;
    *(uint8_t*)0x7fff001fef9e = t454;
    *(uint8_t*)0x7fff001fef9d = t455;
    *(uint8_t*)0x7fff001fef9c = t456;
    *(uint8_t*)0x7fff001fef9b = t457;
    *(uint8_t*)0x7fff001fef9a = t458;
    *(uint8_t*)0x7fff001fef99 = t459;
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
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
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

    // 0x1403eee07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f411b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f4129: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f413b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400f414d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400f4162: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141ced1f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ced201: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141ced20a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t467;
    *(uint8_t*)0x7fff001fed8e = t468;
    *(uint8_t*)0x7fff001fed8d = t469;
    *(uint8_t*)0x7fff001fed8c = t470;
    *(uint8_t*)0x7fff001fed8b = t471;
    *(uint8_t*)0x7fff001fed8a = t472;
    *(uint8_t*)0x7fff001fed89 = t473;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x141ced216: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t474;
    *(uint8_t*)0x7fff001fed4e = t475;
    *(uint8_t*)0x7fff001fed4d = t476;
    *(uint8_t*)0x7fff001fed4c = t477;
    *(uint8_t*)0x7fff001fed4b = t478;
    *(uint8_t*)0x7fff001fed4a = t479;
    *(uint8_t*)0x7fff001fed49 = t480;
    *(uint64_t*)0x7fff001fed48 = v2857;

    // 0x141ced239: cmp r15, rax
    *(bytes<0>*)<sym> = 0x559c8ed053f018f7;

    // 0x141ced23f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2891;

    // 0x141ced253: cmp r15, rax
    *(bytes<0>*)<sym> = 0x559c8ed053f018f8;

    // 0x141ced267: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x141ced275: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t481;
    *(uint8_t*)0x7fff001fed96 = t482;
    *(uint8_t*)0x7fff001fed95 = t483;
    *(uint8_t*)0x7fff001fed94 = t484;
    *(uint8_t*)0x7fff001fed93 = t485;
    *(uint8_t*)0x7fff001fed92 = t486;
    *(uint8_t*)0x7fff001fed91 = t487;
    *(uint64_t*)0x7fff001fed90 = v2870;

    // 0x141ced294: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x141ced2a0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t488;
    *(uint8_t*)0x7fff001fedf6 = t489;
    *(uint8_t*)0x7fff001fedf5 = t490;
    *(uint8_t*)0x7fff001fedf4 = t491;
    *(uint8_t*)0x7fff001fedf3 = t492;
    *(uint8_t*)0x7fff001fedf2 = t493;
    *(uint8_t*)0x7fff001fedf1 = t494;
    *(uint64_t*)0x7fff001fedf0 = v2993;

    // 0x141ced2a9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x141ced2b5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x141ced2c4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t495;
    *(uint8_t*)0x7fff001fedbe = t496;
    *(uint8_t*)0x7fff001fedbd = t497;
    *(uint8_t*)0x7fff001fedbc = t498;
    *(uint8_t*)0x7fff001fedbb = t499;
    *(uint8_t*)0x7fff001fedba = t500;
    *(uint8_t*)0x7fff001fedb9 = t501;
    *(uint64_t*)0x7fff001fedb8 = v3032;

    // 0x141ced2d0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3045;

    // 0x141ced2dc: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3058;

    // 0x141ced2eb: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x141ced2fa: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3084;

    // 0x141ced309: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t502;
    *(uint8_t*)0x7fff001fed46 = t503;
    *(uint8_t*)0x7fff001fed45 = t504;
    *(uint8_t*)0x7fff001fed44 = t505;
    *(uint8_t*)0x7fff001fed43 = t506;
    *(uint8_t*)0x7fff001fed42 = t507;
    *(uint8_t*)0x7fff001fed41 = t508;
    *(uint64_t*)0x7fff001fed40 = v3097;

    // 0x141ced318: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3110;

    // 0x141ced327: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3123;

    // 0x141ced336: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3136;

    // 0x141ced345: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t509;
    *(uint8_t*)0x7fff001fed6e = t510;
    *(uint8_t*)0x7fff001fed6d = t511;
    *(uint8_t*)0x7fff001fed6c = t512;
    *(uint8_t*)0x7fff001fed6b = t513;
    *(uint8_t*)0x7fff001fed6a = t514;
    *(uint8_t*)0x7fff001fed69 = t515;
    *(uint64_t*)0x7fff001fed68 = v3149;

    // 0x141ced354: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t516;
    *(uint8_t*)0x7fff001fec3e = t517;
    *(uint8_t*)0x7fff001fec3d = t518;
    *(uint8_t*)0x7fff001fec3c = t519;
    *(uint8_t*)0x7fff001fec3b = t520;
    *(uint8_t*)0x7fff001fec3a = t521;
    *(uint8_t*)0x7fff001fec39 = t522;
    *(uint64_t*)0x7fff001fec38 = v3162;

    // 0x141ced363: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3175;

    // 0x141ced372: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x141ced38d: cmp edi, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced3a7: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced3e9: cmp ebx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced44a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x141ced45a: mov dword ptr [rcx + rsi], edi
    *(uint32_t*)0x7fff001fed28 = 0x9b;

    // 0x141ced519: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x6b5e891989376ade;

    // 0x141ced51f: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3723;

    // 0x141ced535: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3539;

    // 0x141ced565: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3697;

    // 0x141ced577: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x900990822d97aba6;

    // 0x141ced57d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3852;

    // 0x141ced5ae: mov dword ptr [rbp - 0x118], edi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141ced5cc: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa9df3f7106db691f;

    // 0x141ced5d2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3965;

    // 0x141ced5df: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3978;

    // 0x141ced600: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4004;

    // 0x141ced637: mov qword ptr [rax + r10], rcx
    *(uint64_t*)0x7fff001fed28 = v4052;

    // 0x141ced68f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4169;

    // 0x141ced6c0: cmp eax, edi
    *(bytes<0>*)<sym> = 0xffffff65;

    // 0x141ced6df: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced6e5: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced70c: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4368;

    // 0x141ced7b2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4025;

    // 0x141ced7bd: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4547;

    // 0x141ced7c8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4570;

    // 0x141ced80b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xee;
    *(uint8_t*)0x7fff001feca6 = 0x64;
    *(uint8_t*)0x7fff001feca5 = 0xa2;
    *(uint8_t*)0x7fff001feca4 = 0x2d;
    *(uint8_t*)0x7fff001feca3 = 0x79;
    *(uint8_t*)0x7fff001feca2 = 0xe9;
    *(uint8_t*)0x7fff001feca1 = 0xe0;
    *(uint64_t*)0x7fff001feca0 = v4650;

    // 0x141ced842: mov ecx, esi
    *(bytes<0>*)<sym> = t523;

    // 0x141ced86d: mov ecx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x141ced8a3: mov ecx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x141ced8e2: mov ecx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x141ced917: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4965;

    // 0x141ced923: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4982;

    // 0x141ced92b: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4997;

    // 0x141ced936: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5012;

    // 0x141ced941: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5027;

    // 0x141ced973: mov ecx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x141ced98c: cmp r10, rax
    *(bytes<0>*)<sym> = t528;

    // 0x141ced997: and eax, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x141ced999: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t530;
    *(uint8_t*)0x7fff001fec4e = t531;
    *(uint8_t*)0x7fff001fec4d = t532;
    *(uint8_t*)0x7fff001fec4c = t533;
    *(uint8_t*)0x7fff001fec4b = t534;
    *(uint8_t*)0x7fff001fec4a = t535;
    *(uint8_t*)0x7fff001fec49 = t536;
    *(uint64_t*)0x7fff001fec48 = v5138;

    // 0x141ced9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbce2e20fd0613a8b;

    // 0x141ced9b6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5177;

    // 0x141ced9c9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbce2e20fd0613a8c;

    // 0x141ced9f3: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2872;

    // 0x141ceda45: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5353;

    // 0x141ceda4e: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141ceda73: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf50dd09b48f516d9;

    // 0x141ceda7a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5425;

    // 0x141ceda87: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5438;

    // 0x141cedace: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x55e7ed3a476f1aa2;

    // 0x141cedad5: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5539;

    // 0x141cedae1: mov dword ptr [rbp - 0x11c], ecx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141cedb2f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7d6a077ff232e44;

    // 0x141cedb36: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5665;

    // 0x141cedb41: mov dword ptr [rbp - 0x64], edi
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141cedb76: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = 0x2a;
    *(uint8_t*)0x7fff001fec5e = 0xe;
    *(uint8_t*)0x7fff001fec5d = 0x4;
    *(uint8_t*)0x7fff001fec5c = 0x82;
    *(uint8_t*)0x7fff001fec5b = 0x14;
    *(uint8_t*)0x7fff001fec5a = 0xb;
    *(uint8_t*)0x7fff001fec59 = 0x96;
    *(uint64_t*)0x7fff001fec58 = v5742;

    // 0x141cedbf4: mov dword ptr [rbp - 0x114], eax
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141cedbfc: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5905;

    // 0x141cedc1a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x94e0697af8f55dd;

    // 0x141cedc23: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5955;

    // 0x141cedc68: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x10bd9f0a23d90368;

    // 0x141cedc71: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141cedcbd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x846888addcf6f0bc;

    // 0x141cedcc5: mov dword ptr [rbp - 0x5c], ecx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141cedcfd: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x27;
    *(uint8_t*)0x7fff001fec66 = 0x89;
    *(uint8_t*)0x7fff001fec65 = 0x57;
    *(uint8_t*)0x7fff001fec64 = 0x53;
    *(uint8_t*)0x7fff001fec63 = 0xfe;
    *(uint8_t*)0x7fff001fec62 = 0x9f;
    *(uint8_t*)0x7fff001fec61 = 0x79;
    *(uint64_t*)0x7fff001fec60 = v6227;

    // 0x141cedd5e: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6348;

    // 0x141cedd69: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6366;

    // 0x141cedd7b: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t537;
    *(uint8_t*)0x7fff001fecde = t538;
    *(uint8_t*)0x7fff001fecdd = t539;
    *(uint8_t*)0x7fff001fecdc = t540;
    *(uint8_t*)0x7fff001fecdb = t541;
    *(uint8_t*)0x7fff001fecda = t542;
    *(uint8_t*)0x7fff001fecd9 = t543;
    *(uint64_t*)0x7fff001fecd8 = v6245;

    // 0x141cedd96: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6415;

    // 0x141cedddf: mov ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x141cede12: mov ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x141cede25: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6586;

    // 0x141cede2d: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v6604;

    // 0x141cede44: cmp rsi, rax
    *(bytes<0>*)<sym> = t546;

    // 0x141cede4b: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v6643;

    // 0x141cede76: mov ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x141cede91: cmp r14, rdx
    *(bytes<0>*)<sym> = t548;

    // 0x141cede97: mov r15d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x141cede9a: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed24 = t550;
    *(uint32_t*)0x7fff001fed24 = t549;

    // 0x141cedec6: mov ecx, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x141cedee1: mov qword ptr [rcx + rsi], r9
    *(uint64_t*)0x7fff001fed28 = v6801;

    // 0x141cedeec: mov ebx, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x141cedf04: cmp r14, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x141cedf15: mov r12d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x141cedf39: mov ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x141cedf42: mov qword ptr [rcx + r14], r15
    *(uint64_t*)0x7fff001fed28 = v6868;

    // 0x141cedf50: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t556;
    *(uint8_t*)0x7fff001feda6 = t557;
    *(uint8_t*)0x7fff001feda5 = t558;
    *(uint8_t*)0x7fff001feda4 = t559;
    *(uint8_t*)0x7fff001feda3 = t560;
    *(uint8_t*)0x7fff001feda2 = t561;
    *(uint8_t*)0x7fff001feda1 = t562;
    *(uint64_t*)0x7fff001feda0 = v6944;

    // 0x141cedf9c: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141cedfa5: mov dword ptr [rbp - 0x110], r12d
    *(uint32_t*)0x7fff001fed20 = v6874;

    // 0x141cedfb9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t563;
    *(uint8_t*)0x7fff001fedc6 = t564;
    *(uint8_t*)0x7fff001fedc5 = t565;
    *(uint8_t*)0x7fff001fedc4 = t566;
    *(uint8_t*)0x7fff001fedc3 = t567;
    *(uint8_t*)0x7fff001fedc2 = t568;
    *(uint8_t*)0x7fff001fedc1 = t569;
    *(uint64_t*)0x7fff001fedc0 = v7073;

    // 0x141cedff9: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t570;
    *(uint8_t*)0x7fff001fed56 = t571;
    *(uint8_t*)0x7fff001fed55 = t572;
    *(uint8_t*)0x7fff001fed54 = t573;
    *(uint8_t*)0x7fff001fed53 = t574;
    *(uint8_t*)0x7fff001fed52 = t575;
    *(uint8_t*)0x7fff001fed51 = t576;
    *(uint64_t*)0x7fff001fed50 = v7114;

    // 0x141cee049: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7071;

    // 0x141cee054: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v7258;

    // 0x141cee09c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t584;
    *(uint8_t*)0x7fff001fed4e = t585;
    *(uint8_t*)0x7fff001fed4d = t586;
    *(uint8_t*)0x7fff001fed4c = t587;
    *(uint8_t*)0x7fff001fed4b = t588;
    *(uint8_t*)0x7fff001fed4a = t589;
    *(uint8_t*)0x7fff001fed49 = t590;
    *(uint64_t*)0x7fff001fed48 = v7329;

    // 0x141cee0a9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7350;

    // 0x141cee0d5: mov eax, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t549;

    // 0x141cee0e5: and ecx, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x141cee0ea: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7424;

    // 0x141cee16c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v7554;

    // 0x141cee179: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7578;

    // 0x141cee1a6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t592;
    *(uint8_t*)0x7fff001fedbe = t593;
    *(uint8_t*)0x7fff001fedbd = t594;
    *(uint8_t*)0x7fff001fedbc = t595;
    *(uint8_t*)0x7fff001fedbb = t596;
    *(uint8_t*)0x7fff001fedba = t597;
    *(uint8_t*)0x7fff001fedb9 = t598;
    *(uint64_t*)0x7fff001fedb8 = v7640;

    // 0x141cee1fe: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7714;

    // 0x141cee20b: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v7738;

    // 0x141cee231: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t599;
    *(uint8_t*)0x7fff001fed46 = t600;
    *(uint8_t*)0x7fff001fed45 = t601;
    *(uint8_t*)0x7fff001fed44 = t602;
    *(uint8_t*)0x7fff001fed43 = t603;
    *(uint8_t*)0x7fff001fed42 = t604;
    *(uint8_t*)0x7fff001fed41 = t605;
    *(uint64_t*)0x7fff001fed40 = v7777;

    // 0x141cee249: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7810;

    // 0x141cee299: mov qword ptr [rcx + r8], rax
    *(uint64_t*)0x7fff001fed28 = v7874;

    // 0x141cee2b4: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7902;

    // 0x141cee2bb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7903;

    // 0x141cee2fe: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v7987;

    // 0x141cee32e: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141cee336: mov r13d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141cee341: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141cee36f: mov eax, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x141cee375: mov r13d, eax
    *(bytes<0>*)<sym> = t608;

    // 0x141cee3ac: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8218;

    // 0x141cee3c5: and r9d, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x141cee41a: mov r10d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141cee41d: shr r10d, 8
    *(bytes<0>*)<sym> = t610;

    // 0x141cee451: mov eax, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x141cee477: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x51741c6183;

    // 0x141cee47e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8510;

    // 0x141cee4aa: mov eax, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x141cee4af: mov r8d, eax
    *(bytes<0>*)<sym> = t613;

    // 0x141cee4ba: mov eax, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x141cee4bf: mov r10d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x141cee4cd: mov r8d, eax
    *(bytes<0>*)<sym> = t616;

    // 0x141cee4e3: mov r15d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x141cee4e6: mov eax, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x141cee4eb: mov ebx, eax
    *(bytes<0>*)<sym> = t618;

    // 0x141cee4f3: mov eax, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x141cee4f9: mov r13d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x141cee507: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t620;
    *(uint8_t*)0x7fff001fee46 = t621;
    *(uint8_t*)0x7fff001fee45 = t622;
    *(uint8_t*)0x7fff001fee44 = t623;
    *(uint8_t*)0x7fff001fee43 = t624;
    *(uint8_t*)0x7fff001fee42 = t625;
    *(uint8_t*)0x7fff001fee41 = t626;
    *(uint64_t*)0x7fff001fee40 = v8686;

    // 0x141cee512: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v8699;

    // 0x141cee51e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v8712;

    // 0x141cee52a: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8725;

    // 0x141cee536: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8738;

    // 0x141cee53f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t641;
    *(uint8_t*)0x7fff001feece = t642;
    *(uint8_t*)0x7fff001feecd = t643;
    *(uint8_t*)0x7fff001feecc = t644;
    *(uint8_t*)0x7fff001feecb = t645;
    *(uint8_t*)0x7fff001feeca = t646;
    *(uint8_t*)0x7fff001feec9 = t647;
    *(uint64_t*)0x7fff001feec8 = v8751;

    // 0x141cee54e: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8764;

    // 0x141cee55d: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8777;

    // 0x141cee56c: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t648;
    *(uint8_t*)0x7fff001fef2e = t649;
    *(uint8_t*)0x7fff001fef2d = t650;
    *(uint8_t*)0x7fff001fef2c = t651;
    *(uint8_t*)0x7fff001fef2b = t652;
    *(uint8_t*)0x7fff001fef2a = t653;
    *(uint8_t*)0x7fff001fef29 = t654;
    *(uint64_t*)0x7fff001fef28 = v8790;

    // 0x141cee57b: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8803;

    // 0x141cee587: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8816;

    // 0x141cee596: mov qword ptr [r12 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8829;

    // 0x141cee59e: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v8332;

    // 0x141cee670: mov dword ptr [r12 + 0x19a], eax
    *(uint32_t*)0x7fff001fefda = 0x838fc96f;

    // 0x141cee67c: mov word ptr [r12 + 0x19e], ax
    *(uint16_t*)0x7fff001fefde = 0x33d6;

    // 0x141cee71c: mov dword ptr [r12 + 0x1a2], ecx
    *(uint32_t*)0x7fff001fefe2 = 0xe7b5deb;

    // 0x141cee728: mov word ptr [r12 + 0x1a6], cx
    *(uint16_t*)0x7fff001fefe6 = 0xe553;

    // 0x141cee7b8: mov eax, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x141cee7bd: mov ebx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x141cee7ca: mov edi, eax
    *(bytes<0>*)<sym> = t664;

    // 0x141cee7ef: mov eax, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x141cee7f5: mov ecx, eax
    *(bytes<0>*)<sym> = t665;

    // 0x141cee81e: mov dword ptr [r12 + 0x1aa], r9d
    *(uint32_t*)0x7fff001fefea = 0x1d42391a;

    // 0x141cee82a: mov word ptr [r12 + 0x1ae], r9w
    *(uint16_t*)0x7fff001fefee = 0xda72;

    // 0x141cee895: mov word ptr [r12 + 0x1b6], di
    *(uint16_t*)0x7fff001feff6 = 0xc315;

    // 0x141cee89e: mov dword ptr [r12 + 0x1b2], eax
    *(uint32_t*)0x7fff001feff2 = 0x60365b78;

    // 0x141a5498b: push rbp
    *(uint8_t*)0x7fff001fee37 = t666;
    *(uint8_t*)0x7fff001fee36 = t667;
    *(uint8_t*)0x7fff001fee35 = t668;
    *(uint8_t*)0x7fff001fee34 = t669;
    *(uint8_t*)0x7fff001fee33 = t670;
    *(uint8_t*)0x7fff001fee32 = t671;
    *(uint8_t*)0x7fff001fee31 = t672;
    *(uint64_t*)0x7fff001fee30 = v10006;

    // 0x141a5499a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t673;
    *(uint8_t*)0x7fff001fed4e = t674;
    *(uint8_t*)0x7fff001fed4d = t675;
    *(uint8_t*)0x7fff001fed4c = t676;
    *(uint8_t*)0x7fff001fed4b = t677;
    *(uint8_t*)0x7fff001fed4a = t678;
    *(uint8_t*)0x7fff001fed49 = t679;
    *(uint64_t*)0x7fff001fed48 = v10033;

    // 0x141a549a6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t680;
    *(uint8_t*)0x7fff001fee06 = t681;
    *(uint8_t*)0x7fff001fee05 = t682;
    *(uint8_t*)0x7fff001fee04 = t683;
    *(uint8_t*)0x7fff001fee03 = t684;
    *(uint8_t*)0x7fff001fee02 = t685;
    *(uint8_t*)0x7fff001fee01 = t686;
    *(uint64_t*)0x7fff001fee00 = v10046;

    // 0x141a549af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t687;
    *(uint8_t*)0x7fff001fedf6 = t688;
    *(uint8_t*)0x7fff001fedf5 = t689;
    *(uint8_t*)0x7fff001fedf4 = t690;
    *(uint8_t*)0x7fff001fedf3 = t691;
    *(uint8_t*)0x7fff001fedf2 = t692;
    *(uint8_t*)0x7fff001fedf1 = t693;
    *(uint64_t*)0x7fff001fedf0 = v10059;

    // 0x141a549bb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t694;
    *(uint8_t*)0x7fff001feda6 = t695;
    *(uint8_t*)0x7fff001feda5 = t696;
    *(uint8_t*)0x7fff001feda4 = t697;
    *(uint8_t*)0x7fff001feda3 = t698;
    *(uint8_t*)0x7fff001feda2 = t699;
    *(uint8_t*)0x7fff001feda1 = t700;
    *(uint64_t*)0x7fff001feda0 = v10072;

    // 0x141a549de: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb7;

    // 0x141a549e5: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10106;

    // 0x141a549f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2218ab257d4c2eb8;

    // 0x141a54a3e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v10183;

    // 0x141a54a4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10196;

    // 0x141a54a5c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t701;
    *(uint8_t*)0x7fff001fecfe = t702;
    *(uint8_t*)0x7fff001fecfd = t703;
    *(uint8_t*)0x7fff001fecfc = t704;
    *(uint8_t*)0x7fff001fecfb = t705;
    *(uint8_t*)0x7fff001fecfa = t706;
    *(uint8_t*)0x7fff001fecf9 = t707;
    *(uint64_t*)0x7fff001fecf8 = v10209;

    // 0x141a54a6b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t708;
    *(uint8_t*)0x7fff001fecf6 = t709;
    *(uint8_t*)0x7fff001fecf5 = t710;
    *(uint8_t*)0x7fff001fecf4 = t711;
    *(uint8_t*)0x7fff001fecf3 = t712;
    *(uint8_t*)0x7fff001fecf2 = t713;
    *(uint8_t*)0x7fff001fecf1 = t714;
    *(uint64_t*)0x7fff001fecf0 = v10222;

    // 0x141a54a7a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t715;
    *(uint8_t*)0x7fff001fece6 = t716;
    *(uint8_t*)0x7fff001fece5 = t717;
    *(uint8_t*)0x7fff001fece4 = t718;
    *(uint8_t*)0x7fff001fece3 = t719;
    *(uint8_t*)0x7fff001fece2 = t720;
    *(uint8_t*)0x7fff001fece1 = t721;
    *(uint64_t*)0x7fff001fece0 = v10235;

    // 0x141a54a89: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x33;
    *(uint8_t*)0x7fff001fecee = 0xd6;
    *(uint8_t*)0x7fff001feced = 0x83;
    *(uint8_t*)0x7fff001fecec = 0x8f;
    *(uint8_t*)0x7fff001feceb = 0xc9;
    *(uint8_t*)0x7fff001fecea = 0x6f;
    *(uint8_t*)0x7fff001fece9 = 0xd4;
    *(uint64_t*)0x7fff001fece8 = v10248;

    // 0x141a54a98: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xe5;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0xe;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0xeb;
    *(uint8_t*)0x7fff001fed59 = 0xa2;
    *(uint64_t*)0x7fff001fed58 = v10261;

    // 0x141a54aa7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xda;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0x42;
    *(uint8_t*)0x7fff001fed73 = 0x39;
    *(uint8_t*)0x7fff001fed72 = 0x1a;
    *(uint8_t*)0x7fff001fed71 = 0x41;
    *(uint64_t*)0x7fff001fed70 = v10274;

    // 0x141a54ac5: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54adc: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54b31: mov word ptr [r10 + r8], di
    *(uint8_t*)0x3d1 = 0x0;
    *(uint8_t*)0x3d0 = 0x0;
    *(uint16_t*)0x3d0 = 0x0;

    // 0x141a54b71: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x5c;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x3f;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x3f;
    *(uint8_t*)0x251 = 0x0;
    *(uint64_t*)0x250 = v10495;

    // 0x141a54bab: mov word ptr [rsi + r8], di
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint16_t*)0x258 = 0x0;

    // 0x141a54bba: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v10177;

    // 0x141a54bc2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x49;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x9c;
    *(uint8_t*)0x7fff001fed64 = 0xa7;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0x56;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v10588;

    // 0x141a54be4: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e60819;

    // 0x141a54beb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10626;

    // 0x141a54bfc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4d77a026a1e6081a;

    // 0x141a54c03: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10656;

    // 0x141a54c3f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v10549;

    // 0x141a54c50: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10745;

    // 0x141a54c5d: cmp ebx, 0x1a
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54c76: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a54cc0: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0x15;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x36;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x78;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v10087;

    // 0x141a54d2f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v8684;

    // 0x141a54d78: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10969;

    // 0x141a54d92: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141a54da8: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11105;

    // 0x141a54e01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4f415bca0193e8f4;

    // 0x141a54e2c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v11316;

    // 0x141a54f05: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11591;

    // 0x141a54f9e: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11697;

    // 0x141a54fdb: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v11848;

    // 0x141a55028: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcd84037ad8d6fd06;

    // 0x141a550ab: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12104;

    // 0x141a550bf: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12030;

    // 0x141a550e6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12178;

    // 0x141a55135: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12271;

    // 0x141a55184: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4ad405c23b34aab8;

    // 0x141a5518b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12379;

    // 0x141a551a0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12398;

    // 0x141a551d6: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xae;
    *(uint8_t*)0x7fff001fed16 = 0x98;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0xe8;
    *(uint8_t*)0x7fff001fed13 = 0x91;
    *(uint8_t*)0x7fff001fed12 = 0xa1;
    *(uint8_t*)0x7fff001fed11 = 0x13;
    *(uint64_t*)0x7fff001fed10 = v12471;

    // 0x141a5521e: mov ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x141a5524d: mov ecx, esi
    *(bytes<0>*)<sym> = t723;

    // 0x141a5528c: mov ecx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x141a552af: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v12717;

    // 0x141a552e1: mov ecx, esi
    *(bytes<0>*)<sym> = t725;

    // 0x141a552fa: cmp r15, rcx
    *(bytes<0>*)<sym> = t726;

    // 0x141a55306: movzx ecx, r9b
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x141a5530a: and esi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x141a5530f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t730;
    *(uint8_t*)0x7fff001fee26 = t731;
    *(uint8_t*)0x7fff001fee25 = t732;
    *(uint8_t*)0x7fff001fee24 = t733;
    *(uint8_t*)0x7fff001fee23 = t734;
    *(uint8_t*)0x7fff001fee22 = t735;
    *(uint8_t*)0x7fff001fee21 = t736;
    *(uint64_t*)0x7fff001fee20 = v12830;

    // 0x141a55336: mov ecx, esi
    *(bytes<0>*)<sym> = t737;

    // 0x141a55345: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t738;
    *(uint8_t*)0x7fff001fed1e = t739;
    *(uint8_t*)0x7fff001fed1d = t740;
    *(uint8_t*)0x7fff001fed1c = t741;
    *(uint8_t*)0x7fff001fed1b = t742;
    *(uint8_t*)0x7fff001fed1a = t743;
    *(uint8_t*)0x7fff001fed19 = t744;
    *(uint64_t*)0x7fff001fed18 = v12906;

    // 0x141a55366: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v12924;

    // 0x141a553a0: mov ecx, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141a553b6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xcf;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xae;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x96;
    *(uint8_t*)0x7fff001fed32 = 0x9b;
    *(uint8_t*)0x7fff001fed31 = 0xa0;
    *(uint64_t*)0x7fff001fed30 = v13043;

    // 0x141a553ca: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13072;

    // 0x141a553d2: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t746;
    *(uint8_t*)0x7fff001fedde = t747;
    *(uint8_t*)0x7fff001feddd = t748;
    *(uint8_t*)0x7fff001feddc = t749;
    *(uint8_t*)0x7fff001feddb = t750;
    *(uint8_t*)0x7fff001fedda = t751;
    *(uint8_t*)0x7fff001fedd9 = t752;
    *(uint64_t*)0x7fff001fedd8 = v13085;

    // 0x141a55414: mov ecx, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141a55417: mov edi, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141a55447: mov ecx, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141a55463: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13257;

    // 0x141a5547a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1d4c424764d153f4;

    // 0x141a554c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfd3f6717f32a89c6;

    // 0x141a5550a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v13445;

    // 0x141a55524: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4f157168081299b8;

    // 0x141a5558e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t753;
    *(uint8_t*)0x7fff001fedc6 = t754;
    *(uint8_t*)0x7fff001fedc5 = t755;
    *(uint8_t*)0x7fff001fedc4 = t756;
    *(uint8_t*)0x7fff001fedc3 = t757;
    *(uint8_t*)0x7fff001fedc2 = t758;
    *(uint8_t*)0x7fff001fedc1 = t759;
    *(uint64_t*)0x7fff001fedc0 = v13619;

    // 0x141a555b2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13546;

    // 0x141a555bd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t760;
    *(uint8_t*)0x7fff001fee1e = t761;
    *(uint8_t*)0x7fff001fee1d = t762;
    *(uint8_t*)0x7fff001fee1c = t763;
    *(uint8_t*)0x7fff001fee1b = t764;
    *(uint8_t*)0x7fff001fee1a = t765;
    *(uint8_t*)0x7fff001fee19 = t766;
    *(uint64_t*)0x7fff001fee18 = v13705;

    // 0x141a555f0: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13744;

    // 0x141a555f7: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13753;

    // 0x141a55653: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t767;
    *(uint8_t*)0x7fff001fedd6 = t768;
    *(uint8_t*)0x7fff001fedd5 = t769;
    *(uint8_t*)0x7fff001fedd4 = t770;
    *(uint8_t*)0x7fff001fedd3 = t771;
    *(uint8_t*)0x7fff001fedd2 = t772;
    *(uint8_t*)0x7fff001fedd1 = t773;
    *(uint64_t*)0x7fff001fedd0 = v13888;

    // 0x141a5565a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13907;

    // 0x141a5566d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141a55687: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141a5568a: cmp al, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556b2: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a556d6: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141a556dc: test cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a55755: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x6d;
    *(uint8_t*)0x7fff001fedf6 = 0x4a;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xe5;
    *(uint8_t*)0x7fff001fedf3 = 0x6a;
    *(uint8_t*)0x7fff001fedf2 = 0x2c;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v14242;

    // 0x141a5579a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t774;
    *(uint8_t*)0x7fff001feda6 = t775;
    *(uint8_t*)0x7fff001feda5 = t776;
    *(uint8_t*)0x7fff001feda4 = t777;
    *(uint8_t*)0x7fff001feda3 = t778;
    *(uint8_t*)0x7fff001feda2 = t779;
    *(uint8_t*)0x7fff001feda1 = t780;
    *(uint64_t*)0x7fff001feda0 = v14335;

    // 0x141a557c7: cmp byte ptr [rbp - 2], bl
    *(bytes<0>*)<sym> = 0xec;

    // 0x141a557eb: cmp byte ptr [rbp - 3], r8b
    *(bytes<0>*)<sym> = 0xf5;

    // 0x141a557f3: test dl, 0x1f
    *(bytes<0>*)<sym> = 0xb;

    // 0x141a55821: cmp byte ptr [rbp - 0x58], r10b
    *(bytes<0>*)<sym> = 0xe9;

    // 0x141a55830: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v14577;

    // 0x141a5583a: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14590;

    // 0x141a55842: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t788;
    *(uint8_t*)0x7fff001fee76 = t789;
    *(uint8_t*)0x7fff001fee75 = t790;
    *(uint8_t*)0x7fff001fee74 = t791;
    *(uint8_t*)0x7fff001fee73 = t792;
    *(uint8_t*)0x7fff001fee72 = t793;
    *(uint8_t*)0x7fff001fee71 = t794;
    *(uint64_t*)0x7fff001fee70 = v14603;

    // 0x141a55849: test r12b, 0x1f
    *(bytes<0>*)<sym> = 0x17;

    // 0x141a558c3: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t795;
    *(uint8_t*)0x7fff001feece = t796;
    *(uint8_t*)0x7fff001feecd = t797;
    *(uint8_t*)0x7fff001feecc = t798;
    *(uint8_t*)0x7fff001feecb = t799;
    *(uint8_t*)0x7fff001feeca = t800;
    *(uint8_t*)0x7fff001feec9 = t801;
    *(uint64_t*)0x7fff001feec8 = v14765;

    // 0x141a55907: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t802;
    *(uint8_t*)0x7fff001feeee = t803;
    *(uint8_t*)0x7fff001feeed = t804;
    *(uint8_t*)0x7fff001feeec = t805;
    *(uint8_t*)0x7fff001feeeb = t806;
    *(uint8_t*)0x7fff001feeea = t807;
    *(uint8_t*)0x7fff001feee9 = t808;
    *(uint64_t*)0x7fff001feee8 = v14837;

    // 0x141a5595a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t809;
    *(uint8_t*)0x7fff001fede6 = t810;
    *(uint8_t*)0x7fff001fede5 = t811;
    *(uint8_t*)0x7fff001fede4 = t812;
    *(uint8_t*)0x7fff001fede3 = t734;
    *(uint8_t*)0x7fff001fede2 = t735;
    *(uint8_t*)0x7fff001fede1 = t736;
    *(uint64_t*)0x7fff001fede0 = v14900;

    // 0x141a5598f: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t813;
    *(uint8_t*)0x7fff001fef36 = t814;
    *(uint8_t*)0x7fff001fef35 = t815;
    *(uint8_t*)0x7fff001fef34 = t816;
    *(uint8_t*)0x7fff001fef33 = t817;
    *(uint8_t*)0x7fff001fef32 = t818;
    *(uint8_t*)0x7fff001fef31 = t819;
    *(uint64_t*)0x7fff001fef30 = v14991;

    // 0x141a559a7: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t820;
    *(uint8_t*)0x7fff001fef46 = t821;
    *(uint8_t*)0x7fff001fef45 = t822;
    *(uint8_t*)0x7fff001fef44 = t823;
    *(uint8_t*)0x7fff001fef43 = t824;
    *(uint8_t*)0x7fff001fef42 = t825;
    *(uint8_t*)0x7fff001fef41 = t826;
    *(uint64_t*)0x7fff001fef40 = v15024;

    // 0x141a55a45: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t827;
    *(uint8_t*)0x7fff001fef96 = t828;
    *(uint8_t*)0x7fff001fef95 = t829;
    *(uint8_t*)0x7fff001fef94 = t830;
    *(uint8_t*)0x7fff001fef93 = t831;
    *(uint8_t*)0x7fff001fef92 = t832;
    *(uint8_t*)0x7fff001fef91 = t833;
    *(uint64_t*)0x7fff001fef90 = v15213;

    // 0x141a55a8b: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v15314;

    // 0x141a55b1b: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t841;
    *(uint8_t*)0x7fff001fefde = t842;
    *(uint8_t*)0x7fff001fefdd = t843;
    *(uint8_t*)0x7fff001fefdc = t844;
    *(uint8_t*)0x7fff001fefdb = t845;
    *(uint8_t*)0x7fff001fefda = t846;
    *(uint8_t*)0x7fff001fefd9 = t847;
    *(uint64_t*)0x7fff001fefd8 = v15489;

    // 0x141a55b74: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t848;
    *(uint8_t*)0x7fff001fefe6 = t849;
    *(uint8_t*)0x7fff001fefe5 = t850;
    *(uint8_t*)0x7fff001fefe4 = t851;
    *(uint8_t*)0x7fff001fefe3 = t852;
    *(uint8_t*)0x7fff001fefe2 = t853;
    *(uint8_t*)0x7fff001fefe1 = t854;
    *(uint64_t*)0x7fff001fefe0 = v15592;

    // 0x141a55bda: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t855;
    *(uint8_t*)0x7fff001fefee = t856;
    *(uint8_t*)0x7fff001fefed = t857;
    *(uint8_t*)0x7fff001fefec = t858;
    *(uint8_t*)0x7fff001fefeb = t859;
    *(uint8_t*)0x7fff001fefea = t860;
    *(uint8_t*)0x7fff001fefe9 = t861;
    *(uint64_t*)0x7fff001fefe8 = v15707;

    // 0x141a55be8: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t862;
    *(uint8_t*)0x7fff001feff6 = t863;
    *(uint8_t*)0x7fff001feff5 = t864;
    *(uint8_t*)0x7fff001feff4 = t865;
    *(uint8_t*)0x7fff001feff3 = t866;
    *(uint8_t*)0x7fff001feff2 = t867;
    *(uint8_t*)0x7fff001feff1 = t868;
    *(uint64_t*)0x7fff001feff0 = v15726;

    // 0x14042a09f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14042a0a4;

    // 0x14042a0ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14042a0b0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t869;
    *(uint8_t*)0x7fff001feff6 = t870;
    *(uint8_t*)0x7fff001feff5 = t871;
    *(uint8_t*)0x7fff001feff4 = t872;
    *(uint8_t*)0x7fff001feff3 = t873;
    *(uint8_t*)0x7fff001feff2 = t874;
    *(uint8_t*)0x7fff001feff1 = t875;
    *(uint64_t*)0x7fff001feff0 = v15977;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t876;
    *(uint8_t*)0x7fff001fefee = t877;
    *(uint8_t*)0x7fff001fefed = t878;
    *(uint8_t*)0x7fff001fefec = t879;
    *(uint8_t*)0x7fff001fefeb = t880;
    *(uint8_t*)0x7fff001fefea = t881;
    *(uint8_t*)0x7fff001fefe9 = t882;
    *(uint64_t*)0x7fff001fefe8 = v16009;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t883;
    *(uint8_t*)0x7fff001fefe6 = t884;
    *(uint8_t*)0x7fff001fefe5 = t885;
    *(uint8_t*)0x7fff001fefe4 = t886;
    *(uint8_t*)0x7fff001fefe3 = t887;
    *(uint8_t*)0x7fff001fefe2 = t888;
    *(uint8_t*)0x7fff001fefe1 = t889;
    *(uint64_t*)0x7fff001fefe0 = v16007;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60ce548: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
