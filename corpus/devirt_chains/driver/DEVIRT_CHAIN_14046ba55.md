# Devirtualized pseudocode — chain driver_14046ba55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046ba55` |
| seed | `0x4d24038d8dc0114` |
| insns_emulated | `4000` |
| expected_insns | `1312` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef12bda206c5dec8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1234 |
| raw mem_writes | 6844 |
| stmts after lifting | 2986 |
| constant-only writes before fold | 1583 |
| constant-only writes after fold  | 1583 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 920 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xef12bda206c5ca90
   rcx = 0x89392c35d775a761
   rdx = 0xc97e152bb5ba91d
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xef12bda206c5deca
```

## CSE common sub-expressions

```
    t1 = (v2827 - v2805)
    t2 = (v2829 + v2848)
    t3 = (v2850 - v2811)
    t4 = (v2829 + v2959)
    t5 = (v2961 - v2811)
    t6 = (v2811 + v2805)
    t7 = (v2999 + v2987)
    t8 = (v3689 ^ v3687)
    t9 = (v3693 * v3687)
   t10 = (v3704 >> 0x3c)
   t11 = (v3713 >> 0x20)
   t12 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t13 = (v3731 ^ v3729)
   t14 = (v3746 * v3729)
   t15 = (v3757 >> 0x3c)
   t16 = (v3766 >> 0x20)
   t17 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t18 = (v3722 ^ v3700)
   t19 = (v3782 * v3687)
   t20 = (v3775 ^ v3753)
   t21 = (v3793 * v3729)
   t22 = (v3789 ^ v3800)
   t23 = (v3811 ^ v3804)
   t24 = (v3822 ^ v3820)
   t25 = (v3824 * v3820)
   t26 = (v3835 >> 0x3c)
   t27 = (v3844 >> 0x20)
   t28 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t29 = (v3853 ^ v3831)
   t30 = (v3860 * v3820)
   t31 = (v3867 ^ v3800)
   t32 = (v3878 ^ v3871)
   t33 = (v3880 | v3813)
   t34 = concat(0x0, ((v4085 == 1) ? 0x1 : 0x0))
   t35 = (v4275 ^ v4273)
   t36 = (v4277 * v4273)
   t37 = (v4288 >> 0x3c)
   t38 = (v4297 >> 0x20)
   t39 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t40 = (v4306 ^ v4284)
   t41 = (v4326 * v4273)
   t42 = (v4333 ^ v3800)
   t43 = concat(0x0, ((v4359 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4419)
   t45 = (v4433 ^ v4429)
   t46 = (v4435 * v4429)
   t47 = (v4446 >> 0x3c)
   t48 = (v4455 >> 0x20)
   t49 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t50 = (v4464 ^ v4442)
   t51 = (v4501 * v4429)
   t52 = (v4514 ^ v4512)
   t53 = (v4516 * v4512)
   t54 = (v4527 >> 0x3c)
   t55 = (v4536 >> 0x20)
   t56 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t57 = (v4545 ^ v4523)
   t58 = (v4552 * v4512)
   t59 = zext<?>(v4563)
   t60 = zext<?>(v4566)
   t61 = (v4559 ^ v4508)
   t62 = concat(extract<63:8>(v4420), ((v4589 == 1) ? 0x1 : 0x0))
   t63 = (v4599 ^ v4597)
   t64 = (v4603 * v4597)
   t65 = (v4614 >> 0x3c)
   t66 = (v4623 >> 0x20)
   t67 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t68 = (v4632 ^ v4610)
   t69 = (v4669 * v4597)
   t70 = (v4676 ^ v4508)
   t71 = concat(0x7cc83b94199550, ((v4695 == 1) ? 0x1 : 0x0))
   t72 = (v4705 ^ v4703)
   t73 = (v4707 * v4703)
   t74 = (v4718 >> 0x3c)
   t75 = (v4727 >> 0x20)
   t76 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t77 = (v4736 ^ v4714)
   t78 = (v4743 * v4703)
   t79 = (v4750 ^ v4508)
   t80 = zext<?>(v4761)
   t81 = concat(extract<63:8>(v4762), (((v4695 == 1) ? 0x1 : 0x0) & ((v4589 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4793)
   t84 = zext<?>(v4803)
   t85 = zext<?>(v4811)
   t86 = (v4819 * v4812)
   t87 = (v4831 + v4821)
   t88 = (v4857 + v4849)
   t89 = (v4949 * v4825)
   t90 = (v4957 + v4965)
   t91 = (v5036 + v5028)
   t92 = (v5136 * v4969)
   t93 = (v5144 - v5093)
   t94 = (v5166 + v5164)
   t95 = (v5731 ^ v5727)
   t96 = (v5733 * v5727)
   t97 = (v5744 >> 0x3c)
   t98 = (v5753 >> 0x20)
   t99 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
  t100 = (v5762 ^ v5740)
  t101 = (v5778 ^ v5776)
  t102 = (v5780 * v5776)
  t103 = (v5791 >> 0x3c)
  t104 = (v5800 >> 0x20)
  t105 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t106 = (v5769 * v5727)
  t107 = (v5809 ^ v5787)
  t108 = (v5820 * v5776)
  t109 = (v5827 ^ v5816)
  t110 = (v5840 ^ v5838)
  t111 = (v5842 * v5838)
  t112 = (v5853 >> 0x3c)
  t113 = (v5862 >> 0x20)
  t114 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
  t115 = (v5878 ^ v5831)
  t116 = (v5871 ^ v5849)
  t117 = (v5887 * v5838)
  t118 = (v5894 ^ v5816)
  t119 = (v5905 ^ v5898)
  t120 = (v5907 | v5880)
  t121 = (v5923 ^ v5921)
  t122 = (v5925 * v5921)
  t123 = (v5936 >> 0x3c)
  t124 = (v5945 >> 0x20)
  t125 = (v5947 >> (zext<64>(extract<7:0>(v5938)) & 0x3f))
  t126 = (v5954 ^ v5932)
  t127 = (v5961 * v5921)
  t128 = (v5968 ^ v5816)
  t129 = (v5979 ^ v5972)
  t130 = (v5981 | v5914)
  t131 = concat(0x0, ((v6038 == 1) ? 0x1 : 0x0))
  t132 = (v6048 ^ v6046)
  t133 = (v6050 * v6046)
  t134 = (v6061 >> 0x3c)
  t135 = (v6070 >> 0x20)
  t136 = (v6072 >> (zext<64>(extract<7:0>(v6063)) & 0x3f))
  t137 = (v6079 ^ v6057)
  t138 = (v6086 * v6046)
  t139 = (v6093 ^ v5816)
  t140 = (v6133 + v6125)
  t141 = (v6335 & v5729)
  t142 = (v6339 + v6339)
  t143 = (v5729 + v6354)
  t144 = (v6356 - v6346)
  t145 = (v6358 & v6368)
  t146 = (v6377 >> 0x2a)
  t147 = (v6337 >> 0x29)
  t148 = zext<?>(v6393)
  t149 = zext<?>(v6409)
  t150 = (v6360 & v6368)
  t151 = zext<?>(v6433)
  t152 = zext<?>(v6442)
  t153 = (v6443 << 0x2a)
  t154 = (v6451 | v6418)
  t155 = (v6465 - v6458)
  t156 = (v6507 - v6531)
  t157 = zext<?>(v6581)
  t158 = concat(extract<63:8>(v6582), (((v4359 == 1) ? 0x1 : 0x0) & v4270))
  t159 = concat(extract<63:8>(v6097), ((v4695 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v6097), (((v4695 == 1) ? 0x1 : 0x0) & v4789))
  t161 = concat(extract<63:8>(v6097), ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))
  t162 = zext<?>(v6607)
  t163 = concat(extract<63:8>(v6608), ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0))))
  t164 = concat(extract<63:8>(v6097), (((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)))
  t165 = zext<?>(v6625)
  t166 = concat(extract<63:8>(v6626), ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))))
  t167 = (v6541 - v6557)
  t168 = (v6713 - v6557)
  t169 = concat(0x367ecc, (((~(v6758) & ~(v6762)) == 1) ? 0x1 : 0x0))
  t170 = concat(0x367ecc, ((((~(v6758) & ~(v6762)) == 1) ? 0x1 : 0x0) - zext<?>(v6768)))
  t171 = concat(0x367ecc, (((((~(v6758) & ~(v6762)) == 1) ? 0x1 : 0x0) - zext<?>(v6768)) << 0x5))
  t172 = concat(extract<63:8>(v6626), (((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f))
  t173 = concat(extract<63:8>(v6626), ((((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v6758) & ~(v6762)) == 1) ? 0x1 : 0x0) - zext<?>(v6768)) << 0x5)))
  t174 = (v6805 & v6803)
  t175 = zext<?>(v6815)
  t176 = (v6816 | v6807)
  t177 = (v6825 * v6818)
  t178 = (v6827 - v6557)
  t179 = (v6895 - v6888)
  t180 = (v6897 + v6905)
  t181 = (v6958 + v6966)
  t182 = zext<?>(v7009)
  t183 = zext<?>(v7012)
  t184 = zext<?>(v7020)
  t185 = zext<?>(v7031)
  t186 = zext<?>(v7036)
  t187 = zext<?>(v7044)
  t188 = zext<?>(v7053)
  t189 = zext<?>(v7056)
  t190 = zext<?>(v7065)
  t191 = (v7073 >> 0x1a)
  t192 = (v7082 >> 0x19)
  t193 = zext<?>(v7093)
  t194 = concat(0x0, ((v7110 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v7127) & ~(v7131)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7135)
  t197 = zext<?>(v7146)
  t198 = zext<?>(v7151)
  t199 = zext<?>(v7160)
  t200 = (v7161 << 0x1a)
  t201 = (v7066 | v7171)
  t202 = zext<?>(v7187)
  t203 = zext<?>(v7195)
  t204 = (v7203 >> 0x34)
  t205 = (v7084 >> 0x33)
  t206 = zext<?>(v7219)
  t207 = concat(0x0, ((v7236 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, ((v7256 == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v7260)
  t210 = zext<?>(v7268)
  t211 = concat(0x0, (((~(v7285) & ~(v7289)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7300)
  t213 = concat(0x0, ((v7307 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v7311)
  t215 = zext<?>(v7319)
  t216 = zext<?>(v7327)
  t217 = zext<?>(v7335)
  t218 = zext<?>(v7344)
  t219 = zext<?>(v7353)
  t220 = (v7354 << 0x34)
  t221 = (v7178 & v7369)
  t222 = (v7371 | v7362)
  t223 = (v7414 + v7378)
  t224 = (v7614 - v7612)
  t225 = (v7644 + v7612)
  t226 = zext<?>(v7725)
  t227 = zext<?>(v7733)
  t228 = zext<?>(v7740)
  t229 = (v7749 - v7751)
  t230 = (v7761 + v7751)
  t231 = zext<?>(v7795)
  t232 = zext<?>(v7803)
  t233 = (v7811 >> 0x17)
  t234 = zext<?>(v7840)
  t235 = zext<?>(v7843)
  t236 = concat(0x0, (((~(v7860) & ~(v7864)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v7877) & ~(v7881)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7885)
  t239 = zext<?>(v7896)
  t240 = zext<?>(v7904)
  t241 = zext<?>(v7913)
  t242 = zext<?>(v7922)
  t243 = (v7914 << 0x17)
  t244 = (v7804 | v7930)
  t245 = (v7944 >> 0x2e)
  t246 = zext<?>(v7964)
  t247 = concat(0x0, (((~(v7981) & ~(v7985)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7989)
  t249 = concat(0x0, ((v8010 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v8014)
  t251 = zext<?>(v8022)
  t252 = concat(0x0, (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8081)
  t254 = zext<?>(v8090)
  t255 = concat(0x0, ((v8111 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8115)
  t257 = zext<?>(v8123)
  t258 = zext<?>(v8131)
  t259 = zext<?>(v8140)
  t260 = zext<?>(v8149)
  t261 = zext<?>(v8158)
  t262 = (v8167 & v7937)
  t263 = (v8159 << 0x2e)
  t264 = (v8169 | v8176)
  t265 = (v8190 * v8183)
  t266 = (v8183 - v8196)
  t267 = (v8192 - v8210)
  t268 = -(v8636)
  t269 = (v8638 + v8628)
  t270 = (v8654 * v8636)
  t271 = concat(extract<63:8>(v8731), (v4792 & v4789))
  t272 = zext<?>(v8752)
  t273 = (v8753 | v8744)
  t274 = (v8762 * v8755)
  t275 = (v8949 - v8942)
  t276 = (v8951 + v8959)
  t277 = (v9031 + v8959)
  t278 = (v9062 - v9060)
  t279 = (v9072 + v9064)
  t280 = (v9219 - v9189)
  t281 = (v9234 + v9226)
  t282 = (v9301 - v9303)
  t283 = (v9315 + v9303)
  t284 = (v9347 - v9340)
  t285 = (v9357 + v9349)
  t286 = (v9373 + v9367)
  t287 = (v9860 * v9858)
  t288 = (v9866 >> 0x20)
  t289 = (v9875 >> 0x3c)
  t290 = (v9884 >> (zext<64>(extract<7:0>(v9877)) & 0x3f))
  t291 = (v9886 ^ v9862)
  t292 = (v9902 * v9858)
  t293 = (v9909 ^ v9856)
  t294 = (v9868 >> (zext<64>(extract<7:0>(v9877)) & 0x3f))
  t295 = (v9927 * v9913)
  t296 = (v9920 ^ v9862)
  t297 = (v9933 * v9858)
  t298 = (v9940 ^ v9856)
  t299 = (v9951 * v9944)
  t300 = (v9957 ^ v9856)
  t301 = (v9959 ^ v9953)
  t302 = (v9973 - v9929)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2403)
  t367 = extract<55:48>(v2403)
  t368 = extract<47:40>(v2403)
  t369 = extract<39:32>(v2403)
  t370 = extract<31:24>(v2403)
  t371 = extract<23:16>(v2403)
  t372 = extract<15:8>(v2403)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v2805)
  t388 = extract<55:48>(v2805)
  t389 = extract<47:40>(v2805)
  t390 = extract<39:32>(v2805)
  t391 = extract<31:24>(v2805)
  t392 = extract<23:16>(v2805)
  t393 = extract<15:8>(v2805)
  t394 = extract<63:56>(v3691)
  t395 = extract<55:48>(v3691)
  t396 = extract<47:40>(v3691)
  t397 = extract<39:32>(v3691)
  t398 = extract<31:24>(v3691)
  t399 = extract<23:16>(v3691)
  t400 = extract<15:8>(v3691)
  t401 = extract<63:56>(v4102)
  t402 = extract<55:48>(v4102)
  t403 = extract<47:40>(v4102)
  t404 = extract<39:32>(v4102)
  t405 = extract<31:24>(v4102)
  t406 = extract<23:16>(v4102)
  t407 = extract<15:8>(v4102)
  t408 = extract<63:56>(v4128)
  t409 = extract<55:48>(v4128)
  t410 = extract<47:40>(v4128)
  t411 = extract<39:32>(v4128)
  t412 = extract<31:24>(v4128)
  t413 = extract<23:16>(v4128)
  t414 = extract<15:8>(v4128)
  t415 = extract<63:56>(v4141)
  t416 = extract<55:48>(v4141)
  t417 = extract<47:40>(v4141)
  t418 = extract<39:32>(v4141)
  t419 = extract<31:24>(v4141)
  t420 = extract<23:16>(v4141)
  t421 = extract<15:8>(v4141)
  t422 = extract<63:56>(v4154)
  t423 = extract<55:48>(v4154)
  t424 = extract<47:40>(v4154)
  t425 = extract<39:32>(v4154)
  t426 = extract<31:24>(v4154)
  t427 = extract<23:16>(v4154)
  t428 = extract<15:8>(v4154)
  t429 = extract<63:56>(v4169)
  t430 = extract<55:48>(v4169)
  t431 = extract<47:40>(v4169)
  t432 = extract<39:32>(v4169)
  t433 = extract<31:24>(v4169)
  t434 = extract<23:16>(v4169)
  t435 = extract<15:8>(v4169)
  t436 = extract<63:56>(v4182)
  t437 = extract<55:48>(v4182)
  t438 = extract<47:40>(v4182)
  t439 = extract<39:32>(v4182)
  t440 = extract<31:24>(v4182)
  t441 = extract<23:16>(v4182)
  t442 = extract<15:8>(v4182)
  t443 = extract<63:56>(v4195)
  t444 = extract<55:48>(v4195)
  t445 = extract<47:40>(v4195)
  t446 = extract<39:32>(v4195)
  t447 = extract<31:24>(v4195)
  t448 = extract<23:16>(v4195)
  t449 = extract<15:8>(v4195)
  t450 = extract<63:56>(v4208)
  t451 = extract<55:48>(v4208)
  t452 = extract<47:40>(v4208)
  t453 = extract<39:32>(v4208)
  t454 = extract<31:24>(v4208)
  t455 = extract<23:16>(v4208)
  t456 = extract<15:8>(v4208)
  t457 = extract<63:56>(v4236)
  t458 = extract<55:48>(v4236)
  t459 = extract<47:40>(v4236)
  t460 = extract<39:32>(v4236)
  t461 = extract<31:24>(v4236)
  t462 = extract<23:16>(v4236)
  t463 = extract<15:8>(v4236)
  t464 = extract<31:0>(v4264)
  t465 = extract<63:56>(v4167)
  t466 = extract<55:48>(v4167)
  t467 = extract<47:40>(v4167)
  t468 = extract<39:32>(v4167)
  t469 = extract<31:24>(v4167)
  t470 = extract<23:16>(v4167)
  t471 = extract<15:8>(v4167)
  t472 = (v4337 - v4344)
  t473 = extract<31:0>(v4417)
  t474 = extract<63:56>(v4473)
  t475 = extract<55:48>(v4473)
  t476 = extract<47:40>(v4473)
  t477 = extract<39:32>(v4473)
  t478 = extract<31:24>(v4473)
  t479 = extract<23:16>(v4473)
  t480 = extract<15:8>(v4473)
  t481 = (v4563 & v4419)
  t482 = (v4574 - v4581)
  t483 = (v4680 - v4687)
  t484 = extract<31:0>(v4697)
  t485 = (v4754 - v4771)
  t486 = extract<31:0>(v4783)
  t487 = (((v4695 == 1) ? 0x1 : 0x0) & ((v4589 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v4792)
  t489 = extract<31:24>(v4793)
  t490 = extract<23:16>(v4793)
  t491 = extract<15:8>(v4793)
  t492 = (v4793 & extract<31:0>(v4783))
  t493 = (v4803 | v4566)
  t494 = extract<63:56>(v4825)
  t495 = extract<55:48>(v4825)
  t496 = extract<47:40>(v4825)
  t497 = extract<39:32>(v4825)
  t498 = extract<31:24>(v4811)
  t499 = extract<23:16>(v4811)
  t500 = extract<15:8>(v4811)
  t501 = extract<63:56>(v6097)
  t502 = extract<55:48>(v6097)
  t503 = extract<47:40>(v6097)
  t504 = extract<39:32>(v6097)
  t505 = extract<31:24>(v6097)
  t506 = extract<23:16>(v6097)
  t507 = extract<15:8>(v6097)
  t508 = (extract<31:0>(v6386) & 0x385967)
  t509 = (v6370 - v6354)
  t510 = (extract<31:0>(v6379) + zext<?>(v6403))
  t511 = (v6370 - v6418)
  t512 = (v6409 - (v6393 + zext<?>(v6427)))
  t513 = (v6433 + 0x3c2cb3)
  t514 = extract<31:0>(v6584)
  t515 = extract<31:0>(v6617)
  t516 = ((((v4359 == 1) ? 0x1 : 0x0) & v4270) - (((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)))
  t517 = ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))))
  t518 = ((((((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)) + (((v4359 == 1) ? 0x1 : 0x0) & v4270)) - ((((v4359 == 1) ? 0x1 : 0x0) & v4270) & ((((v4695 == 1) ? 0x1 : 0x0) & v4789) & ((v4589 == 1) ? 0x1 : 0x0)))) & 0x1f) | (((((~(v6758) & ~(v6762)) == 1) ? 0x1 : 0x0) - zext<?>(v6768)) << 0x5))
  t519 = zext<?>(v6814)
  t520 = extract<63:56>(v6867)
  t521 = extract<55:48>(v6867)
  t522 = extract<47:40>(v6867)
  t523 = extract<39:32>(v6867)
  t524 = extract<31:24>(v6867)
  t525 = extract<23:16>(v6867)
  t526 = extract<15:8>(v6867)
  t527 = extract<31:0>(v7007)
  t528 = (v7009 & 0x14c85f)
  t529 = (v7012 + v7012)
  t530 = extract<31:0>((v7007 + v7029))
  t531 = (v7031 & 0x3ffffff)
  t532 = -(v7020)
  t533 = extract<31:0>((v7007 + v7045))
  t534 = (v7053 + 0x214c85f)
  t535 = (v7056 & 0x3ffffff)
  t536 = (extract<31:0>(v7086) & 0xf15967)
  t537 = (v7036 - 0x214c85f)
  t538 = (v7065 - v7036)
  t539 = (extract<31:0>(v7075) + extract<31:0>(v7116))
  t540 = extract<31:0>((v7136 + v7144))
  t541 = (v7146 - v7093)
  t542 = (v7151 - extract<31:0>(v7133))
  t543 = (v7146 & 0x3ffffff)
  t544 = (v7160 & 0x3ffffff)
  t545 = (extract<31:0>(v7212) & 0x390)
  t546 = (v7187 - 0x78acb3)
  t547 = (v7135 & 0x3ffffff)
  t548 = (extract<31:0>(v7258) & extract<31:0>(v7116))
  t549 = (v7260 | extract<31:0>(v7242))
  t550 = (v7195 - v7187)
  t551 = (v7093 + extract<31:0>(v7133))
  t552 = (extract<31:0>(v7309) & extract<31:0>(v7133))
  t553 = (v7311 | extract<31:0>(v7291))
  t554 = (v7319 | v7219)
  t555 = (v7268 + extract<31:0>(v7205))
  t556 = (v7335 - v7327)
  t557 = (v7344 + 0x1c8)
  t558 = extract<63:56>(v7378)
  t559 = extract<55:48>(v7378)
  t560 = extract<47:40>(v7378)
  t561 = extract<39:32>(v7378)
  t562 = extract<31:24>(v7378)
  t563 = extract<23:16>(v7378)
  t564 = extract<15:8>(v7378)
  t565 = extract<63:56>(v7659)
  t566 = extract<55:48>(v7659)
  t567 = extract<47:40>(v7659)
  t568 = extract<39:32>(v7659)
  t569 = extract<31:24>(v7659)
  t570 = extract<23:16>(v7659)
  t571 = extract<15:8>(v7659)
  t572 = (0x19955006 | extract<31:0>(v7723))
  t573 = extract<31:0>((v7719 + v7723))
  t574 = (v7733 - v7725)
  t575 = extract<63:56>(v7765)
  t576 = extract<55:48>(v7765)
  t577 = extract<47:40>(v7765)
  t578 = extract<39:32>(v7765)
  t579 = extract<31:24>(v7765)
  t580 = extract<23:16>(v7765)
  t581 = extract<15:8>(v7765)
  t582 = (v7733 & 0x7fffff)
  t583 = (v7740 & 0x7fffff)
  t584 = extract<31:0>((v7824 + v7815))
  t585 = (0x90772833 | extract<31:0>(v7815))
  t586 = (0x155006 - v7795)
  t587 = (v7803 - v7795)
  t588 = (v7840 + extract<31:0>(v7866))
  t589 = (v7885 & 0x7fffff)
  t590 = (v7885 - v7843)
  t591 = (v7904 - extract<31:0>(v7883))
  t592 = (0x7fffff & v7913)
  t593 = (0x1f320 | extract<31:0>(v7946))
  t594 = (0x772833 - v7896)
  t595 = (extract<31:0>(v7815) + extract<31:0>(v7866))
  t596 = (v7989 & 0x7fffff)
  t597 = (extract<31:0>(v8012) & extract<31:0>(v7866))
  t598 = (v8014 | extract<31:0>(v7987))
  t599 = (v7922 - v7896)
  t600 = (v7843 + extract<31:0>(v7883))
  t601 = -(v8081)
  t602 = (v8090 & 0x7fffff)
  t603 = (extract<31:0>(v8113) & extract<31:0>(v7883))
  t604 = (v8115 | extract<31:0>(v8062))
  t605 = (v8123 + v7964)
  t606 = (0x1f320 + extract<31:0>(v7946))
  t607 = (v8140 + v8022)
  t608 = (v8149 - v8131)
  t609 = extract<63:56>(v8519)
  t610 = extract<55:48>(v8519)
  t611 = extract<47:40>(v8519)
  t612 = extract<39:32>(v8519)
  t613 = extract<31:24>(v8519)
  t614 = extract<23:16>(v8519)
  t615 = extract<15:8>(v8519)
  t616 = extract<63:56>(v8556)
  t617 = extract<55:48>(v8556)
  t618 = extract<47:40>(v8556)
  t619 = extract<39:32>(v8556)
  t620 = extract<31:24>(v8556)
  t621 = extract<23:16>(v8556)
  t622 = extract<15:8>(v8556)
  t623 = extract<63:56>(v8569)
  t624 = extract<55:48>(v8569)
  t625 = extract<47:40>(v8569)
  t626 = extract<39:32>(v8569)
  t627 = extract<31:24>(v8569)
  t628 = extract<23:16>(v8569)
  t629 = extract<15:8>(v8569)
  t630 = extract<63:56>(v8712)
  t631 = extract<55:48>(v8712)
  t632 = extract<47:40>(v8712)
  t633 = extract<39:32>(v8712)
  t634 = extract<31:24>(v8712)
  t635 = extract<23:16>(v8712)
  t636 = extract<15:8>(v8712)
  t637 = (v4792 & v4789)
  t638 = zext<?>(v8751)
  t639 = extract<63:56>(v9039)
  t640 = extract<55:48>(v9039)
  t641 = extract<47:40>(v9039)
  t642 = extract<39:32>(v9039)
  t643 = extract<31:24>(v9039)
  t644 = extract<23:16>(v9039)
  t645 = extract<15:8>(v9039)
  t646 = extract<63:56>(v9280)
  t647 = extract<55:48>(v9280)
  t648 = extract<47:40>(v9280)
  t649 = extract<39:32>(v9280)
  t650 = extract<31:24>(v9280)
  t651 = extract<23:16>(v9280)
  t652 = extract<15:8>(v9280)
  t653 = extract<63:56>(v9319)
  t654 = extract<55:48>(v9319)
  t655 = extract<47:40>(v9319)
  t656 = extract<39:32>(v9319)
  t657 = extract<31:24>(v9319)
  t658 = extract<23:16>(v9319)
  t659 = extract<15:8>(v9319)
  t660 = extract<63:56>(v9381)
  t661 = extract<55:48>(v9381)
  t662 = extract<47:40>(v9381)
  t663 = extract<39:32>(v9381)
  t664 = extract<31:24>(v9381)
  t665 = extract<23:16>(v9381)
  t666 = extract<15:8>(v9381)
  t667 = extract<63:56>(v9718)
  t668 = extract<55:48>(v9718)
  t669 = extract<47:40>(v9718)
  t670 = extract<39:32>(v9718)
  t671 = extract<31:24>(v9718)
  t672 = extract<23:16>(v9718)
  t673 = extract<15:8>(v9718)
  t674 = extract<63:56>(v9726)
  t675 = extract<55:48>(v9726)
  t676 = extract<47:40>(v9726)
  t677 = extract<39:32>(v9726)
  t678 = extract<31:24>(v9726)
  t679 = extract<23:16>(v9726)
  t680 = extract<15:8>(v9726)
  t681 = extract<63:56>(v9758)
  t682 = extract<55:48>(v9758)
  t683 = extract<47:40>(v9758)
  t684 = extract<39:32>(v9758)
  t685 = extract<31:24>(v9758)
  t686 = extract<23:16>(v9758)
  t687 = extract<15:8>(v9758)
  t688 = extract<63:56>(v9756)
  t689 = extract<55:48>(v9756)
  t690 = extract<47:40>(v9756)
  t691 = extract<39:32>(v9756)
  t692 = extract<31:24>(v9756)
  t693 = extract<23:16>(v9756)
  t694 = extract<15:8>(v9756)
  t695 = extract<7:0>(v9975)
  t696 = (0x2 * extract<7:0>(v9975))
  t697 = (0x3 * extract<7:0>(v9975))
  t698 = (0x4 * extract<7:0>(v9975))
  t699 = (0x5 * extract<7:0>(v9975))
  t700 = (0x6 * extract<7:0>(v9975))
  t701 = (0x7 * extract<7:0>(v9975))
  t702 = (0x8 * extract<7:0>(v9975))
  t703 = (0x9 * extract<7:0>(v9975))
  t704 = (0xa * extract<7:0>(v9975))
  t705 = (0xb * extract<7:0>(v9975))
  t706 = (0xc * extract<7:0>(v9975))
  t707 = (0xd * extract<7:0>(v9975))
  t708 = (0xe * extract<7:0>(v9975))
  t709 = (0xf * extract<7:0>(v9975))
  t710 = (0x10 * extract<7:0>(v9975))
  t711 = (0x11 * extract<7:0>(v9975))
  t712 = (0x12 * extract<7:0>(v9975))
  t713 = (0x13 * extract<7:0>(v9975))
  t714 = (0x14 * extract<7:0>(v9975))
  t715 = (0x15 * extract<7:0>(v9975))
  t716 = (0x16 * extract<7:0>(v9975))
  t717 = (0x17 * extract<7:0>(v9975))
  t718 = (0x18 * extract<7:0>(v9975))
  t719 = (0x19 * extract<7:0>(v9975))
  t720 = (0x1a * extract<7:0>(v9975))
  t721 = (0x1b * extract<7:0>(v9975))
  t722 = (0x1c * extract<7:0>(v9975))
  t723 = (0x1d * extract<7:0>(v9975))
  t724 = (0x1e * extract<7:0>(v9975))
  t725 = (0x1f * extract<7:0>(v9975))
  t726 = (0x20 * extract<7:0>(v9975))
  t727 = (0x21 * extract<7:0>(v9975))
  t728 = (0x22 * extract<7:0>(v9975))
  t729 = (0x23 * extract<7:0>(v9975))
  t730 = (0x24 * extract<7:0>(v9975))
  t731 = (0x25 * extract<7:0>(v9975))
  t732 = (0x26 * extract<7:0>(v9975))
  t733 = (0x27 * extract<7:0>(v9975))
  t734 = (0x28 * extract<7:0>(v9975))
  t735 = (0x29 * extract<7:0>(v9975))
  t736 = (0x2a * extract<7:0>(v9975))
  t737 = (0x2b * extract<7:0>(v9975))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141397ec6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142262222: mov rbp, rsp
    rbp = v2770;

    // 0x14226222c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14226223b: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142262243: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14226225b: mov rdx, rax
    rdx = v2818;

    // 0x142262268: sub rax, rsi
    rax = t1;

    // 0x142262279: lea rcx, [rax + r8]
    rcx = t2;

    // 0x14226227d: sub rcx, r15
    rcx = t3;

    // 0x142262284: mov r10, rdx
    r10 = v2825;

    // 0x1422622e1: add rax, rdi
    rax = t4;

    // 0x1422622e4: sub rax, r15
    rax = t5;

    // 0x1422622e7: sub rax, rcx
    rax = v2969;

    // 0x1422622ed: imul rax, rdx
    rax = v2977;

    // 0x1422622f1: add r15, rsi
    r15 = t6;

    // 0x1422622f4: add r15, rcx
    r15 = v2991;

    // 0x1422622f7: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422622ff: add r15, rax
    r15 = t7;

    // 0x142262302: mov rax, rcx
    rax = v3007;

    // 0x142262305: mov rsi, rcx
    rsi = v3007;

    // 0x142262469: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142262471: mov r14, r12
    r14 = v2673;

    // 0x14226247b: mov rsi, rdx
    rsi = v3421;

    // 0x1422624f1: mov rcx, r8
    rcx = v3563;

    // 0x14226251f: add rcx, rdx
    rcx = v3612;

    // 0x142262522: mov r12, rcx
    r12 = v3624;

    // 0x142262539: mov rax, r8
    rax = v3563;

    // 0x142262553: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x142262561: mov rax, rcx
    rax = v3685;

    // 0x142262564: mov rdi, rcx
    rdi = v3685;

    // 0x142262567: xor rax, r10
    rax = t8;

    // 0x14226256a: imul rax, r10
    rax = t9;

    // 0x14226256e: mov rcx, rax
    rcx = v3700;

    // 0x142262571: shr rcx, 0x3c
    rcx = t10;

    // 0x142262575: mov rdx, rax
    rdx = v3700;

    // 0x142262578: shr rdx, 0x20
    rdx = t11;

    // 0x14226257c: shr rdx, cl
    rdx = t12;

    // 0x142262589: mov rsi, rdi
    rsi = v3691;

    // 0x14226258c: mov r14, rdi
    r14 = v3691;

    // 0x142262593: xor rsi, r8
    rsi = t13;

    // 0x142262596: imul rsi, r8
    rsi = t14;

    // 0x14226259a: mov rcx, rsi
    rcx = v3753;

    // 0x14226259d: shr rcx, 0x3c
    rcx = t15;

    // 0x1422625a1: mov rdi, rsi
    rdi = v3753;

    // 0x1422625a4: shr rdi, 0x20
    rdi = t16;

    // 0x1422625a8: shr rdi, cl
    rdi = t17;

    // 0x1422625ab: xor rdx, rax
    rdx = t18;

    // 0x1422625ae: imul rdx, r10
    rdx = t19;

    // 0x1422625b2: xor rdi, rsi
    rdi = t20;

    // 0x1422625b5: imul rdi, r8
    rdi = t21;

    // 0x1422625b9: xor rdx, rdi
    rdx = t22;

    // 0x1422625c6: xor rax, rdx
    rax = t23;

    // 0x1422625d3: mov rsi, r14
    rsi = v3733;

    // 0x1422625d6: xor rsi, rdx
    rsi = t24;

    // 0x1422625d9: imul rsi, rdx
    rsi = t25;

    // 0x1422625dd: mov rcx, rsi
    rcx = v3831;

    // 0x1422625e0: shr rcx, 0x3c
    rcx = t26;

    // 0x1422625e4: mov r8, rsi
    r8 = v3831;

    // 0x1422625e7: shr r8, 0x20
    r8 = t27;

    // 0x1422625eb: shr r8, cl
    r8 = t28;

    // 0x1422625ee: xor r8, rsi
    r8 = t29;

    // 0x1422625f1: imul r8, rdx
    r8 = t30;

    // 0x1422625f5: xor r8, rdi
    r8 = t31;

    // 0x142262602: xor rcx, r8
    rcx = t32;

    // 0x14226260c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3059;

    // 0x142262614: mov r10, qword ptr [rbp - 0x60]
    r10 = v3097;

    // 0x14226261c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3135;

    // 0x142262628: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3173;

    // 0x142262634: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3211;

    // 0x142262640: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3249;

    // 0x14226264c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3287;

    // 0x142262658: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3325;

    // 0x14226267d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3505;

    // 0x142262697: or rcx, rax
    rcx = t33;

    // 0x14226269a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x1422626a1: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1422626ab: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1422626c1: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x1422626cc: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x1422626d7: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x1422626e5: mov r12, qword ptr [rcx + 0xf8]
    r12 = v2053;

    // 0x1422626ec: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x1422626fa: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x142262708: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x142262716: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x142262736: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2805;

    // 0x14226274c: mov rsi, r15
    rsi = v4238;

    // 0x14226274f: sete dl
    rdx = t34;

    // 0x14226275f: mov r8, qword ptr [rbp - 0x48]
    r8 = v3691;

    // 0x142262763: xor r8, r15
    r8 = t35;

    // 0x142262766: imul r8, r15
    r8 = t36;

    // 0x14226276a: mov rcx, r8
    rcx = v4284;

    // 0x14226276d: shr rcx, 0x3c
    rcx = t37;

    // 0x142262771: mov r10, r8
    r10 = v4284;

    // 0x142262774: shr r10, 0x20
    r10 = t38;

    // 0x142262778: shr r10, cl
    r10 = t39;

    // 0x14226277b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3912;

    // 0x142262783: xor r10, r8
    r10 = t40;

    // 0x142262786: imul r10, r15
    r10 = t41;

    // 0x14226278a: xor r10, rdi
    r10 = t42;

    // 0x14226279c: mov rcx, rsi
    rcx = v4262;

    // 0x14226279f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3929;

    // 0x1422627a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3946;

    // 0x1422627af: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3963;

    // 0x1422627b7: mov rax, qword ptr [rbp - 0x38]
    rax = v3980;

    // 0x1422627bf: mov r10, rcx
    r10 = v4361;

    // 0x1422627c2: sete dl
    rdx = t43;

    // 0x1422627c5: mov r9d, edx
    r9 = t44;

    // 0x1422627d8: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4154;

    // 0x1422627df: mov rdi, r8
    rdi = v4431;

    // 0x1422627e2: xor rdi, rdx
    rdi = t45;

    // 0x1422627e5: imul rdi, rdx
    rdi = t46;

    // 0x1422627e9: mov rcx, rdi
    rcx = v4442;

    // 0x1422627ec: shr rcx, 0x3c
    rcx = t47;

    // 0x1422627f0: mov rax, rdi
    rax = v4442;

    // 0x1422627f3: shr rax, 0x20
    rax = t48;

    // 0x1422627f7: shr rax, cl
    rax = t49;

    // 0x1422627fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3997;

    // 0x1422627fe: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4182;

    // 0x142262809: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3393;

    // 0x142262814: mov r14, r10
    r14 = v4415;

    // 0x142262817: xor rax, rdi
    rax = t50;

    // 0x14226281a: imul rax, rdx
    rax = t51;

    // 0x142262828: mov rsi, r8
    rsi = v4431;

    // 0x14226282b: xor rsi, rdx
    rsi = t52;

    // 0x14226282e: imul rsi, rdx
    rsi = t53;

    // 0x142262832: mov rcx, rsi
    rcx = v4523;

    // 0x142262835: shr rcx, 0x3c
    rcx = t54;

    // 0x142262839: mov rdi, rsi
    rdi = v4523;

    // 0x14226283c: shr rdi, 0x20
    rdi = t55;

    // 0x142262840: shr rdi, cl
    rdi = t56;

    // 0x142262843: xor rdi, rsi
    rdi = t57;

    // 0x142262846: imul rdi, rdx
    rdi = t58;

    // 0x14226284a: mov edx, dword ptr [rbp - 0x78]
    rdx = t59;

    // 0x14226284d: and edx, r9d
    rdx = t60;

    // 0x142262850: xor rdi, rax
    rdi = t61;

    // 0x142262860: sete r9b
    r9 = t62;

    // 0x142262872: mov rdi, r8
    rdi = v4431;

    // 0x142262875: mov r11, r8
    r11 = v4431;

    // 0x142262878: xor rdi, rsi
    rdi = t63;

    // 0x14226287b: imul rdi, rsi
    rdi = t64;

    // 0x14226287f: mov rcx, rdi
    rcx = v4610;

    // 0x142262882: shr rcx, 0x3c
    rcx = t65;

    // 0x142262886: mov r8, rdi
    r8 = v4610;

    // 0x142262889: shr r8, 0x20
    r8 = t66;

    // 0x14226288d: shr r8, cl
    r8 = t67;

    // 0x142262890: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3363;

    // 0x142262897: mov r10, qword ptr [rbp - 0x98]
    r10 = v4026;

    // 0x1422628a2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4043;

    // 0x1422628a6: mov r10, qword ptr [rbp - 0x88]
    r10 = v3535;

    // 0x1422628b1: xor r8, rdi
    r8 = t68;

    // 0x1422628b4: imul r8, rsi
    r8 = t69;

    // 0x1422628b8: xor r8, rax
    r8 = t70;

    // 0x1422628c8: sete r10b
    r10 = t71;

    // 0x1422628da: mov rdi, r11
    rdi = v4601;

    // 0x1422628dd: xor rdi, rsi
    rdi = t72;

    // 0x1422628e0: imul rdi, rsi
    rdi = t73;

    // 0x1422628e4: mov rcx, rdi
    rcx = v4714;

    // 0x1422628e7: shr rcx, 0x3c
    rcx = t74;

    // 0x1422628eb: mov r8, rdi
    r8 = v4714;

    // 0x1422628ee: shr r8, 0x20
    r8 = t75;

    // 0x1422628f2: shr r8, cl
    r8 = t76;

    // 0x1422628f5: xor r8, rdi
    r8 = t77;

    // 0x1422628f8: imul r8, rsi
    r8 = t78;

    // 0x1422628fc: xor r8, rax
    r8 = t79;

    // 0x1422628ff: mov eax, r10d
    rax = t80;

    // 0x142262902: and al, r9b
    rax = t81;

    // 0x142262917: sete cl
    rcx = t82;

    // 0x142262920: movzx eax, al
    rax = t83;

    // 0x142262929: and eax, ecx
    rax = t84;

    // 0x14226292b: or eax, edx
    rax = t85;

    // 0x14226292d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3666;

    // 0x142262934: imul rcx, rax
    rcx = t86;

    // 0x142262938: mov rsi, rax
    rsi = v4812;

    // 0x14226293b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3449;

    // 0x142262942: mov rax, qword ptr [rbp - 0xb0]
    rax = v3636;

    // 0x14226294c: add rax, rcx
    rax = t87;

    // 0x14226294f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4058;

    // 0x142262956: sub rax, r10
    rax = v4839;

    // 0x142262963: add r8, rax
    r8 = t88;

    // 0x142262973: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3563;

    // 0x14226297a: mov rax, r9
    rax = v4876;

    // 0x14226299d: mov r15, qword ptr [rbp - 0x70]
    r15 = v2825;

    // 0x1422629a5: add rax, rdx
    rax = v4908;

    // 0x1422629c8: imul rdx, rsi
    rdx = t89;

    // 0x1422629cc: mov rbx, rsi
    rbx = v4825;

    // 0x1422629d3: add rcx, rdx
    rcx = t90;

    // 0x1422629d6: lea rdx, [r10 + r14]
    rdx = v4499;

    // 0x1422629de: mov r12, qword ptr [rbp - 0x58]
    r12 = v2927;

    // 0x1422629e6: add r14, rax
    r14 = v4499;

    // 0x1422629f0: sub rcx, rax
    rcx = v4982;

    // 0x1422629fd: add rax, rcx
    rax = t91;

    // 0x142262a00: mov r10, rax
    r10 = v5038;

    // 0x142262a10: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3007;

    // 0x142262a1e: mov rcx, rsi
    rcx = v5061;

    // 0x142262a21: mov r11, rsi
    r11 = v5061;

    // 0x142262a55: add rcx, rsi
    rcx = v5110;

    // 0x142262a5c: mov rax, r11
    rax = v5071;

    // 0x142262a65: imul rax, rbx
    rax = t92;

    // 0x142262a69: sub rax, r9
    rax = t93;

    // 0x142262a6c: sub rax, rcx
    rax = v5148;

    // 0x142262a6f: mov rsi, rax
    rsi = v5156;

    // 0x142262a7c: add rax, rsi
    rax = t94;

    // 0x142262a82: add r9, rcx
    r9 = v5176;

    // 0x142262a85: mov r15, qword ptr [rbp - 0x138]
    r15 = v2908;

    // 0x142262a90: add r9, rax
    r9 = v5184;

    // 0x142262ad5: mov r14, r13
    r14 = v2807;

    // 0x142262adb: sub rcx, rsi
    rcx = v5268;

    // 0x142262af2: add rax, rsi
    rax = v5294;

    // 0x142262b02: mov rbx, rcx
    rbx = v5312;

    // 0x142262b13: mov r11, qword ptr [rbp - 0x100]
    r11 = v2792;

    // 0x142262b1a: mov r9, r11
    r9 = v5328;

    // 0x142262b1d: xor r9, rax
    r9 = v5326;

    // 0x142262b24: mov rcx, r9
    rcx = v5339;

    // 0x142262b2b: mov rsi, r9
    rsi = v5339;

    // 0x142262b35: add rbx, rdi
    rbx = v5320;

    // 0x142262b50: mov rdi, r11
    rdi = v5328;

    // 0x142262b53: mov r13, r11
    r13 = v5328;

    // 0x142262b56: xor rdi, rax
    rdi = v5398;

    // 0x142262b5d: mov rcx, rdi
    rcx = v5411;

    // 0x142262b64: mov r9, rdi
    r9 = v5411;

    // 0x142262b71: mov rbx, r9
    rbx = v5440;

    // 0x142262b7e: xor r11, r9
    r11 = v5449;

    // 0x142262b85: mov rcx, r11
    rcx = v5458;

    // 0x142262b8c: mov rdi, r11
    rdi = v5458;

    // 0x142262bae: mov r9, r13
    r9 = v5402;

    // 0x142262bb1: xor r9, rax
    r9 = v5509;

    // 0x142262bb8: mov rcx, r9
    rcx = v5520;

    // 0x142262bbf: mov r11, r9
    r11 = v5520;

    // 0x142262c26: mov r11, r13
    r11 = v5402;

    // 0x142262c29: xor r11, r9
    r11 = v5648;

    // 0x142262c30: mov rcx, r11
    rcx = v5659;

    // 0x142262c37: mov rbx, r11
    rbx = v5659;

    // 0x142262c6f: mov r10, qword ptr [rbp - 0x60]
    r10 = v4141;

    // 0x142262c73: mov r9, r10
    r9 = v5729;

    // 0x142262c76: xor r9, rdi
    r9 = t95;

    // 0x142262c79: imul r9, rdi
    r9 = t96;

    // 0x142262c7d: mov rcx, r9
    rcx = v5740;

    // 0x142262c80: shr rcx, 0x3c
    rcx = t97;

    // 0x142262c84: mov rsi, r9
    rsi = v5740;

    // 0x142262c87: shr rsi, 0x20
    rsi = t98;

    // 0x142262c8b: shr rsi, cl
    rsi = t99;

    // 0x142262c8e: xor rsi, r9
    rsi = t100;

    // 0x142262c9b: mov rbx, r10
    rbx = v5729;

    // 0x142262c9e: xor rbx, r11
    rbx = t101;

    // 0x142262ca1: imul rbx, r11
    rbx = t102;

    // 0x142262ca5: mov rcx, rbx
    rcx = v5787;

    // 0x142262ca8: shr rcx, 0x3c
    rcx = t103;

    // 0x142262cac: mov r9, rbx
    r9 = v5787;

    // 0x142262caf: shr r9, 0x20
    r9 = t104;

    // 0x142262cb3: shr r9, cl
    r9 = t105;

    // 0x142262cb6: imul rsi, rdi
    rsi = t106;

    // 0x142262cba: xor r9, rbx
    r9 = t107;

    // 0x142262cbd: imul r9, r11
    r9 = t108;

    // 0x142262cc1: xor r9, rsi
    r9 = t109;

    // 0x142262cce: mov r11, r10
    r11 = v5729;

    // 0x142262cd1: xor r11, rdi
    r11 = t110;

    // 0x142262cd4: imul r11, rdi
    r11 = t111;

    // 0x142262cd8: mov rcx, r11
    rcx = v5849;

    // 0x142262cdb: shr rcx, 0x3c
    rcx = t112;

    // 0x142262cdf: mov rbx, r11
    rbx = v5849;

    // 0x142262ce2: shr rbx, 0x20
    rbx = t113;

    // 0x142262ce6: shr rbx, cl
    rbx = t114;

    // 0x142262cf3: xor rcx, r9
    rcx = t115;

    // 0x142262cf6: xor rbx, r11
    rbx = t116;

    // 0x142262cf9: imul rbx, rdi
    rbx = t117;

    // 0x142262cfd: xor rbx, rsi
    rbx = t118;

    // 0x142262d0a: xor r9, rbx
    r9 = t119;

    // 0x142262d0d: or r9, rcx
    r9 = t120;

    // 0x142262d1a: mov r11, r10
    r11 = v5729;

    // 0x142262d1d: xor r11, rdi
    r11 = t121;

    // 0x142262d20: imul r11, rdi
    r11 = t122;

    // 0x142262d24: mov rcx, r11
    rcx = v5932;

    // 0x142262d27: shr rcx, 0x3c
    rcx = t123;

    // 0x142262d2b: mov rbx, r11
    rbx = v5932;

    // 0x142262d2e: shr rbx, 0x20
    rbx = t124;

    // 0x142262d32: shr rbx, cl
    rbx = t125;

    // 0x142262d35: xor rbx, r11
    rbx = t126;

    // 0x142262d38: imul rbx, rdi
    rbx = t127;

    // 0x142262d3c: xor rbx, rsi
    rbx = t128;

    // 0x142262d49: xor rcx, rbx
    rcx = t129;

    // 0x142262d64: sub rdi, rax
    rdi = v6012;

    // 0x142262d6e: or rcx, r9
    rcx = t130;

    // 0x142262d71: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4990;

    // 0x142262d75: mov rbx, qword ptr [r8 + rcx]
    rbx = v4656;

    // 0x142262d79: sete r11b
    r11 = t131;

    // 0x142262d87: mov r8, r10
    r8 = v5729;

    // 0x142262d8a: xor r8, rdx
    r8 = t132;

    // 0x142262d8d: imul r8, rdx
    r8 = t133;

    // 0x142262d91: mov rcx, r8
    rcx = v6057;

    // 0x142262d94: shr rcx, 0x3c
    rcx = t134;

    // 0x142262d98: mov r9, r8
    r9 = v6057;

    // 0x142262d9b: shr r9, 0x20
    r9 = t135;

    // 0x142262d9f: shr r9, cl
    r9 = t136;

    // 0x142262da2: xor r9, r8
    r9 = t137;

    // 0x142262da5: imul r9, rdx
    r9 = t138;

    // 0x142262da9: xor r9, rsi
    r9 = t139;

    // 0x142262db3: add rdi, rax
    rdi = v5988;

    // 0x142262db6: mov rcx, r9
    rcx = v6097;

    // 0x142262db9: sub rcx, rdi
    rcx = v6123;

    // 0x142262dc6: add rax, rcx
    rax = t140;

    // 0x142262dc9: mov rcx, r12
    rcx = v5003;

    // 0x142262dd6: mov rdx, rcx
    rdx = v6163;

    // 0x142262ddd: add rax, rdi
    rax = v6115;

    // 0x142262de6: mov r8, qword ptr [rbp - 0x20]
    r8 = v4825;

    // 0x142262dfe: sub rdx, rax
    rdx = v6215;

    // 0x142262e05: mov r12, rsi
    r12 = v6213;

    // 0x142262e16: sub rdi, rsi
    rdi = v6233;

    // 0x142262e24: add rsi, rdi
    rsi = v6256;

    // 0x142262e31: sub rcx, rsi
    rcx = v6268;

    // 0x142262e34: add rax, qword ptr [rbp - 0x118]
    rax = v4089;

    // 0x142262e3b: add rax, rdx
    rax = v6278;

    // 0x142262e3e: add rax, rdi
    rax = v6286;

    // 0x142262e52: add rdx, rcx
    rdx = v6304;

    // 0x142262e63: mov r8, r10
    r8 = v5729;

    // 0x142262e66: and rax, r10
    rax = t141;

    // 0x142262e69: add rax, rax
    rax = t142;

    // 0x142262e76: lea rcx, [r10 + rdx]
    rcx = t143;

    // 0x142262e7a: mov rsi, rcx
    rsi = v6356;

    // 0x142262e7d: sub rcx, rax
    rcx = t144;

    // 0x142262e8a: and rsi, rdi
    rsi = t145;

    // 0x142262e8d: mov rax, r10
    rax = v5729;

    // 0x142262e90: shr rax, 0x2a
    rax = t146;

    // 0x142262e94: shr r8, 0x29
    r8 = t147;

    // 0x142262e98: and r8d, 0x385967
    r8 = t148;

    // 0x142262ea2: adc eax, 0
    rax = t149;

    // 0x142262ea5: and rcx, rdi
    rcx = t150;

    // 0x142262eab: sbb eax, r8d
    rax = t151;

    // 0x142262eae: add eax, 0x3c2cb3
    rax = t152;

    // 0x142262eb3: shl rax, 0x2a
    rax = t153;

    // 0x142262eb7: or rax, rcx
    rax = t154;

    // 0x142262eba: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4102;

    // 0x142262ec1: sub rdx, rax
    rdx = t155;

    // 0x142262ecd: mov r11, rbx
    r11 = v6042;

    // 0x142262ed7: mov rsi, rbx
    rsi = v6042;

    // 0x142262edd: mov rcx, rdx
    rcx = v6467;

    // 0x142262ee8: add rax, rcx
    rax = v6458;

    // 0x142262ef9: sub rsi, rax
    rsi = t156;

    // 0x142262f01: add rax, rsi
    rax = v6531;

    // 0x142262f04: add rsi, rcx
    rsi = v6527;

    // 0x142262f07: sub rdx, rsi
    rdx = v6467;

    // 0x142262f0a: mov r10d, dword ptr [rbp - 0x90]
    r10 = t157;

    // 0x142262f11: and r10b, byte ptr [rbp - 0x78]
    r10 = t158;

    // 0x142262f15: mov r9b, byte ptr [rbp - 0x28]
    r9 = t159;

    // 0x142262f19: and r9b, byte ptr [rbp - 0x88]
    r9 = t160;

    // 0x142262f20: and r9b, byte ptr [rbp - 0x68]
    r9 = t161;

    // 0x142262f24: mov ecx, r10d
    rcx = t162;

    // 0x142262f27: and cl, r9b
    rcx = t163;

    // 0x142262f2a: add r9b, r10b
    r9 = t164;

    // 0x142262f2d: mov ebx, r9d
    rbx = t165;

    // 0x142262f30: sub bl, cl
    rbx = t166;

    // 0x142262f32: sub rdi, rax
    rdi = t167;

    // 0x142262f35: mov r13, qword ptr [rbp - 0x18]
    r13 = v6145;

    // 0x142262f3d: sub rdx, rdi
    rdx = v6573;

    // 0x142262f40: mov r15, r12
    r15 = v6229;

    // 0x142262f4b: lea rsi, [rax + rdi]
    rsi = v6557;

    // 0x142262f4f: add rsi, rdx
    rsi = v6675;

    // 0x142262f65: sub r11, rax
    r11 = t168;

    // 0x142262f68: sub r11, rdi
    r11 = v6720;

    // 0x142262f6b: sub r11, rdx
    r11 = v6728;

    // 0x142262f73: add rsi, r11
    rsi = v6677;

    // 0x142262f79: seta cl
    rcx = t169;

    // 0x142262f7f: sbb cl, 0
    rcx = t170;

    // 0x142262f82: shl cl, 5
    rcx = t171;

    // 0x142262f85: and bl, 0x1f
    rbx = t172;

    // 0x142262f88: or bl, cl
    rbx = t173;

    // 0x142262f91: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4102;

    // 0x142262f98: and rcx, r9
    rcx = t174;

    // 0x142262f9b: movzx r9d, bl
    r9 = t175;

    // 0x142262f9f: or r9, rcx
    r9 = t176;

    // 0x142262fac: imul rcx, r9
    rcx = t177;

    // 0x142262fb0: sub rcx, rax
    rcx = t178;

    // 0x142262fb3: sub rcx, rdi
    rcx = v6831;

    // 0x142262fb6: sub rcx, rdx
    rcx = v6839;

    // 0x142262fb9: sub rcx, r11
    rcx = v6847;

    // 0x142262fc1: add rcx, rsi
    rcx = v6748;

    // 0x142262fd8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3691;

    // 0x142262fdc: sub r12, rax
    r12 = t179;

    // 0x142262fe9: add r12, r8
    r12 = t180;

    // 0x142262fec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5720;

    // 0x142262ff4: or r13, qword ptr [rbp - 0x10]
    r13 = v5994;

    // 0x142262ffc: add rax, rcx
    rax = v6888;

    // 0x142263006: mov rax, qword ptr [rbp - 0xe0]
    rax = v4182;

    // 0x14226300d: lea r11, [r8 + rax]
    r11 = t181;

    // 0x142263015: add rcx, r11
    rcx = v6970;

    // 0x142263018: sub r12, rcx
    r12 = v6907;

    // 0x14226301b: mov rax, r12
    rax = v6982;

    // 0x142263026: mov rax, qword ptr [rbp - 0x50]
    rax = v4208;

    // 0x14226302a: mov ecx, eax
    rcx = t182;

    // 0x14226302c: and ecx, 0x14c85f
    rcx = t183;

    // 0x142263032: add ecx, ecx
    rcx = t184;

    // 0x142263039: lea edi, [rax + rdx]
    rdi = t185;

    // 0x142263041: and edi, esi
    rdi = t186;

    // 0x142263043: neg ecx
    rcx = t187;

    // 0x142263045: lea r14d, [rax + rcx]
    r14 = t188;

    // 0x142263049: add r14d, 0x214c85f
    r14 = t189;

    // 0x142263050: and r14d, esi
    r14 = t190;

    // 0x142263053: mov r10, rax
    r10 = v7007;

    // 0x142263056: shr r10, 0x1a
    r10 = t191;

    // 0x14226305a: mov rcx, rax
    rcx = v7007;

    // 0x14226305d: mov r13, rax
    r13 = v7007;

    // 0x142263060: shr rcx, 0x19
    rcx = t192;

    // 0x142263064: and ecx, 0xf15967
    rcx = t193;

    // 0x14226306f: setb r15b
    r15 = t194;

    // 0x142263078: seta sil
    rsi = t195;

    // 0x14226307c: add r10d, r15d
    r10 = t196;

    // 0x142263084: lea r9d, [r10 + rbx]
    r9 = t197;

    // 0x142263088: mov edi, r9d
    rdi = t197;

    // 0x14226308b: sub r9d, ecx
    r9 = t198;

    // 0x14226308e: sub r9d, esi
    r9 = t199;

    // 0x142263091: mov edx, r9d
    rdx = t199;

    // 0x142263094: shl r9, 0x1a
    r9 = t200;

    // 0x142263098: or r14, r9
    r14 = t201;

    // 0x1422630a0: and edi, eax
    rdi = t202;

    // 0x1422630a2: and edx, eax
    rdx = t203;

    // 0x1422630a4: mov r9, r13
    r9 = v7084;

    // 0x1422630a7: shr r9, 0x34
    r9 = t204;

    // 0x1422630ab: shr r13, 0x33
    r13 = t205;

    // 0x1422630af: and r13d, 0x390
    r13 = t206;

    // 0x1422630ba: setb al
    rax = t207;

    // 0x1422630c6: sete bl
    rbx = t208;

    // 0x1422630c9: and ebx, r15d
    rbx = t209;

    // 0x1422630cc: or ebx, eax
    rbx = t210;

    // 0x1422630d2: seta al
    rax = t211;

    // 0x1422630d7: add ecx, esi
    rcx = t212;

    // 0x1422630d9: sete dl
    rdx = t213;

    // 0x1422630dc: and edx, esi
    rdx = t214;

    // 0x1422630de: or edx, eax
    rdx = t215;

    // 0x1422630e0: or edx, r13d
    rdx = t216;

    // 0x1422630e3: add ebx, r9d
    rbx = t217;

    // 0x1422630e6: sub ebx, edx
    rbx = t218;

    // 0x1422630e8: add ebx, 0x1c8
    rbx = t219;

    // 0x1422630ee: shl rbx, 0x34
    rbx = t220;

    // 0x1422630fc: and r14, rax
    r14 = t221;

    // 0x1422630ff: or r14, rbx
    r14 = t222;

    // 0x142263106: sub r8, r11
    r8 = v6958;

    // 0x142263109: add r11, qword ptr [rbp - 0x58]
    r11 = v6939;

    // 0x14226310d: mov rax, qword ptr [rbp - 0x68]
    rax = v6992;

    // 0x142263111: sub r8, rax
    r8 = v7396;

    // 0x142263114: sub r12, rax
    r12 = v6982;

    // 0x142263117: add r11, rax
    r11 = v7404;

    // 0x14226311a: add r8, r14
    r8 = t223;

    // 0x14226311d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6243;

    // 0x142263125: sub r12, r8
    r12 = v7422;

    // 0x142263128: add r11, r8
    r11 = v7430;

    // 0x142263138: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6195;

    // 0x142263140: add rax, r12
    rax = v7470;

    // 0x142263151: mov rax, qword ptr [rbp - 0x150]
    rax = v4223;

    // 0x14226315c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4115;

    // 0x14226316e: sub r11, rax
    r11 = v7525;

    // 0x142263176: add r11, rax
    r11 = v7521;

    // 0x142263179: add rcx, r11
    rcx = v7511;

    // 0x14226317c: mov rdx, rcx
    rdx = v7553;

    // 0x14226317f: mov rax, rsi
    rax = v7446;

    // 0x142263182: or rax, qword ptr [rbp - 0x38]
    rax = v6229;

    // 0x142263186: mov rcx, rdi
    rcx = v7478;

    // 0x142263189: or rax, rdi
    rax = v7478;

    // 0x142263193: add r11, rdx
    r11 = v7561;

    // 0x142263196: mov rax, qword ptr [rbp - 0xd8]
    rax = v5266;

    // 0x1422631a2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3691;

    // 0x1422631a6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4128;

    // 0x1422631ad: sub rsi, rdx
    rsi = t224;

    // 0x1422631b6: or rdi, rcx
    rdi = v7626;

    // 0x1422631b9: mov r8, rcx
    r8 = v7572;

    // 0x1422631bc: mov rax, rsi
    rax = v7616;

    // 0x1422631bf: imul rax, rdi
    rax = v7642;

    // 0x1422631c7: add rax, rdx
    rax = t225;

    // 0x1422631db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3007;

    // 0x1422631f4: add rdx, rcx
    rdx = v7680;

    // 0x1422631fb: mov r9, qword ptr [rbp - 0x140]
    r9 = v6042;

    // 0x142263205: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4195;

    // 0x14226320c: or eax, ecx
    rax = t226;

    // 0x14226320e: lea esi, [r9 + rcx]
    rsi = t227;

    // 0x142263212: mov r8, rcx
    r8 = v7723;

    // 0x142263215: mov ecx, esi
    rcx = t227;

    // 0x142263217: sub esi, eax
    rsi = t228;

    // 0x142263219: mov rax, qword ptr [rbp - 0x60]
    rax = v4141;

    // 0x14226321d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4208;

    // 0x142263221: sub rax, rdx
    rax = t229;

    // 0x142263224: imul rax, rdi
    rax = v7753;

    // 0x142263228: add rax, rdx
    rax = t230;

    // 0x14226323b: and ecx, r14d
    rcx = t231;

    // 0x14226323e: and esi, r14d
    rsi = t232;

    // 0x142263241: mov r13, r8
    r13 = v7736;

    // 0x142263244: mov r10, r8
    r10 = v7736;

    // 0x142263247: shr r13, 0x17
    r13 = t233;

    // 0x14226324b: mov rdx, r9
    rdx = v7719;

    // 0x142263257: lea r8d, [rdx + r13]
    r8 = t234;

    // 0x14226325b: or edx, r13d
    rdx = t235;

    // 0x142263262: seta al
    rax = t236;

    // 0x14226326a: seta r15b
    r15 = t237;

    // 0x14226326e: add r8d, eax
    r8 = t238;

    // 0x142263271: mov ecx, r8d
    rcx = t238;

    // 0x142263274: and ecx, r14d
    rcx = t239;

    // 0x142263277: sub r8d, edx
    r8 = t240;

    // 0x14226327a: sub r8d, r15d
    r8 = t241;

    // 0x14226327d: and r14d, r8d
    r14 = t242;

    // 0x142263280: shl r8, 0x17
    r8 = t243;

    // 0x142263284: or rsi, r8
    rsi = t244;

    // 0x142263287: mov rdi, r10
    rdi = v7813;

    // 0x14226328a: shr rdi, 0x2e
    rdi = t245;

    // 0x14226328e: mov r10, r9
    r10 = v7719;

    // 0x142263298: or r8d, edi
    r8 = t246;

    // 0x1422632a0: seta r12b
    r12 = t247;

    // 0x1422632a4: add r13d, eax
    r13 = t248;

    // 0x1422632b0: sete bl
    rbx = t249;

    // 0x1422632b3: and ebx, eax
    rbx = t250;

    // 0x1422632b5: or ebx, r12d
    rbx = t251;

    // 0x1422632bd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5009;

    // 0x1422632c4: mov r14, qword ptr [rbp - 0x98]
    r14 = v5589;

    // 0x1422632cb: mov rcx, qword ptr [r14 + rcx]
    rcx = v4656;

    // 0x1422632d3: seta al
    rax = t252;

    // 0x1422632e0: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5198;

    // 0x1422632e7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5368;

    // 0x1422632f2: add edx, r15d
    rdx = t253;

    // 0x1422632f5: neg edx
    rdx = t254;

    // 0x1422632ff: sete cl
    rcx = t255;

    // 0x142263302: and ecx, r15d
    rcx = t256;

    // 0x142263305: or ecx, eax
    rcx = t257;

    // 0x142263307: add ecx, r8d
    rcx = t258;

    // 0x14226330a: add r10d, edi
    r10 = t259;

    // 0x14226330d: add r10d, ebx
    r10 = t260;

    // 0x142263310: sub r10d, ecx
    r10 = t261;

    // 0x14226331d: and rax, rsi
    rax = t262;

    // 0x142263320: shl r10, 0x2e
    r10 = t263;

    // 0x142263324: or rax, r10
    rax = t264;

    // 0x142263331: imul rdx, rax
    rdx = t265;

    // 0x142263335: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4154;

    // 0x14226333c: sub rax, rcx
    rax = t266;

    // 0x142263344: lea r14, [rax + rcx]
    r14 = v8196;

    // 0x142263348: sub rdx, r14
    rdx = t267;

    // 0x142263350: add r14, rdx
    r14 = v8210;

    // 0x142263353: add rdx, rax
    rdx = v8206;

    // 0x142263356: mov r15, rdx
    r15 = v8232;

    // 0x14226335c: mov r13, r15
    r13 = v8242;

    // 0x142263364: add r14, r13
    r14 = v8224;

    // 0x142263371: mov rax, r9
    rax = v7719;

    // 0x1422633f6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2673;

    // 0x1422633fd: mov r10, qword ptr [rbp - 0x70]
    r10 = v6316;

    // 0x142263404: mov r10, qword ptr [rbp - 0x90]
    r10 = v6867;

    // 0x14226340f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7484;

    // 0x14226341b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7659;

    // 0x142263426: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7765;

    // 0x142263431: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7700;

    // 0x142263454: add r9, rax
    r9 = v8614;

    // 0x142263457: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4154;

    // 0x14226345e: sub r15, rcx
    r15 = t268;

    // 0x142263461: add r15, r9
    r15 = t269;

    // 0x14226346e: imul rax, rcx
    rax = t270;

    // 0x142263472: sub rax, rdx
    rax = v8656;

    // 0x142263475: sub r15, r13
    r15 = v8646;

    // 0x142263478: sub rax, r13
    rax = v8660;

    // 0x14226347b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6243;

    // 0x142263483: add r14, r15
    r14 = v8256;

    // 0x142263486: sub rax, r15
    rax = v8676;

    // 0x142263489: mov r10, qword ptr [rbp - 0x20]
    r10 = v6195;

    // 0x142263491: add rax, r14
    rax = v8690;

    // 0x14226349b: mov eax, dword ptr [rbp - 0xc8]
    rax = t83;

    // 0x1422634a1: and al, byte ptr [rbp - 0x88]
    rax = t271;

    // 0x1422634a7: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3363;

    // 0x1422634b8: movzx eax, al
    rax = t272;

    // 0x1422634bb: or rax, rcx
    rax = t273;

    // 0x1422634c8: imul rcx, rax
    rcx = t274;

    // 0x1422634cc: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2792;

    // 0x1422634d3: sub rax, rsi
    rax = v8755;

    // 0x1422634da: sub rcx, rsi
    rcx = v8764;

    // 0x1422634dd: sub rcx, rax
    rcx = v8782;

    // 0x1422634e0: add rax, rsi
    rax = v8768;

    // 0x1422634e7: add rcx, rax
    rcx = v8798;

    // 0x1422634f1: mov r14, r8
    r14 = v8504;

    // 0x1422634f4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2805;

    // 0x1422634fb: sub rdx, rsi
    rdx = v8831;

    // 0x1422634fe: mov r11, qword ptr [rbp - 0x38]
    r11 = v6229;

    // 0x142263502: mov rax, r11
    rax = v8841;

    // 0x142263505: mov r9, qword ptr [rbp - 0x40]
    r9 = v5720;

    // 0x142263509: or rax, r9
    rax = v8845;

    // 0x14226350c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6921;

    // 0x142263510: or rax, r8
    rax = v8854;

    // 0x142263517: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4102;

    // 0x14226351e: sub rdi, rsi
    rdi = v8867;

    // 0x142263525: sub rdi, rax
    rdi = v8869;

    // 0x142263528: sub rdx, rax
    rdx = v8833;

    // 0x14226352f: add rcx, rdi
    rcx = v8895;

    // 0x142263532: mov rax, rdx
    rax = v8887;

    // 0x142263535: sub rax, rdi
    rax = v8907;

    // 0x14226353c: add rax, rcx
    rax = v8899;

    // 0x142263557: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4208;

    // 0x14226355b: sub rsi, rdi
    rsi = t275;

    // 0x142263568: lea rdx, [rsi + rcx]
    rdx = t276;

    // 0x14226356c: mov rax, r9
    rax = v8845;

    // 0x142263573: add rdi, rdx
    rdi = v8942;

    // 0x142263576: sub rsi, rdx
    rsi = v8951;

    // 0x142263579: mov r9, qword ptr [rbp - 0x48]
    r9 = v8049;

    // 0x142263587: mov rdx, r8
    rdx = v8854;

    // 0x142263592: sub rsi, rdx
    rsi = v8977;

    // 0x142263595: add rsi, rcx
    rsi = t277;

    // 0x142263598: mov rbx, rsi
    rbx = v9039;

    // 0x14226359f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5604;

    // 0x1422635a6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6097;

    // 0x1422635ad: sub rsi, rcx
    rsi = t278;

    // 0x1422635ba: add r8, rsi
    r8 = t279;

    // 0x1422635bd: mov r9, qword ptr [rbp - 0x18]
    r9 = v6145;

    // 0x1422635c5: add r8, rcx
    r8 = v9060;

    // 0x1422635e0: add r13, rcx
    r13 = v9102;

    // 0x1422635e8: sub rcx, r13
    rcx = v9098;

    // 0x1422635f5: add rax, rcx
    rax = v9124;

    // 0x142263615: sub rcx, rax
    rcx = v9116;

    // 0x142263622: add r9, rcx
    r9 = v9175;

    // 0x142263629: mov r12, qword ptr [rbp - 0x158]
    r12 = v4169;

    // 0x142263650: add r14, r12
    r14 = v9189;

    // 0x14226365d: mov rax, qword ptr [rbp - 0xd8]
    rax = v5266;

    // 0x142263667: sub r11, r12
    r11 = t280;

    // 0x142263674: add r12, r11
    r12 = t281;

    // 0x142263677: add r12, r15
    r12 = v9236;

    // 0x14226367a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6243;

    // 0x142263682: add r14, r12
    r14 = v9207;

    // 0x142263685: sub r15, r12
    r15 = v9203;

    // 0x142263688: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6195;

    // 0x142263690: add r15, r14
    r15 = v9258;

    // 0x142263693: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1422636a2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4182;

    // 0x1422636a9: mov r14, qword ptr [rbp - 0x78]
    r14 = v7378;

    // 0x1422636ad: sub r11, r14
    r11 = t282;

    // 0x1422636b0: mov r15, qword ptr [rbp - 0x58]
    r15 = v7633;

    // 0x1422636b4: imul r11, r15
    r11 = v9305;

    // 0x1422636b8: add r11, r14
    r11 = t283;

    // 0x1422636d0: mov rax, qword ptr [rbp - 0x108]
    rax = v4195;

    // 0x1422636d7: sub rax, r11
    rax = t284;

    // 0x1422636e4: add r14, rax
    r14 = t285;

    // 0x1422636e7: imul r14, r15
    r14 = v9359;

    // 0x1422636f8: add r15, r14
    r15 = t286;

    // 0x142263703: mov rax, qword ptr [rbp - 0x28]
    rax = v9016;

    // 0x142263707: mov r14, qword ptr [rbp - 0x48]
    r14 = v8995;

    // 0x14226370b: sub r14, rax
    r14 = v9402;

    // 0x14226370e: add rax, rdi
    rax = v8969;

    // 0x142263711: sub r14, rbx
    r14 = v9404;

    // 0x142263714: mov r11, qword ptr [rbp - 0x50]
    r11 = v9039;

    // 0x142263718: sub r11, rbx
    r11 = v9428;

    // 0x14226371b: add rax, rbx
    rax = v9412;

    // 0x142263722: mov r15, rdx
    r15 = v9252;

    // 0x142263725: sub r11, r14
    r11 = v9430;

    // 0x142263728: add rax, r14
    rax = v9438;

    // 0x14226372b: mov rdi, rax
    rdi = v9460;

    // 0x14226373f: add rax, r11
    rax = v9472;

    // 0x14226374a: add r10, r8
    r10 = v9088;

    // 0x142263772: mov rbx, rsi
    rbx = v9274;

    // 0x142263775: add rdx, rax
    rdx = v9531;

    // 0x14226378f: sub rcx, r9
    rcx = v9167;

    // 0x14226379c: add rdx, rcx
    rdx = v9578;

    // 0x1422637a3: sub rcx, rdx
    rcx = v9570;

    // 0x1422637b0: add rcx, rsi
    rcx = v9600;

    // 0x1422637b7: add rax, qword ptr [rbp - 0x128]
    rax = v3421;

    // 0x1422637be: add rax, r13
    rax = v9614;

    // 0x1422637c1: add rax, qword ptr [rbp - 0x10]
    rax = v9622;

    // 0x1422637c5: add rax, r9
    rax = v9630;

    // 0x1422637c8: add rax, rdx
    rax = v9638;

    // 0x1422637cb: add rax, rcx
    rax = v9646;

    // 0x1422637e6: pop rbp
    rbp = v2057;

    // 0x140476f80: mov rsp, r12
    rsp = v9288;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8519;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8532;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7593;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8556;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8569;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8712;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8810;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8921;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9280;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9319;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9381;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9484;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v9712;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v9762;

    // 0x1400ccdc3: mov rax, rcx
    rax = v9706;

    // 0x1400ccdc6: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v9706;

    // 0x1400ccdd3: imul r9, r8
    r9 = t287;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v9862;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t288;

    // 0x1400ccdde: mov rcx, r9
    rcx = v9862;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t289;

    // 0x1400ccde5: mov r10, rdx
    r10 = v9868;

    // 0x1400ccde8: shr r10, cl
    r10 = t290;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = 0x3f000;

    // 0x1400ccdf4: xor r10, r9
    r10 = t291;

    // 0x1400ccdf7: imul r10, r8
    r10 = t292;

    // 0x1400ccdfb: xor r10, rax
    r10 = t293;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t294;

    // 0x1400cce0b: imul r15, r10
    r15 = t295;

    // 0x1400cce0f: xor rdx, r9
    rdx = t296;

    // 0x1400cce12: imul rdx, r8
    rdx = t297;

    // 0x1400cce16: xor rdx, rax
    rdx = t298;

    // 0x1400cce23: imul rcx, rdx
    rcx = t299;

    // 0x1400cce31: xor rbx, rax
    rbx = t300;

    // 0x1400cce34: xor rbx, rcx
    rbx = t301;

    // 0x1400cce3e: sub rax, r15
    rax = t302;

    // 0x1400cce41: mov rcx, rbx
    rcx = v9966;

    // 0x1400cce44: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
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
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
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
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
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
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t345;
    *(uint8_t*)0x7fff001fef3e = t346;
    *(uint8_t*)0x7fff001fef3d = t347;
    *(uint8_t*)0x7fff001fef3c = t348;
    *(uint8_t*)0x7fff001fef3b = t349;
    *(uint8_t*)0x7fff001fef3a = t350;
    *(uint8_t*)0x7fff001fef39 = t351;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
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
    *(uint8_t*)0x7fff001fef67 = t359;
    *(uint8_t*)0x7fff001fef66 = t360;
    *(uint8_t*)0x7fff001fef65 = t361;
    *(uint8_t*)0x7fff001fef64 = t362;
    *(uint8_t*)0x7fff001fef63 = t363;
    *(uint8_t*)0x7fff001fef62 = t364;
    *(uint8_t*)0x7fff001fef61 = t365;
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
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t373;
    *(uint8_t*)0x7fff001fef9e = t374;
    *(uint8_t*)0x7fff001fef9d = t375;
    *(uint8_t*)0x7fff001fef9c = t376;
    *(uint8_t*)0x7fff001fef9b = t377;
    *(uint8_t*)0x7fff001fef9a = t378;
    *(uint8_t*)0x7fff001fef99 = t379;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046ba6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141397ed7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141397ee8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142262221: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142262234: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14226226b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t387;
    *(uint8_t*)0x7fff001fed16 = t388;
    *(uint8_t*)0x7fff001fed15 = t389;
    *(uint8_t*)0x7fff001fed14 = t390;
    *(uint8_t*)0x7fff001fed13 = t391;
    *(uint8_t*)0x7fff001fed12 = t392;
    *(uint8_t*)0x7fff001fed11 = t393;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x142262287: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2825;

    // 0x142262295: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd0c2e8e604ffe0c1;

    // 0x142262298: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422622a9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xd0c2e8e604ffe0c2;

    // 0x1422622bc: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf5dc25a4538a43b2;

    // 0x1422622c3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2927;

    // 0x1422622d1: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf5dc25a4538a43b1;

    // 0x142262308: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x14226232c: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3059;

    // 0x14226234d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3097;

    // 0x14226236e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3135;

    // 0x14226238f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3173;

    // 0x1422623b0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3211;

    // 0x1422623d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3249;

    // 0x1422623f2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3287;

    // 0x142262413: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x142262434: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x1b;
    *(uint8_t*)0x7fff001fed26 = 0x37;
    *(uint8_t*)0x7fff001fed25 = 0x3b;
    *(uint8_t*)0x7fff001fed24 = 0x93;
    *(uint8_t*)0x7fff001fed23 = 0x62;
    *(uint8_t*)0x7fff001fed22 = 0x43;
    *(uint8_t*)0x7fff001fed21 = 0x3f;
    *(uint64_t*)0x7fff001fed20 = v3363;

    // 0x142262455: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa2;
    *(uint8_t*)0x7fff001fed6e = 0xc9;
    *(uint8_t*)0x7fff001fed6d = 0x43;
    *(uint8_t*)0x7fff001fed6c = 0x8c;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x142262474: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x14226247e: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3421;

    // 0x14226248b: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3449;

    // 0x1422624bc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3505;

    // 0x1422624da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x7c;
    *(uint8_t*)0x7fff001fedae = 0xc8;
    *(uint8_t*)0x7fff001fedad = 0x3b;
    *(uint8_t*)0x7fff001fedac = 0x94;
    *(uint64_t*)0x7fff001feda8 = v3535;

    // 0x1422624f4: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3563;

    // 0x142262532: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3636;

    // 0x14226254c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3666;

    // 0x14226258f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v3691;

    // 0x142262605: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2908;

    // 0x142262624: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3912;

    // 0x142262630: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3929;

    // 0x14226263c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3946;

    // 0x142262648: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3963;

    // 0x142262654: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3980;

    // 0x142262660: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3997;

    // 0x142262676: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4026;

    // 0x142262685: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4043;

    // 0x14226268e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4058;

    // 0x1422626a4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0xe8;
    *(uint8_t*)0x7fff001fed1d = 0x87;
    *(uint8_t*)0x7fff001fed1c = 0x37;
    *(uint8_t*)0x7fff001fed1b = 0x20;
    *(uint8_t*)0x7fff001fed1a = 0x31;
    *(uint8_t*)0x7fff001fed19 = 0x38;
    *(uint64_t*)0x7fff001fed18 = v4089;

    // 0x1422626af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t401;
    *(uint8_t*)0x7fff001fed66 = t402;
    *(uint8_t*)0x7fff001fed65 = t403;
    *(uint8_t*)0x7fff001fed64 = t404;
    *(uint8_t*)0x7fff001fed63 = t405;
    *(uint8_t*)0x7fff001fed62 = t406;
    *(uint8_t*)0x7fff001fed61 = t407;
    *(uint64_t*)0x7fff001fed60 = v4102;

    // 0x1422626ba: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4115;

    // 0x1422626c5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t408;
    *(uint8_t*)0x7fff001fed4e = t409;
    *(uint8_t*)0x7fff001fed4d = t410;
    *(uint8_t*)0x7fff001fed4c = t411;
    *(uint8_t*)0x7fff001fed4b = t412;
    *(uint8_t*)0x7fff001fed4a = t413;
    *(uint8_t*)0x7fff001fed49 = t414;
    *(uint64_t*)0x7fff001fed48 = v4128;

    // 0x1422626d3: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t415;
    *(uint8_t*)0x7fff001fedd6 = t416;
    *(uint8_t*)0x7fff001fedd5 = t417;
    *(uint8_t*)0x7fff001fedd4 = t418;
    *(uint8_t*)0x7fff001fedd3 = t419;
    *(uint8_t*)0x7fff001fedd2 = t420;
    *(uint8_t*)0x7fff001fedd1 = t421;
    *(uint64_t*)0x7fff001fedd0 = v4141;

    // 0x1422626de: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t422;
    *(uint8_t*)0x7fff001fed46 = t423;
    *(uint8_t*)0x7fff001fed45 = t424;
    *(uint8_t*)0x7fff001fed44 = t425;
    *(uint8_t*)0x7fff001fed43 = t426;
    *(uint8_t*)0x7fff001fed42 = t427;
    *(uint8_t*)0x7fff001fed41 = t428;
    *(uint64_t*)0x7fff001fed40 = v4154;

    // 0x1422626f3: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t429;
    *(uint8_t*)0x7fff001fecde = t430;
    *(uint8_t*)0x7fff001fecdd = t431;
    *(uint8_t*)0x7fff001fecdc = t432;
    *(uint8_t*)0x7fff001fecdb = t433;
    *(uint8_t*)0x7fff001fecda = t434;
    *(uint8_t*)0x7fff001fecd9 = t435;
    *(uint64_t*)0x7fff001fecd8 = v4169;

    // 0x142262701: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v4182;

    // 0x14226270f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t443;
    *(uint8_t*)0x7fff001fed2e = t444;
    *(uint8_t*)0x7fff001fed2d = t445;
    *(uint8_t*)0x7fff001fed2c = t446;
    *(uint8_t*)0x7fff001fed2b = t447;
    *(uint8_t*)0x7fff001fed2a = t448;
    *(uint8_t*)0x7fff001fed29 = t449;
    *(uint64_t*)0x7fff001fed28 = v4195;

    // 0x14226271d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v4208;

    // 0x14226272f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4223;

    // 0x142262744: mov qword ptr [rsi + r15], rcx
    *(uint8_t*)0x7fff001fed07 = t457;
    *(uint8_t*)0x7fff001fed06 = t458;
    *(uint8_t*)0x7fff001fed05 = t459;
    *(uint8_t*)0x7fff001fed04 = t460;
    *(uint8_t*)0x7fff001fed03 = t461;
    *(uint8_t*)0x7fff001fed02 = t462;
    *(uint8_t*)0x7fff001fed01 = t463;
    *(uint64_t*)0x7fff001fed00 = v4236;

    // 0x142262748: mov qword ptr [r10 + r15], r8
    *(uint8_t*)0x7fff001fed07 = t408;
    *(uint8_t*)0x7fff001fed06 = t409;
    *(uint8_t*)0x7fff001fed05 = t410;
    *(uint8_t*)0x7fff001fed04 = t411;
    *(uint8_t*)0x7fff001fed03 = t412;
    *(uint8_t*)0x7fff001fed02 = t413;
    *(uint8_t*)0x7fff001fed01 = t414;
    *(uint64_t*)0x7fff001fed00 = v4128;

    // 0x142262752: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = t464;

    // 0x14226277f: mov qword ptr [rcx + rsi], r12
    *(uint8_t*)0x7fff001fed07 = t465;
    *(uint8_t*)0x7fff001fed06 = t466;
    *(uint8_t*)0x7fff001fed05 = t467;
    *(uint8_t*)0x7fff001fed04 = t468;
    *(uint8_t*)0x7fff001fed03 = t469;
    *(uint8_t*)0x7fff001fed02 = t470;
    *(uint8_t*)0x7fff001fed01 = t471;
    *(uint64_t*)0x7fff001fed00 = v4167;

    // 0x142262799: cmp r10, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1422627a3: mov qword ptr [rsi + rcx], r14
    *(uint64_t*)0x7fff001fed00 = v4115;

    // 0x1422627ab: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed07 = t415;
    *(uint8_t*)0x7fff001fed06 = t416;
    *(uint8_t*)0x7fff001fed05 = t417;
    *(uint8_t*)0x7fff001fed04 = t418;
    *(uint8_t*)0x7fff001fed03 = t419;
    *(uint8_t*)0x7fff001fed02 = t420;
    *(uint8_t*)0x7fff001fed01 = t421;
    *(uint64_t*)0x7fff001fed00 = v4141;

    // 0x1422627b3: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed07 = t443;
    *(uint8_t*)0x7fff001fed06 = t444;
    *(uint8_t*)0x7fff001fed05 = t445;
    *(uint8_t*)0x7fff001fed04 = t446;
    *(uint8_t*)0x7fff001fed03 = t447;
    *(uint8_t*)0x7fff001fed02 = t448;
    *(uint8_t*)0x7fff001fed01 = t449;
    *(uint64_t*)0x7fff001fed00 = v4195;

    // 0x1422627bb: mov qword ptr [rax + rcx], r9
    *(uint8_t*)0x7fff001fed07 = t429;
    *(uint8_t*)0x7fff001fed06 = t430;
    *(uint8_t*)0x7fff001fed05 = t431;
    *(uint8_t*)0x7fff001fed04 = t432;
    *(uint8_t*)0x7fff001fed03 = t433;
    *(uint8_t*)0x7fff001fed02 = t434;
    *(uint8_t*)0x7fff001fed01 = t435;
    *(uint64_t*)0x7fff001fed00 = v4169;

    // 0x1422627c5: mov r9d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1422627c8: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = t473;

    // 0x142262805: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed07 = t474;
    *(uint8_t*)0x7fff001fed06 = t475;
    *(uint8_t*)0x7fff001fed05 = t476;
    *(uint8_t*)0x7fff001fed04 = t477;
    *(uint8_t*)0x7fff001fed03 = t478;
    *(uint8_t*)0x7fff001fed02 = t479;
    *(uint8_t*)0x7fff001fed01 = t480;
    *(uint64_t*)0x7fff001fed00 = v4473;

    // 0x142262810: mov qword ptr [r11 + r10], rcx
    *(uint64_t*)0x7fff001fed00 = v4486;

    // 0x14226284a: mov edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t464;

    // 0x14226284d: and edx, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x14226285d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x14226289e: mov qword ptr [r10 + r14], rcx
    *(uint64_t*)0x7fff001fed00 = v4639;

    // 0x1422628ad: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed07 = 0x7c;
    *(uint8_t*)0x7fff001fed06 = 0xc8;
    *(uint8_t*)0x7fff001fed05 = 0x3b;
    *(uint8_t*)0x7fff001fed04 = 0x94;
    *(uint8_t*)0x7fff001fed03 = 0x19;
    *(uint8_t*)0x7fff001fed02 = 0x95;
    *(uint8_t*)0x7fff001fed01 = 0x50;
    *(uint64_t*)0x7fff001fed00 = v4656;

    // 0x1422628c5: cmp r8, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x1422628ff: mov eax, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x14226290f: cmp r8, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x14226291a: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t486;

    // 0x142262920: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x142262923: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = t489;
    *(uint8_t*)0x7fff001fed6a = t490;
    *(uint8_t*)0x7fff001fed69 = t491;
    *(uint32_t*)0x7fff001fed68 = v4793;

    // 0x142262929: and eax, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x14226292b: or eax, edx
    *(bytes<0>*)<sym> = t493;

    // 0x1422629cf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t494;
    *(uint8_t*)0x7fff001fee16 = t495;
    *(uint8_t*)0x7fff001fee15 = t496;
    *(uint8_t*)0x7fff001fee14 = t497;
    *(uint8_t*)0x7fff001fee13 = t498;
    *(uint8_t*)0x7fff001fee12 = t499;
    *(uint8_t*)0x7fff001fee11 = t500;
    *(uint64_t*)0x7fff001fee10 = v4825;

    // 0x1422629da: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4990;

    // 0x1422629e9: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v5009;

    // 0x142262a93: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xd4;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0x4d;
    *(uint8_t*)0x7fff001fed8c = 0x87;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0xc5;
    *(uint8_t*)0x7fff001fed89 = 0x2f;
    *(uint64_t*)0x7fff001fed88 = v5198;

    // 0x142262b38: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0xc;
    *(uint8_t*)0x7fff001fed91 = 0xcd;
    *(uint64_t*)0x7fff001fed90 = v5368;

    // 0x142262bf5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5589;

    // 0x142262bff: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0x41;
    *(uint8_t*)0x7fff001fed71 = 0x60;
    *(uint64_t*)0x7fff001fed70 = v5604;

    // 0x142262c55: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc54131cf401df7a;

    // 0x142262d56: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5994;

    // 0x142262dac: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v6097;

    // 0x142262dcf: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6145;

    // 0x142262ded: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6195;

    // 0x142262e1c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6243;

    // 0x142262e55: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x1b;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x14;
    *(uint8_t*)0x7fff001fedc4 = 0x49;
    *(uint8_t*)0x7fff001fedc3 = 0x37;
    *(uint8_t*)0x7fff001fedc2 = 0x28;
    *(uint8_t*)0x7fff001fedc1 = 0x58;
    *(uint64_t*)0x7fff001fedc0 = v6316;

    // 0x142262e98: and r8d, 0x385967
    *(bytes<0>*)<sym> = t508;

    // 0x142262e9f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t509;

    // 0x142262ea2: adc eax, 0
    *(bytes<0>*)<sym> = t510;

    // 0x142262ea8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t511;

    // 0x142262eab: sbb eax, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x142262eae: add eax, 0x3c2cb3
    *(bytes<0>*)<sym> = t513;

    // 0x142262ed0: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x7c;
    *(uint8_t*)0x7fff001fecf6 = 0xc8;
    *(uint8_t*)0x7fff001fecf5 = 0x3b;
    *(uint8_t*)0x7fff001fecf4 = 0x94;
    *(uint8_t*)0x7fff001fecf3 = 0x19;
    *(uint8_t*)0x7fff001fecf2 = 0x95;
    *(uint8_t*)0x7fff001fecf1 = 0x50;
    *(uint64_t*)0x7fff001fecf0 = v6042;

    // 0x142262ee0: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5720;

    // 0x142262f0a: mov r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t473;

    // 0x142262f24: mov ecx, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x142262f2d: mov ebx, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x142262f43: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6229;

    // 0x142262f55: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x27;
    *(uint8_t*)0x7fff001fed5e = 0x45;
    *(uint8_t*)0x7fff001fed5d = 0x5d;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0x36;
    *(uint8_t*)0x7fff001fed5a = 0x7e;
    *(uint8_t*)0x7fff001fed59 = 0xcc;
    *(uint64_t*)0x7fff001fed58 = v5266;

    // 0x142262f76: cmp r10b, r9b
    *(bytes<0>*)<sym> = t516;

    // 0x142262f7c: cmp r9b, bl
    *(bytes<0>*)<sym> = t517;

    // 0x142262f9b: movzx r9d, bl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x142262fc4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t520;
    *(uint8_t*)0x7fff001feda6 = t521;
    *(uint8_t*)0x7fff001feda5 = t522;
    *(uint8_t*)0x7fff001feda4 = t523;
    *(uint8_t*)0x7fff001feda3 = t524;
    *(uint8_t*)0x7fff001feda2 = t525;
    *(uint8_t*)0x7fff001feda1 = t526;
    *(uint64_t*)0x7fff001feda0 = v6867;

    // 0x142262ff8: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6921;

    // 0x142262fff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6939;

    // 0x142263022: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6992;

    // 0x14226302a: mov ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x14226302c: and ecx, 0x14c85f
    *(bytes<0>*)<sym> = t528;

    // 0x142263032: add ecx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x142263039: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t530;

    // 0x142263041: and edi, esi
    *(bytes<0>*)<sym> = t531;

    // 0x142263043: neg ecx
    *(bytes<0>*)<sym> = t532;

    // 0x142263045: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t533;

    // 0x142263049: add r14d, 0x214c85f
    *(bytes<0>*)<sym> = t534;

    // 0x142263050: and r14d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x142263064: and ecx, 0xf15967
    *(bytes<0>*)<sym> = t536;

    // 0x14226306d: cmp edi, edx
    *(bytes<0>*)<sym> = t537;

    // 0x142263075: cmp r14d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x14226307c: add r10d, r15d
    *(bytes<0>*)<sym> = t539;

    // 0x142263084: lea r9d, [r10 + rbx]
    *(bytes<0>*)<sym> = t540;

    // 0x14226308b: sub r9d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x14226308e: sub r9d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x1422630a0: and edi, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1422630a2: and edx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1422630af: and r13d, 0x390
    *(bytes<0>*)<sym> = t545;

    // 0x1422630b8: cmp edi, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x1422630bf: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t547;

    // 0x1422630c9: and ebx, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x1422630cc: or ebx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x1422630d0: cmp edx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x1422630d7: add ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1422630dc: and edx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x1422630de: or edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1422630e0: or edx, r13d
    *(bytes<0>*)<sym> = t554;

    // 0x1422630e3: add ebx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x1422630e6: sub ebx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1422630e8: add ebx, 0x1c8
    *(bytes<0>*)<sym> = t557;

    // 0x142263102: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t558;
    *(uint8_t*)0x7fff001fedbe = t559;
    *(uint8_t*)0x7fff001fedbd = t560;
    *(uint8_t*)0x7fff001fedbc = t561;
    *(uint8_t*)0x7fff001fedbb = t562;
    *(uint8_t*)0x7fff001fedba = t563;
    *(uint8_t*)0x7fff001fedb9 = t564;
    *(uint64_t*)0x7fff001fedb8 = v7378;

    // 0x142263143: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x4;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7484;

    // 0x1422631c3: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7633;

    // 0x1422631ca: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t565;
    *(uint8_t*)0x7fff001fed4e = t566;
    *(uint8_t*)0x7fff001fed4d = t567;
    *(uint8_t*)0x7fff001fed4c = t568;
    *(uint8_t*)0x7fff001fed4b = t569;
    *(uint8_t*)0x7fff001fed4a = t570;
    *(uint8_t*)0x7fff001fed49 = t571;
    *(uint64_t*)0x7fff001fed48 = v7659;

    // 0x1422631f7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v7700;

    // 0x14226320c: or eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x14226320e: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t573;

    // 0x142263217: sub esi, eax
    *(bytes<0>*)<sym> = t574;

    // 0x14226322b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t575;
    *(uint8_t*)0x7fff001fedd6 = t576;
    *(uint8_t*)0x7fff001fedd5 = t577;
    *(uint8_t*)0x7fff001fedd4 = t578;
    *(uint8_t*)0x7fff001fedd3 = t579;
    *(uint8_t*)0x7fff001fedd2 = t580;
    *(uint8_t*)0x7fff001fedd1 = t581;
    *(uint64_t*)0x7fff001fedd0 = v7765;

    // 0x14226323b: and ecx, r14d
    *(bytes<0>*)<sym> = t582;

    // 0x14226323e: and esi, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x142263257: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t584;

    // 0x14226325b: or edx, r13d
    *(bytes<0>*)<sym> = t585;

    // 0x142263260: cmp edi, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x142263268: cmp esi, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x14226326e: add r8d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x142263274: and ecx, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x142263277: sub r8d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x14226327a: sub r8d, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x14226327d: and r14d, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x142263298: or r8d, edi
    *(bytes<0>*)<sym> = t593;

    // 0x14226329e: cmp ebx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1422632a4: add r13d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1422632a9: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t596;

    // 0x1422632b3: and ebx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x1422632b5: or ebx, r12d
    *(bytes<0>*)<sym> = t598;

    // 0x1422632ba: cmp r14d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x1422632cf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8049;

    // 0x1422632ee: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v8068;

    // 0x1422632f2: add edx, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x1422632f5: neg edx
    *(bytes<0>*)<sym> = t601;

    // 0x1422632f9: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t602;

    // 0x142263302: and ecx, r15d
    *(bytes<0>*)<sym> = t603;

    // 0x142263305: or ecx, eax
    *(bytes<0>*)<sym> = t604;

    // 0x142263307: add ecx, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x14226330a: add r10d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x14226330d: add r10d, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x142263310: sub r10d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x14226338d: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfd955006;

    // 0x14226339b: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1422633c6: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x20ee507;

    // 0x1422633d4: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x20ee507;

    // 0x1422633e5: test r10d, 0x3c00001
    *(bytes<0>*)<sym> = 0x1c00000;

    // 0x1422633f4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfdc00000;

    // 0x142263401: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x14;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0x28;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v8506;

    // 0x14226340b: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t609;
    *(uint8_t*)0x7fff001fee4e = t610;
    *(uint8_t*)0x7fff001fee4d = t611;
    *(uint8_t*)0x7fff001fee4c = t612;
    *(uint8_t*)0x7fff001fee4b = t613;
    *(uint8_t*)0x7fff001fee4a = t614;
    *(uint8_t*)0x7fff001fee49 = t615;
    *(uint64_t*)0x7fff001fee48 = v8519;

    // 0x142263413: mov qword ptr [r8 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x4;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8532;

    // 0x142263417: mov qword ptr [r8 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7593;

    // 0x142263422: mov qword ptr [r8 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t616;
    *(uint8_t*)0x7fff001fee96 = t617;
    *(uint8_t*)0x7fff001fee95 = t618;
    *(uint8_t*)0x7fff001fee94 = t619;
    *(uint8_t*)0x7fff001fee93 = t620;
    *(uint8_t*)0x7fff001fee92 = t621;
    *(uint8_t*)0x7fff001fee91 = t622;
    *(uint64_t*)0x7fff001fee90 = v8556;

    // 0x14226342a: mov qword ptr [r8 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t623;
    *(uint8_t*)0x7fff001feece = t624;
    *(uint8_t*)0x7fff001feecd = t625;
    *(uint8_t*)0x7fff001feecc = t626;
    *(uint8_t*)0x7fff001feecb = t627;
    *(uint8_t*)0x7fff001feeca = t628;
    *(uint8_t*)0x7fff001feec9 = t629;
    *(uint64_t*)0x7fff001feec8 = v8569;

    // 0x142263435: mov qword ptr [r8 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8582;

    // 0x142263494: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t630;
    *(uint8_t*)0x7fff001fef2e = t631;
    *(uint8_t*)0x7fff001fef2d = t632;
    *(uint8_t*)0x7fff001fef2c = t633;
    *(uint8_t*)0x7fff001fef2b = t634;
    *(uint8_t*)0x7fff001fef2a = t635;
    *(uint8_t*)0x7fff001fef29 = t636;
    *(uint64_t*)0x7fff001fef28 = v8712;

    // 0x1422634b8: movzx eax, al
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x1422634ea: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8810;

    // 0x14226353f: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8921;

    // 0x142263583: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x7c;
    *(uint8_t*)0x7fff001fedee = 0xc8;
    *(uint8_t*)0x7fff001feded = 0x3b;
    *(uint8_t*)0x7fff001fedec = 0x94;
    *(uint8_t*)0x7fff001fedeb = 0x19;
    *(uint8_t*)0x7fff001fedea = 0x95;
    *(uint8_t*)0x7fff001fede9 = 0x40;
    *(uint64_t*)0x7fff001fede8 = v8995;

    // 0x14226358e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9016;

    // 0x14226359b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t639;
    *(uint8_t*)0x7fff001fede6 = t640;
    *(uint8_t*)0x7fff001fede5 = t641;
    *(uint8_t*)0x7fff001fede4 = t642;
    *(uint8_t*)0x7fff001fede3 = t643;
    *(uint8_t*)0x7fff001fede2 = t644;
    *(uint8_t*)0x7fff001fede1 = t645;
    *(uint64_t*)0x7fff001fede0 = v9039;

    // 0x1422635fc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9134;

    // 0x14226369a: mov qword ptr [r12 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t646;
    *(uint8_t*)0x7fff001fef66 = t647;
    *(uint8_t*)0x7fff001fef65 = t648;
    *(uint8_t*)0x7fff001fef64 = t649;
    *(uint8_t*)0x7fff001fef63 = t650;
    *(uint8_t*)0x7fff001fef62 = t651;
    *(uint8_t*)0x7fff001fef61 = t652;
    *(uint64_t*)0x7fff001fef60 = v9280;

    // 0x1422636bb: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t653;
    *(uint8_t*)0x7fff001fef96 = t654;
    *(uint8_t*)0x7fff001fef95 = t655;
    *(uint8_t*)0x7fff001fef94 = t656;
    *(uint8_t*)0x7fff001fef93 = t657;
    *(uint8_t*)0x7fff001fef92 = t658;
    *(uint8_t*)0x7fff001fef91 = t659;
    *(uint64_t*)0x7fff001fef90 = v9319;

    // 0x1422636fb: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v9381;

    // 0x142263742: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v9484;

    // 0x142263778: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9545;

    // 0x140476f83: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140476f88;

    // 0x140476f90: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140476f94;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9742;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefef = t667;
    *(uint8_t*)0x7fff001fefee = t668;
    *(uint8_t*)0x7fff001fefed = t669;
    *(uint8_t*)0x7fff001fefec = t670;
    *(uint8_t*)0x7fff001fefeb = t671;
    *(uint8_t*)0x7fff001fefea = t672;
    *(uint8_t*)0x7fff001fefe9 = t673;
    *(uint64_t*)0x7fff001fefe8 = v9718;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t674;
    *(uint8_t*)0x7fff001fefe6 = t675;
    *(uint8_t*)0x7fff001fefe5 = t676;
    *(uint8_t*)0x7fff001fefe4 = t677;
    *(uint8_t*)0x7fff001fefe3 = t678;
    *(uint8_t*)0x7fff001fefe2 = t679;
    *(uint8_t*)0x7fff001fefe1 = t680;
    *(uint64_t*)0x7fff001fefe0 = v9726;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v9758;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t688;
    *(uint8_t*)0x7fff001fefd6 = t689;
    *(uint8_t*)0x7fff001fefd5 = t690;
    *(uint8_t*)0x7fff001fefd4 = t691;
    *(uint8_t*)0x7fff001fefd3 = t692;
    *(uint8_t*)0x7fff001fefd2 = t693;
    *(uint8_t*)0x7fff001fefd1 = t694;
    *(uint64_t*)0x7fff001fefd0 = v9756;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0xce;
    *(uint64_t*)0x7fff001fefa8 = 0x1400cce46;

    // 0xef12bda206c5ca90: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t695;
    *(uint8_t*)0xef12bda206c5ca90 = t695;

    // 0xef12bda206c5ca92: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t696;
    *(uint8_t*)0xef12bda206c5ca90 = t696;

    // 0xef12bda206c5ca94: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t697;
    *(uint8_t*)0xef12bda206c5ca90 = t697;

    // 0xef12bda206c5ca96: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t698;
    *(uint8_t*)0xef12bda206c5ca90 = t698;

    // 0xef12bda206c5ca98: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t699;
    *(uint8_t*)0xef12bda206c5ca90 = t699;

    // 0xef12bda206c5ca9a: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t700;
    *(uint8_t*)0xef12bda206c5ca90 = t700;

    // 0xef12bda206c5ca9c: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t701;
    *(uint8_t*)0xef12bda206c5ca90 = t701;

    // 0xef12bda206c5ca9e: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t702;
    *(uint8_t*)0xef12bda206c5ca90 = t702;

    // 0xef12bda206c5caa0: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t703;
    *(uint8_t*)0xef12bda206c5ca90 = t703;

    // 0xef12bda206c5caa2: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t704;
    *(uint8_t*)0xef12bda206c5ca90 = t704;

    // 0xef12bda206c5caa4: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t705;
    *(uint8_t*)0xef12bda206c5ca90 = t705;

    // 0xef12bda206c5caa6: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t706;
    *(uint8_t*)0xef12bda206c5ca90 = t706;

    // 0xef12bda206c5caa8: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t707;
    *(uint8_t*)0xef12bda206c5ca90 = t707;

    // 0xef12bda206c5caaa: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t708;
    *(uint8_t*)0xef12bda206c5ca90 = t708;

    // 0xef12bda206c5caac: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t709;
    *(uint8_t*)0xef12bda206c5ca90 = t709;

    // 0xef12bda206c5caae: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t710;
    *(uint8_t*)0xef12bda206c5ca90 = t710;

    // 0xef12bda206c5cab0: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t711;
    *(uint8_t*)0xef12bda206c5ca90 = t711;

    // 0xef12bda206c5cab2: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t712;
    *(uint8_t*)0xef12bda206c5ca90 = t712;

    // 0xef12bda206c5cab4: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t713;
    *(uint8_t*)0xef12bda206c5ca90 = t713;

    // 0xef12bda206c5cab6: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t714;
    *(uint8_t*)0xef12bda206c5ca90 = t714;

    // 0xef12bda206c5cab8: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t715;
    *(uint8_t*)0xef12bda206c5ca90 = t715;

    // 0xef12bda206c5caba: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t716;
    *(uint8_t*)0xef12bda206c5ca90 = t716;

    // 0xef12bda206c5cabc: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t717;
    *(uint8_t*)0xef12bda206c5ca90 = t717;

    // 0xef12bda206c5cabe: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t718;
    *(uint8_t*)0xef12bda206c5ca90 = t718;

    // 0xef12bda206c5cac0: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t719;
    *(uint8_t*)0xef12bda206c5ca90 = t719;

    // 0xef12bda206c5cac2: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t720;
    *(uint8_t*)0xef12bda206c5ca90 = t720;

    // 0xef12bda206c5cac4: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t721;
    *(uint8_t*)0xef12bda206c5ca90 = t721;

    // 0xef12bda206c5cac6: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t722;
    *(uint8_t*)0xef12bda206c5ca90 = t722;

    // 0xef12bda206c5cac8: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t723;
    *(uint8_t*)0xef12bda206c5ca90 = t723;

    // 0xef12bda206c5caca: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t724;
    *(uint8_t*)0xef12bda206c5ca90 = t724;

    // 0xef12bda206c5cacc: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t725;
    *(uint8_t*)0xef12bda206c5ca90 = t725;

    // 0xef12bda206c5cace: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t726;
    *(uint8_t*)0xef12bda206c5ca90 = t726;

    // 0xef12bda206c5cad0: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t727;
    *(uint8_t*)0xef12bda206c5ca90 = t727;

    // 0xef12bda206c5cad2: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t728;
    *(uint8_t*)0xef12bda206c5ca90 = t728;

    // 0xef12bda206c5cad4: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t729;
    *(uint8_t*)0xef12bda206c5ca90 = t729;

    // 0xef12bda206c5cad6: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t730;
    *(uint8_t*)0xef12bda206c5ca90 = t730;

    // 0xef12bda206c5cad8: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t731;
    *(uint8_t*)0xef12bda206c5ca90 = t731;

    // 0xef12bda206c5cada: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t732;
    *(uint8_t*)0xef12bda206c5ca90 = t732;

    // 0xef12bda206c5cadc: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t733;
    *(uint8_t*)0xef12bda206c5ca90 = t733;

    // 0xef12bda206c5cade: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t734;
    *(uint8_t*)0xef12bda206c5ca90 = t734;

    // 0xef12bda206c5cae0: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t735;
    *(uint8_t*)0xef12bda206c5ca90 = t735;

    // 0xef12bda206c5cae2: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t736;
    *(uint8_t*)0xef12bda206c5ca90 = t736;

    // 0xef12bda206c5cae4: add byte ptr [rax], al
    *(uint8_t*)0xef12bda206c5ca90 = t737;
    *(uint8_t*)0xef12bda206c5ca90 = t737;
```
