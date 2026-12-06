# Devirtualized pseudocode — chain driver_140434072

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140434072` |
| seed | `0x3901947525d87d3` |
| insns_emulated | `4000` |
| expected_insns | `3797` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf2f3326b645f5e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1379 |
| raw mem_writes | 6603 |
| stmts after lifting | 3204 |
| constant-only writes before fold | 1853 |
| constant-only writes after fold  | 1853 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1097 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x12a79bce1fb4ac33
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xf2f3326b645f5e6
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
   t11 = (v4032 + v3682)
   t12 = (v4004 + v3516)
   t13 = (v4056 + v3682)
   t14 = (v4087 + v3516)
   t15 = (v4102 + v4094)
   t16 = (v4114 + v3516)
   t17 = (v4129 + v4121)
   t18 = (v4139 + v3682)
   t19 = (v4157 + v3682)
   t20 = (v4388 + v3516)
   t21 = (v4403 + v4395)
   t22 = (v4458 + v3516)
   t23 = (v4473 + v4465)
   t24 = (v4487 + v3516)
   t25 = (v4502 + v4494)
   t26 = (v4543 + v3682)
   t27 = (v4589 + v3682)
   t28 = (v4603 + v3682)
   t29 = (v4673 ^ v4669)
   t30 = (v4675 * v4669)
   t31 = (v4686 >> 0x3c)
   t32 = (v4712 >> 0x6)
   t33 = zext<?>(v4723)
   t34 = (v4716 >> (zext<64>(extract<7:0>(v4688)) & 0x3f))
   t35 = (v4726 ^ v4682)
   t36 = (v4742 ^ v4740)
   t37 = (v4744 * v4740)
   t38 = (v4755 >> 0x3c)
   t39 = (v4764 >> 0x6)
   t40 = zext<?>(v4775)
   t41 = (v4768 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t42 = (v4733 * v4669)
   t43 = (v4778 ^ v4751)
   t44 = (v4789 * v4740)
   t45 = (v4796 ^ v4785)
   t46 = (v4809 ^ v4807)
   t47 = (v4811 * v4807)
   t48 = (v4822 >> 0x3c)
   t49 = (v4831 >> 0x6)
   t50 = zext<?>(v4842)
   t51 = (v4835 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t52 = (v4852 + v4800)
   t53 = (v4845 ^ v4818)
   t54 = (v4862 * v4807)
   t55 = (v4869 ^ v4785)
   t56 = (v4882 ^ v4880)
   t57 = (v4884 * v4880)
   t58 = (v4895 >> 0x3c)
   t59 = (v4904 >> 0x6)
   t60 = zext<?>(v4915)
   t61 = (v4908 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t62 = (v4925 ^ v4873)
   t63 = (v4918 ^ v4891)
   t64 = (v4934 * v4880)
   t65 = (v4941 ^ v4785)
   t66 = (v4952 ^ v4945)
   t67 = (v4954 | v4927)
   t68 = concat(0x0, ((v5054 == 1) ? 0x1 : 0x0))
   t69 = (v5060 ^ v5058)
   t70 = (v5062 * v5058)
   t71 = (v5073 >> 0x3c)
   t72 = (v5082 >> 0x6)
   t73 = zext<?>(v5095)
   t74 = (v5088 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t75 = (v5098 ^ v5084)
   t76 = (v5105 * v5058)
   t77 = (v5112 ^ v4785)
   t78 = concat(0x0, ((v5131 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5137)
   t80 = (v4854 * v5138)
   t81 = (v5380 - v5156)
   t82 = (v5390 + v5156)
   t83 = (v5768 - v5760)
   t84 = (v5824 + v5770)
   t85 = (v6253 - v6245)
   t86 = (v6311 + v6255)
   t87 = (v6405 - v6403)
   t88 = (v6332 - v6245)
   t89 = (v6440 - v6428)
   t90 = (v6456 + v6448)
   t91 = (v6472 ^ v6468)
   t92 = (v6474 * v6468)
   t93 = (v6485 >> 0x3c)
   t94 = (v6494 >> 0x20)
   t95 = zext<?>(v6505)
   t96 = (v6498 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t97 = (v6508 ^ v6481)
   t98 = (v6515 * v6468)
   t99 = (v6526 ^ v6528)
  t100 = (v6530 * v6528)
  t101 = (v6541 >> 0x3c)
  t102 = (v6550 >> 0x20)
  t103 = zext<?>(v6563)
  t104 = (v6556 >> (zext<64>(extract<7:0>(v6543)) & 0x3f))
  t105 = (v6566 ^ v6537)
  t106 = (v6573 * v6528)
  t107 = (v6580 ^ v6522)
  t108 = concat(0x0, ((v6641 == 1) ? 0x1 : 0x0))
  t109 = (v6658 ^ v6656)
  t110 = (v6660 * v6656)
  t111 = (v6671 >> 0x3c)
  t112 = (v6680 >> 0x20)
  t113 = zext<?>(v6693)
  t114 = (v6686 >> (zext<64>(extract<7:0>(v6673)) & 0x3f))
  t115 = (v6696 ^ v6667)
  t116 = (v6703 * v6656)
  t117 = (v6710 ^ v6522)
  t118 = concat(0x0, ((v6736 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6740)
  t120 = (v6752 ^ v6750)
  t121 = (v6756 * v6750)
  t122 = (v6767 >> 0x3c)
  t123 = (v6776 >> 0x20)
  t124 = zext<?>(v6787)
  t125 = (v6780 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
  t126 = (v6790 ^ v6763)
  t127 = (v6814 * v6750)
  t128 = zext<?>(v6825)
  t129 = concat(extract<63:8>(v6826), (((v6641 == 1) ? 0x1 : 0x0) & ((v6736 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6826), ((((v6641 == 1) ? 0x1 : 0x0) & ((v6736 == 1) ? 0x1 : 0x0)) & 0x1))
  t131 = (v6821 ^ v6522)
  t132 = concat(0x0, ((v6864 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6874)
  t134 = (v6754 ^ v6877)
  t135 = (v6879 * v6877)
  t136 = (v6890 >> 0x3c)
  t137 = concat(extract<63:8>(v6866), 0x20)
  t138 = (v6899 >> 0x20)
  t139 = zext<?>(v6910)
  t140 = (v6903 >> (zext<64>(extract<7:0>(v6892)) & 0x3f))
  t141 = (v6913 ^ v6886)
  t142 = (v6933 * v6877)
  t143 = (v6940 ^ v6522)
  t144 = (v6962 - v6245)
  t145 = (v6972 - v6428)
  t146 = (v6980 - v6988)
  t147 = (v6998 + v6990)
  t148 = (v6403 + v2831)
  t149 = (v7008 + v6428)
  t150 = (v7016 + v6988)
  t151 = (v7032 + v7024)
  t152 = zext<?>(v7043)
  t153 = zext<?>(v7062)
  t154 = (v7000 * v7063)
  t155 = (v7034 + v7070)
  t156 = (v7115 + v2870)
  t157 = (v7144 * v7097)
  t158 = (v7136 + v7158)
  t159 = -(v7158)
  t160 = (v7197 >> 0x14)
  t161 = (v7206 - v7097)
  t162 = (v7208 + v7199)
  t163 = (v7162 + v7226)
  t164 = (v7170 - v7226)
  t165 = (v7238 * v7074)
  t166 = (v7257 + v7230)
  t167 = (v7320 * v7307)
  t168 = zext<?>(v7405)
  t169 = zext<?>(v7408)
  t170 = zext<?>(v7420)
  t171 = zext<?>(v7428)
  t172 = concat(extract<63:8>(v7409), 0x0)
  t173 = (v7398 | v7429)
  t174 = (v7490 | v7474)
  t175 = (v7504 * v7497)
  t176 = (v7512 * v7510)
  t177 = extract<127:64>((zext<?>(v7512) * 0x3eaf692040f9011a))
  t178 = (v7515 + v7506)
  t179 = (v7514 + v7527)
  t180 = ((v7537 + v7519) + zext<?>(v7531))
  t181 = (v7622 - v7624)
  t182 = (v7615 | v7224)
  t183 = (v7634 * v7626)
  t184 = (v7641 + v7624)
  t185 = (v7664 * v7497)
  t186 = (v7672 * v7670)
  t187 = extract<127:64>((zext<?>(v7672) * 0xe151e7615eb1d834))
  t188 = (v7675 + v7666)
  t189 = (v7674 + v7687)
  t190 = ((v7697 + v7679) + zext<?>(v7691))
  t191 = (v7770 * v7307)
  t192 = (v7834 * v7497)
  t193 = (v7842 * v7840)
  t194 = extract<127:64>((zext<?>(v7842) * 0x177c5de405761d72))
  t195 = (v7845 + v7836)
  t196 = (v7849 + v7859)
  t197 = ((v7869 + v7851) + zext<?>(v7863))
  t198 = concat(extract<63:8>(v8012), (((v6864 == 1) ? 0x1 : 0x0) & v7050))
  t199 = (v8023 + v6944)
  t200 = zext<?>(v8073)
  t201 = concat(extract<63:8>(v8074), (extract<7:0>(v8031) - 0x41))
  t202 = concat(extract<63:8>(v8074), ((extract<7:0>(v8031) - 0x41) - 0x2b))
  t203 = concat(extract<63:8>(v8074), (((extract<7:0>(v8031) - 0x41) - 0x2b) + 0x93))
  t204 = zext<?>(v8167)
  t205 = concat(extract<63:16>(v8168), (zext<16>((((extract<7:0>(v8031) - 0x41) - 0x2b) + 0x93)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))
  t206 = zext<?>(v8174)
  t207 = zext<?>(v8259)
  t208 = (v8275 * v8271)
  t209 = (v8281 * v8271)
  t210 = (v8277 + v8269)
  t211 = (v8295 - v8269)
  t212 = (v8297 + v8260)
  t213 = (v8287 + v8313)
  t214 = (v8283 - v8313)
  t215 = (v8325 * v7074)
  t216 = (v8333 + v8317)
  t217 = concat(extract<63:8>(v8313), 0x9f)
  t218 = concat(extract<63:8>(v8313), 0xc1)
  t219 = zext<?>(v8363)
  t220 = zext<?>(v8366)
  t221 = concat(extract<63:8>(v8367), (extract<7:0>(v8366) - 0xde))
  t222 = concat(extract<63:16>(v8313), 0x0)
  t223 = zext<?>(v8388)
  t224 = concat(0x0, (0x6c + extract<7:0>((zext<16>((((extract<7:0>(v8031) - 0x41) - 0x2b) + 0x93)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))))
  t225 = concat(extract<63:8>(v8384), 0x6b)
  t226 = concat(extract<63:8>(v8384), (0x6b - extract<7:0>((v8345 + v8384))))
  t227 = concat(extract<63:16>(v8313), zext<16>((0x6b - extract<7:0>((v8345 + v8384)))))
  t228 = zext<?>(v8433)
  t229 = concat(extract<63:8>(v8367), ((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))))
  t230 = concat(extract<63:8>(v8367), (((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))) + 0x2c))
  t231 = zext<?>(v8452)
  t232 = concat(extract<63:16>(v8453), (zext<16>((((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))) + 0x2c)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))
  t233 = concat(extract<63:8>(v8389), (extract<7:0>((v8345 + v8384)) + (0x6b - extract<7:0>((v8345 + v8384)))))
  t234 = concat(extract<63:8>(v8389), ((extract<7:0>((v8345 + v8384)) + (0x6b - extract<7:0>((v8345 + v8384)))) + extract<7:0>((zext<16>((((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))) + 0x2c)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))))
  t235 = concat(0x0, ((0x6c + extract<7:0>((zext<16>((((extract<7:0>(v8031) - 0x41) - 0x2b) + 0x93)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))) + 0x6d))
  t236 = concat(extract<63:8>(v8389), (((extract<7:0>((v8345 + v8384)) + (0x6b - extract<7:0>((v8345 + v8384)))) + extract<7:0>((zext<16>((((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))) + 0x2c)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))) + 0xd4))
  t237 = concat(extract<63:8>(v8175), 0x1)
  t238 = zext<?>(v8562)
  t239 = concat(extract<63:16>(v8563), 0xed)
  t240 = zext<?>(v8569)
  t241 = concat(extract<63:8>(v8012), 0x0)
  t242 = zext<?>(v8584)
  t243 = concat(extract<63:16>(v8585), 0x0)
  t244 = zext<?>(v8591)
  t245 = concat(extract<63:8>(v8592), 0xed)
  t246 = concat(extract<63:8>(v8587), 0x97)
  t247 = concat(extract<63:8>(v8587), 0xaa)
  t248 = zext<?>(v8616)
  t249 = concat(extract<63:8>(v8617), 0xed)
  t250 = concat(extract<63:8>(v8612), 0xd9)
  t251 = concat(extract<63:8>(v8612), 0xec)
  t252 = concat(extract<63:16>(v8585), 0xec)
  t253 = zext<?>(v8658)
  t254 = zext<?>(v8661)
  t255 = concat(extract<63:16>(v8662), 0x8c)
  t256 = zext<?>(v8668)
  t257 = concat(extract<63:8>(v8592), 0x57)
  t258 = concat(extract<63:8>(v8592), 0xcb)
  t259 = zext<?>(v8681)
  t260 = concat(extract<63:16>(v8682), 0x0)
  t261 = zext<?>(v8688)
  t262 = (v8031 >> 0x10)
  t263 = (v8988 - v8966)
  t264 = (v9011 - v9031)
  t265 = (v9035 + v8936)
  t266 = (v9043 * v7429)
  t267 = (v9065 + v9051)
  t268 = (v9073 >> 0x20)
  t269 = concat(extract<63:8>(v8659), 0xd9)
  t270 = concat(extract<63:8>(v8659), 0xb7)
  t271 = concat(extract<63:8>(v8689), 0x8c)
  t272 = concat(extract<63:8>(v8659), 0x0)
  t273 = zext<?>(v9450)
  t274 = concat(extract<63:16>(v9451), 0x0)
  t275 = zext<?>(v9457)
  t276 = concat(extract<63:8>(v9453), 0xfd)
  t277 = zext<?>(v9476)
  t278 = concat(extract<63:8>(v9477), 0x0)
  t279 = concat(extract<63:8>(v9472), 0x4)
  t280 = concat(extract<63:16>(v9451), 0x4)
  t281 = concat(extract<63:8>(v9499), 0x4)
  t282 = concat(extract<63:8>(v9499), 0xea)
  t283 = zext<?>(v9538)
  t284 = concat(extract<63:16>(v9539), 0x0)
  t285 = zext<?>(v9545)
  t286 = concat(extract<63:8>(v9541), 0x1)
  t287 = concat(extract<63:8>(v9546), 0x0)
  t288 = concat(extract<63:8>(v9546), 0x66)
  t289 = concat(extract<63:8>(v9546), 0xa7)
  t290 = (v9793 * v9795)
  t291 = (v9801 * v9795)
  t292 = (v9807 + v9803)
  t293 = (v9803 - v9817)
  t294 = (v9829 + v9821)
  t295 = (v9851 + v9843)
  t296 = (v9873 + v9865)
  t297 = (v9865 - v9883)
  t298 = (v9895 + v9887)
  t299 = (v9887 - v9905)
  t300 = (v9917 + v9909)
  t301 = (v9919 * v7074)
  t302 = (v9797 + v3084)
  t303 = (v9931 + v9817)
  t304 = (v9955 + v9883)
  t305 = (v9963 + v9905)
  t306 = (v9971 + v9927)
  t307 = (v9979 + v8693)
  t308 = (v9995 + v9987)
  t309 = (v10213 << 0x28)
  t310 = (v10237 * v10235)
  t311 = (v10243 >> 0x20)
  t312 = (v10252 >> 0x3c)
  t313 = (v10245 >> (zext<64>(extract<7:0>(v10254)) & 0x3f))
  t314 = (v10261 ^ v10239)
  t315 = (v10272 * v10235)
  t316 = (v10279 ^ v10226)
  t317 = (v10301 * v10283)
  t318 = (v10307 ^ v10303)
  t319 = (v10268 * v10283)
  t320 = (v10320 ^ v10270)
  t321 = zext<?>(v10331)
  t322 = (v10347 * v10283)
  t323 = (v10353 ^ v10226)
  t324 = (v10355 ^ v10349)
  t325 = (v10369 * v10283)
  t326 = (v10375 - v10371)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v2844)
  t412 = extract<55:48>(v2844)
  t413 = extract<47:40>(v2844)
  t414 = extract<39:32>(v2844)
  t415 = extract<31:24>(v2844)
  t416 = extract<23:16>(v2844)
  t417 = extract<15:8>(v2844)
  t418 = extract<63:56>(v2857)
  t419 = extract<55:48>(v2857)
  t420 = extract<47:40>(v2857)
  t421 = extract<39:32>(v2857)
  t422 = extract<31:24>(v2857)
  t423 = extract<23:16>(v2857)
  t424 = extract<15:8>(v2857)
  t425 = extract<63:56>(v2870)
  t426 = extract<55:48>(v2870)
  t427 = extract<47:40>(v2870)
  t428 = extract<39:32>(v2870)
  t429 = extract<31:24>(v2870)
  t430 = extract<23:16>(v2870)
  t431 = extract<15:8>(v2870)
  t432 = extract<63:56>(v2993)
  t433 = extract<55:48>(v2993)
  t434 = extract<47:40>(v2993)
  t435 = extract<39:32>(v2993)
  t436 = extract<31:24>(v2993)
  t437 = extract<23:16>(v2993)
  t438 = extract<15:8>(v2993)
  t439 = extract<63:56>(v3032)
  t440 = extract<55:48>(v3032)
  t441 = extract<47:40>(v3032)
  t442 = extract<39:32>(v3032)
  t443 = extract<31:24>(v3032)
  t444 = extract<23:16>(v3032)
  t445 = extract<15:8>(v3032)
  t446 = extract<63:56>(v3097)
  t447 = extract<55:48>(v3097)
  t448 = extract<47:40>(v3097)
  t449 = extract<39:32>(v3097)
  t450 = extract<31:24>(v3097)
  t451 = extract<23:16>(v3097)
  t452 = extract<15:8>(v3097)
  t453 = extract<63:56>(v3149)
  t454 = extract<55:48>(v3149)
  t455 = extract<47:40>(v3149)
  t456 = extract<39:32>(v3149)
  t457 = extract<31:24>(v3149)
  t458 = extract<23:16>(v3149)
  t459 = extract<15:8>(v3149)
  t460 = extract<63:56>(v3162)
  t461 = extract<55:48>(v3162)
  t462 = extract<47:40>(v3162)
  t463 = extract<39:32>(v3162)
  t464 = extract<31:24>(v3162)
  t465 = extract<23:16>(v3162)
  t466 = extract<15:8>(v3162)
  t467 = extract<63:56>(v4169)
  t468 = extract<55:48>(v4169)
  t469 = extract<47:40>(v4169)
  t470 = extract<39:32>(v4169)
  t471 = extract<31:24>(v4169)
  t472 = extract<23:16>(v4169)
  t473 = extract<15:8>(v4169)
  t474 = extract<63:56>(v4547)
  t475 = extract<55:48>(v4547)
  t476 = extract<47:40>(v4547)
  t477 = extract<39:32>(v4547)
  t478 = extract<31:24>(v4547)
  t479 = extract<23:16>(v4547)
  t480 = extract<15:8>(v4547)
  t481 = extract<31:0>(v4688)
  t482 = extract<31:0>(v4757)
  t483 = extract<31:0>(v4824)
  t484 = extract<31:0>(v4897)
  t485 = extract<63:56>(v4965)
  t486 = extract<55:48>(v4965)
  t487 = extract<47:40>(v4965)
  t488 = extract<39:32>(v4965)
  t489 = extract<31:24>(v4965)
  t490 = extract<23:16>(v4965)
  t491 = extract<15:8>(v4965)
  t492 = extract<63:56>(v4997)
  t493 = extract<55:48>(v4997)
  t494 = extract<47:40>(v4997)
  t495 = extract<39:32>(v4997)
  t496 = extract<31:24>(v4997)
  t497 = extract<23:16>(v4997)
  t498 = extract<15:8>(v4997)
  t499 = extract<63:56>(v5012)
  t500 = extract<55:48>(v5012)
  t501 = extract<47:40>(v5012)
  t502 = extract<39:32>(v5012)
  t503 = extract<31:24>(v5012)
  t504 = extract<23:16>(v5012)
  t505 = extract<15:8>(v5012)
  t506 = extract<31:0>(v5075)
  t507 = (v5116 - v5123)
  t508 = (extract<31:0>(v5135) & extract<31:0>(v5056))
  t509 = extract<63:56>(v5138)
  t510 = extract<55:48>(v5138)
  t511 = extract<47:40>(v5138)
  t512 = extract<39:32>(v5138)
  t513 = extract<31:24>(v5137)
  t514 = extract<23:16>(v5137)
  t515 = extract<15:8>(v5137)
  t516 = extract<63:56>(v6245)
  t517 = extract<55:48>(v6245)
  t518 = extract<47:40>(v6245)
  t519 = extract<39:32>(v6245)
  t520 = extract<31:24>(v6245)
  t521 = extract<23:16>(v6245)
  t522 = extract<15:8>(v6245)
  t523 = extract<31:0>(v6487)
  t524 = extract<31:0>(v6543)
  t525 = extract<63:56>(v6604)
  t526 = extract<55:48>(v6604)
  t527 = extract<47:40>(v6604)
  t528 = extract<39:32>(v6604)
  t529 = extract<31:24>(v6604)
  t530 = extract<23:16>(v6604)
  t531 = extract<15:8>(v6604)
  t532 = (v6619 - v6626)
  t533 = extract<31:0>(v6673)
  t534 = (v6714 - v6721)
  t535 = extract<31:0>(v6738)
  t536 = ((v6736 == 1) ? 0x1 : 0x0)
  t537 = extract<31:0>(v6769)
  t538 = extract<31:0>(v6643)
  t539 = (v6842 - v6849)
  t540 = extract<31:0>(v6872)
  t541 = extract<31:0>(v6892)
  t542 = extract<63:56>(v6944)
  t543 = extract<55:48>(v6944)
  t544 = extract<47:40>(v6944)
  t545 = extract<39:32>(v6944)
  t546 = extract<31:24>(v6944)
  t547 = extract<23:16>(v6944)
  t548 = extract<15:8>(v6944)
  t549 = ((((v6641 == 1) ? 0x1 : 0x0) & ((v6736 == 1) ? 0x1 : 0x0)) & 0x1)
  t550 = zext<?>(v7042)
  t551 = extract<31:24>(v7043)
  t552 = extract<23:16>(v7043)
  t553 = extract<15:8>(v7043)
  t554 = ((v6864 == 1) ? 0x1 : 0x0)
  t555 = (v7043 & v6874)
  t556 = extract<63:56>(v7076)
  t557 = extract<55:48>(v7076)
  t558 = extract<47:40>(v7076)
  t559 = extract<39:32>(v7076)
  t560 = extract<31:24>(v7076)
  t561 = extract<23:16>(v7076)
  t562 = extract<15:8>(v7076)
  t563 = extract<63:56>(v7117)
  t564 = extract<55:48>(v7117)
  t565 = extract<47:40>(v7117)
  t566 = extract<39:32>(v7117)
  t567 = extract<31:24>(v7117)
  t568 = extract<23:16>(v7117)
  t569 = extract<15:8>(v7117)
  t570 = extract<63:56>(v7074)
  t571 = extract<55:48>(v7074)
  t572 = extract<47:40>(v7074)
  t573 = extract<39:32>(v7074)
  t574 = extract<31:24>(v7062)
  t575 = extract<23:16>(v7062)
  t576 = extract<15:8>(v7062)
  t577 = extract<63:56>(v7261)
  t578 = extract<55:48>(v7261)
  t579 = extract<47:40>(v7261)
  t580 = extract<39:32>(v7261)
  t581 = extract<31:24>(v7261)
  t582 = extract<23:16>(v7261)
  t583 = extract<15:8>(v7261)
  t584 = extract<63:56>(v7332)
  t585 = extract<55:48>(v7332)
  t586 = extract<47:40>(v7332)
  t587 = extract<39:32>(v7332)
  t588 = extract<31:24>(v7332)
  t589 = extract<23:16>(v7332)
  t590 = extract<15:8>(v7332)
  t591 = (v7405 & 0x1)
  t592 = (extract<31:0>(v7418) & v6874)
  t593 = (v7420 & v7408)
  t594 = extract<63:56>(v7429)
  t595 = extract<55:48>(v7429)
  t596 = extract<47:40>(v7429)
  t597 = extract<39:32>(v7429)
  t598 = extract<31:24>(v7428)
  t599 = extract<23:16>(v7428)
  t600 = extract<15:8>(v7428)
  t601 = extract<63:56>(v7645)
  t602 = extract<55:48>(v7645)
  t603 = extract<47:40>(v7645)
  t604 = extract<39:32>(v7645)
  t605 = extract<31:24>(v7645)
  t606 = extract<23:16>(v7645)
  t607 = extract<15:8>(v7645)
  t608 = extract<63:56>(v7782)
  t609 = extract<55:48>(v7782)
  t610 = extract<47:40>(v7782)
  t611 = extract<39:32>(v7782)
  t612 = extract<31:24>(v7782)
  t613 = extract<23:16>(v7782)
  t614 = extract<15:8>(v7782)
  t615 = extract<31:0>(v8031)
  t616 = extract<31:0>(v8144)
  t617 = extract<31:0>(v8170)
  t618 = (extract<31:0>(v8257) & 0xfffff)
  t619 = (v8363 >> 0x8)
  t620 = extract<31:0>((v8345 + v8384))
  t621 = extract<31:0>(v8429)
  t622 = extract<31:0>(v8444)
  t623 = extract<31:0>(v8560)
  t624 = extract<31:0>(v8565)
  t625 = extract<31:0>(v8582)
  t626 = extract<31:0>(v8587)
  t627 = extract<31:0>(v8612)
  t628 = extract<31:0>(v8654)
  t629 = extract<31:0>(v8664)
  t630 = extract<31:0>(v8684)
  t631 = extract<63:56>(v8693)
  t632 = extract<55:48>(v8693)
  t633 = extract<47:40>(v8693)
  t634 = extract<39:32>(v8693)
  t635 = extract<31:24>(v8693)
  t636 = extract<23:16>(v8693)
  t637 = extract<15:8>(v8693)
  t638 = extract<63:56>(v8706)
  t639 = extract<55:48>(v8706)
  t640 = extract<47:40>(v8706)
  t641 = extract<39:32>(v8706)
  t642 = extract<31:24>(v8706)
  t643 = extract<23:16>(v8706)
  t644 = extract<15:8>(v8706)
  t645 = extract<63:56>(v8719)
  t646 = extract<55:48>(v8719)
  t647 = extract<47:40>(v8719)
  t648 = extract<39:32>(v8719)
  t649 = extract<31:24>(v8719)
  t650 = extract<23:16>(v8719)
  t651 = extract<15:8>(v8719)
  t652 = extract<63:56>(v8758)
  t653 = extract<55:48>(v8758)
  t654 = extract<47:40>(v8758)
  t655 = extract<39:32>(v8758)
  t656 = extract<31:24>(v8758)
  t657 = extract<23:16>(v8758)
  t658 = extract<15:8>(v8758)
  t659 = extract<63:56>(v8797)
  t660 = extract<55:48>(v8797)
  t661 = extract<47:40>(v8797)
  t662 = extract<39:32>(v8797)
  t663 = extract<31:24>(v8797)
  t664 = extract<23:16>(v8797)
  t665 = extract<15:8>(v8797)
  t666 = extract<63:56>(v8337)
  t667 = extract<55:48>(v8337)
  t668 = extract<47:40>(v8337)
  t669 = extract<39:32>(v8337)
  t670 = extract<31:24>(v8337)
  t671 = extract<23:16>(v8337)
  t672 = extract<15:8>(v8337)
  t673 = (((extract<7:0>((v8345 + v8384)) + (0x6b - extract<7:0>((v8345 + v8384)))) + extract<7:0>((zext<16>((((extract<7:0>(v8366) - 0xde) - (0x6b - extract<7:0>((v8345 + v8384)))) + 0x2c)) * zext<16>((((v6864 == 1) ? 0x1 : 0x0) & v7050))))) + 0xd4)
  t674 = extract<31:24>(v9073)
  t675 = extract<23:16>(v9073)
  t676 = extract<15:8>(v9073)
  t677 = extract<7:0>(v9073)
  t678 = extract<31:0>(v9073)
  t679 = extract<15:8>(v9088)
  t680 = extract<7:0>(v9088)
  t681 = extract<15:0>(v9088)
  t682 = extract<31:0>(v9448)
  t683 = extract<31:0>(v9453)
  t684 = extract<31:0>(v9472)
  t685 = extract<31:0>(v9541)
  t686 = extract<63:56>(v10067)
  t687 = extract<55:48>(v10067)
  t688 = extract<47:40>(v10067)
  t689 = extract<39:32>(v10067)
  t690 = extract<31:24>(v10067)
  t691 = extract<23:16>(v10067)
  t692 = extract<15:8>(v10067)
  t693 = extract<63:56>(v10043)
  t694 = extract<55:48>(v10043)
  t695 = extract<47:40>(v10043)
  t696 = extract<39:32>(v10043)
  t697 = extract<31:24>(v10043)
  t698 = extract<23:16>(v10043)
  t699 = extract<15:8>(v10043)
  t700 = extract<63:56>(v10065)
  t701 = extract<55:48>(v10065)
  t702 = extract<47:40>(v10065)
  t703 = extract<39:32>(v10065)
  t704 = extract<31:24>(v10065)
  t705 = extract<23:16>(v10065)
  t706 = extract<15:8>(v10065)
  t707 = extract<63:56>(v10051)
  t708 = extract<55:48>(v10051)
  t709 = extract<47:40>(v10051)
  t710 = extract<39:32>(v10051)
  t711 = extract<31:24>(v10051)
  t712 = extract<23:16>(v10051)
  t713 = extract<15:8>(v10051)
  t714 = extract<63:56>(v10083)
  t715 = extract<55:48>(v10083)
  t716 = extract<47:40>(v10083)
  t717 = extract<39:32>(v10083)
  t718 = extract<31:24>(v10083)
  t719 = extract<23:16>(v10083)
  t720 = extract<15:8>(v10083)
  t721 = extract<63:56>(v10073)
  t722 = extract<55:48>(v10073)
  t723 = extract<47:40>(v10073)
  t724 = extract<39:32>(v10073)
  t725 = extract<31:24>(v10073)
  t726 = extract<23:16>(v10073)
  t727 = extract<15:8>(v10073)
  t728 = extract<63:56>(v10081)
  t729 = extract<55:48>(v10081)
  t730 = extract<47:40>(v10081)
  t731 = extract<39:32>(v10081)
  t732 = extract<31:24>(v10081)
  t733 = extract<23:16>(v10081)
  t734 = extract<15:8>(v10081)
  t735 = extract<31:0>(v10324)
  t736 = extract<7:0>(v10371)
  t737 = (0x2 * extract<7:0>(v10371))
  t738 = (0x3 * extract<7:0>(v10371))
  t739 = (0x4 * extract<7:0>(v10371))
  t740 = (0x5 * extract<7:0>(v10371))
  t741 = (0x6 * extract<7:0>(v10371))
  t742 = (0x7 * extract<7:0>(v10371))
  t743 = (0x8 * extract<7:0>(v10371))
  t744 = (0x9 * extract<7:0>(v10371))
  t745 = (0xa * extract<7:0>(v10371))
  t746 = (0xb * extract<7:0>(v10371))
  t747 = (0xc * extract<7:0>(v10371))
  t748 = (0xd * extract<7:0>(v10371))
  t749 = (0xe * extract<7:0>(v10371))
  t750 = (0xf * extract<7:0>(v10371))
  t751 = (0x10 * extract<7:0>(v10371))
  t752 = (0x11 * extract<7:0>(v10371))
  t753 = (0x12 * extract<7:0>(v10371))
  t754 = (0x13 * extract<7:0>(v10371))
  t755 = (0x14 * extract<7:0>(v10371))
  t756 = (0x15 * extract<7:0>(v10371))
  t757 = (0x16 * extract<7:0>(v10371))
  t758 = (0x17 * extract<7:0>(v10371))
  t759 = (0x18 * extract<7:0>(v10371))
  t760 = (0x19 * extract<7:0>(v10371))
  t761 = (0x1a * extract<7:0>(v10371))
  t762 = (0x1b * extract<7:0>(v10371))
  t763 = (0x1c * extract<7:0>(v10371))
  t764 = (0x1d * extract<7:0>(v10371))
  t765 = (0x1e * extract<7:0>(v10371))
  t766 = (0x1f * extract<7:0>(v10371))
  t767 = (0x20 * extract<7:0>(v10371))
  t768 = (0x21 * extract<7:0>(v10371))
  t769 = (0x22 * extract<7:0>(v10371))
  t770 = (0x23 * extract<7:0>(v10371))
  t771 = (0x24 * extract<7:0>(v10371))
  t772 = (0x25 * extract<7:0>(v10371))
  t773 = (0x26 * extract<7:0>(v10371))
  t774 = (0x27 * extract<7:0>(v10371))
  t775 = (0x28 * extract<7:0>(v10371))
  t776 = (0x29 * extract<7:0>(v10371))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140231ae1: mov rax, qword ptr [r12]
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

    // 0x141ced290: imul rdx, r11
    rdx = v2970;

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

    // 0x141ced3d3: imul rdi, r11
    rdi = v3323;

    // 0x141ced409: add rdi, rcx
    rdi = t4;

    // 0x141ced416: add r8, rdi
    r8 = t5;

    // 0x141ced426: add rdi, rcx
    rdi = t6;

    // 0x141ced433: add rcx, rdi
    rcx = t7;

    // 0x141ced44e: imul r8, r11
    r8 = v3409;

    // 0x141ced456: imul rcx, r11
    rcx = v3436;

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

    // 0x141ced60b: imul r8, rsi
    r8 = v3604;

    // 0x141ced60f: add r8, r14
    r8 = t11;

    // 0x141ced612: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2921;

    // 0x141ced616: imul r8, rdi
    r8 = v4036;

    // 0x141ced625: lea rax, [rdx + r13]
    rax = t12;

    // 0x141ced629: imul rax, rsi
    rax = v4054;

    // 0x141ced62d: add rax, r14
    rax = t13;

    // 0x141ced630: imul rax, rdi
    rax = v4060;

    // 0x141ced634: mov r8, rdi
    r8 = v4044;

    // 0x141ced648: add rax, r13
    rax = t14;

    // 0x141ced655: add rdx, rax
    rdx = t15;

    // 0x141ced665: add rax, r13
    rax = t16;

    // 0x141ced672: add rdi, rax
    rdi = t17;

    // 0x141ced675: imul rdx, rsi
    rdx = v4104;

    // 0x141ced679: add rdx, r14
    rdx = t18;

    // 0x141ced67c: imul rdx, r8
    rdx = v4143;

    // 0x141ced684: imul rdi, rsi
    rdi = v4131;

    // 0x141ced688: add rdi, r14
    rdi = t19;

    // 0x141ced68b: imul rdi, r8
    rdi = v4161;

    // 0x141ced6a4: mov r8, rcx
    r8 = v4052;

    // 0x141ced6ab: mov r10, rdx
    r10 = v4155;

    // 0x141ced6d2: or rdi, r10
    rdi = v4273;

    // 0x141ced709: or rdi, rax
    rdi = v4361;

    // 0x141ced720: add rax, r13
    rax = t20;

    // 0x141ced72d: add rcx, rax
    rcx = t21;

    // 0x141ced730: mov r8, rcx
    r8 = v4405;

    // 0x141ced733: mov r9, qword ptr [rbp - 0x18]
    r9 = v3045;

    // 0x141ced75e: mov rdi, rcx
    rdi = v4446;

    // 0x141ced76e: add rax, r13
    rax = t22;

    // 0x141ced77b: add rcx, rax
    rcx = t23;

    // 0x141ced77e: mov rdx, rcx
    rdx = v4475;

    // 0x141ced78e: add rax, r13
    rax = t24;

    // 0x141ced79b: add rcx, rax
    rcx = t25;

    // 0x141ced79e: mov rax, r9
    rax = v4419;

    // 0x141ced7b6: imul r8, rsi
    r8 = v4413;

    // 0x141ced7ba: add r8, r14
    r8 = t26;

    // 0x141ced7c1: imul rdi, rsi
    rdi = v4454;

    // 0x141ced7cc: imul rdx, rsi
    rdx = v4483;

    // 0x141ced7d0: add rdx, r14
    rdx = t27;

    // 0x141ced7d3: mov r13, rdx
    r13 = v4593;

    // 0x141ced7d6: imul rcx, rsi
    rcx = v4504;

    // 0x141ced7da: add rcx, r14
    rcx = t28;

    // 0x141ced7dd: mov r12, rcx
    r12 = v4607;

    // 0x141ced7e0: imul rax, rsi
    rax = v4524;

    // 0x141ced7e7: mov rdi, rax
    rdi = v4621;

    // 0x141ced81c: mov r14, qword ptr [rbp - 0x40]
    r14 = v2993;

    // 0x141ced820: mov rax, r14
    rax = v4671;

    // 0x141ced823: xor rax, r9
    rax = t29;

    // 0x141ced826: imul rax, r9
    rax = t30;

    // 0x141ced82a: mov rsi, rax
    rsi = v4682;

    // 0x141ced82d: shr rsi, 0x3c
    rsi = t31;

    // 0x141ced83a: mov r8, rax
    r8 = v4682;

    // 0x141ced83f: shr r8, cl
    r8 = t32;

    // 0x141ced842: mov ecx, esi
    rcx = t33;

    // 0x141ced844: shr r8, cl
    r8 = t34;

    // 0x141ced847: xor r8, rax
    r8 = t35;

    // 0x141ced854: mov r10, r14
    r10 = v4671;

    // 0x141ced857: xor r10, rax
    r10 = t36;

    // 0x141ced85a: imul r10, rax
    r10 = t37;

    // 0x141ced85e: mov rsi, r10
    rsi = v4751;

    // 0x141ced861: shr rsi, 0x3c
    rsi = t38;

    // 0x141ced865: mov r11, r10
    r11 = v4751;

    // 0x141ced86a: shr r11, cl
    r11 = t39;

    // 0x141ced86d: mov ecx, esi
    rcx = t40;

    // 0x141ced86f: shr r11, cl
    r11 = t41;

    // 0x141ced872: imul r8, r9
    r8 = t42;

    // 0x141ced876: xor r11, r10
    r11 = t43;

    // 0x141ced879: imul r11, rax
    r11 = t44;

    // 0x141ced87d: xor r11, r8
    r11 = t45;

    // 0x141ced88a: mov rbx, r14
    rbx = v4671;

    // 0x141ced88d: xor rbx, rax
    rbx = t46;

    // 0x141ced890: imul rbx, rax
    rbx = t47;

    // 0x141ced894: mov rsi, rbx
    rsi = v4818;

    // 0x141ced897: shr rsi, 0x3c
    rsi = t48;

    // 0x141ced89b: mov r10, rbx
    r10 = v4818;

    // 0x141ced8a0: shr r10, cl
    r10 = t49;

    // 0x141ced8a3: mov ecx, esi
    rcx = t50;

    // 0x141ced8a5: shr r10, cl
    r10 = t51;

    // 0x141ced8b2: add r9, r11
    r9 = t52;

    // 0x141ced8b5: xor r10, rbx
    r10 = t53;

    // 0x141ced8b8: imul r10, rax
    r10 = t54;

    // 0x141ced8bc: xor r10, r8
    r10 = t55;

    // 0x141ced8c9: mov r11, r14
    r11 = v4671;

    // 0x141ced8cc: xor r11, rax
    r11 = t56;

    // 0x141ced8cf: imul r11, rax
    r11 = t57;

    // 0x141ced8d3: mov rsi, r11
    rsi = v4891;

    // 0x141ced8d6: shr rsi, 0x3c
    rsi = t58;

    // 0x141ced8da: mov rbx, r11
    rbx = v4891;

    // 0x141ced8df: shr rbx, cl
    rbx = t59;

    // 0x141ced8e2: mov ecx, esi
    rcx = t60;

    // 0x141ced8e4: shr rbx, cl
    rbx = t61;

    // 0x141ced8f1: xor rcx, r10
    rcx = t62;

    // 0x141ced8f4: xor rbx, r11
    rbx = t63;

    // 0x141ced8f7: imul rbx, rax
    rbx = t64;

    // 0x141ced8fb: xor rbx, r8
    rbx = t65;

    // 0x141ced908: xor rax, rbx
    rax = t66;

    // 0x141ced90b: mov r10, qword ptr [rbp - 0x30]
    r10 = v2921;

    // 0x141ced90f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4547;

    // 0x141ced913: imul rsi, r10
    rsi = v4963;

    // 0x141ced91b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4570;

    // 0x141ced91f: imul rsi, r10
    rsi = v4980;

    // 0x141ced927: imul r13, r10
    r13 = v4601;

    // 0x141ced932: imul r12, r10
    r12 = v4615;

    // 0x141ced93d: imul rdi, r10
    rdi = v4629;

    // 0x141ced947: or rax, rcx
    rax = t67;

    // 0x141ced94a: sete bl
    rbx = t68;

    // 0x141ced957: mov rcx, r14
    rcx = v4671;

    // 0x141ced95a: xor rcx, rax
    rcx = t69;

    // 0x141ced95d: imul rcx, rax
    rcx = t70;

    // 0x141ced961: mov rsi, rcx
    rsi = v5069;

    // 0x141ced964: shr rsi, 0x3c
    rsi = t71;

    // 0x141ced968: mov r10, rcx
    r10 = v5069;

    // 0x141ced96b: mov rdi, rcx
    rdi = v5069;

    // 0x141ced970: shr r10, cl
    r10 = t72;

    // 0x141ced973: mov ecx, esi
    rcx = t73;

    // 0x141ced975: shr r10, cl
    r10 = t74;

    // 0x141ced978: xor r10, rdi
    r10 = t75;

    // 0x141ced97b: imul r10, rax
    r10 = t76;

    // 0x141ced97f: xor r10, r8
    r10 = t77;

    // 0x141ced994: sete al
    rax = t78;

    // 0x141ced997: and eax, ebx
    rax = t79;

    // 0x141ced9a0: imul r9, rax
    r9 = t80;

    // 0x141ced9db: mov r12, qword ptr [rbp - 0x38]
    r12 = v3188;

    // 0x141ced9df: mov r8, r12
    r8 = v5213;

    // 0x141ced9e9: mov rsi, r8
    rsi = v5224;

    // 0x141ced9fd: mov r11, r8
    r11 = v5224;

    // 0x141ceda1b: mov r8, r12
    r8 = v5213;

    // 0x141ceda25: mov rsi, r8
    rsi = v5307;

    // 0x141ceda2c: mov r10, r8
    r10 = v5307;

    // 0x141ceda5b: sub r8, r9
    r8 = t81;

    // 0x141ceda5e: imul r8, rax
    r8 = v5382;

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
    r8 = t82;

    // 0x141cedb80: mov rax, r14
    rax = v5742;

    // 0x141cedb83: sub rax, r8
    rax = t83;

    // 0x141cedb90: mov r13, r12
    r13 = v5213;

    // 0x141cedb93: mov r15, r12
    r15 = v5213;

    // 0x141cedb9d: mov rsi, r15
    rsi = v5791;

    // 0x141cedba4: mov r11, r15
    r11 = v5791;

    // 0x141cedbbb: add r12, rax
    r12 = t84;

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
    rax = t85;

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
    rcx = t86;

    // 0x141cedd70: mov rax, qword ptr [rbp - 0x50]
    rax = v2872;

    // 0x141cedd74: mov r13, qword ptr [rbp - 0x30]
    r13 = v2921;

    // 0x141cedd82: lea r8, [r12 + rcx]
    r8 = v6245;

    // 0x141cedd90: sub r11, r8
    r11 = t87;

    // 0x141cedd9a: imul r11, rax
    r11 = v6407;

    // 0x141cedd9e: sub rsi, r12
    rsi = t88;

    // 0x141cedda1: sub rsi, rcx
    rsi = v6432;

    // 0x141cedda4: sub rsi, r11
    rsi = t89;

    // 0x141ceddb1: add rax, rsi
    rax = t90;

    // 0x141ceddb4: mov r12, rax
    r12 = v6458;

    // 0x141ceddc1: mov r9, qword ptr [rbp - 0x78]
    r9 = v3032;

    // 0x141ceddc5: mov rsi, r9
    rsi = v6470;

    // 0x141ceddc8: xor rsi, rax
    rsi = t91;

    // 0x141ceddcb: imul rsi, rax
    rsi = t92;

    // 0x141ceddcf: mov rdx, rsi
    rdx = v6481;

    // 0x141ceddd2: shr rdx, 0x3c
    rdx = t93;

    // 0x141ceddd6: mov r10, rsi
    r10 = v6481;

    // 0x141cedddc: shr r10, cl
    r10 = t94;

    // 0x141cedddf: mov ecx, edx
    rcx = t95;

    // 0x141cedde1: shr r10, cl
    r10 = t96;

    // 0x141cedde4: xor r10, rsi
    r10 = t97;

    // 0x141cedde7: imul r10, rax
    r10 = t98;

    // 0x141ceddeb: mov rax, r9
    rax = v6470;

    // 0x141ceddf8: xor rax, rbx
    rax = t99;

    // 0x141ceddfb: imul rax, rbx
    rax = t100;

    // 0x141ceddff: mov rdx, rax
    rdx = v6537;

    // 0x141cede02: shr rdx, 0x3c
    rdx = t101;

    // 0x141cede06: mov rsi, rax
    rsi = v6537;

    // 0x141cede0f: shr rsi, cl
    rsi = t102;

    // 0x141cede12: mov ecx, edx
    rcx = t103;

    // 0x141cede14: shr rsi, cl
    rsi = t104;

    // 0x141cede17: xor rsi, rax
    rsi = t105;

    // 0x141cede1a: imul rsi, rbx
    rsi = t106;

    // 0x141cede1e: mov rax, qword ptr [rbp - 0x58]
    rax = v4025;

    // 0x141cede29: imul r12, rax
    r12 = v6466;

    // 0x141cede34: xor rsi, r10
    rsi = t107;

    // 0x141cede47: sete r12b
    r12 = t108;

    // 0x141cede59: mov rsi, r9
    rsi = v6470;

    // 0x141cede5c: xor rsi, rdi
    rsi = t109;

    // 0x141cede5f: imul rsi, rdi
    rsi = t110;

    // 0x141cede63: mov rdx, rsi
    rdx = v6667;

    // 0x141cede66: shr rdx, 0x3c
    rdx = t111;

    // 0x141cede6a: mov r14, rsi
    r14 = v6667;

    // 0x141cede73: shr r14, cl
    r14 = t112;

    // 0x141cede76: mov ecx, edx
    rcx = t113;

    // 0x141cede78: shr r14, cl
    r14 = t114;

    // 0x141cede7b: xor r14, rsi
    r14 = t115;

    // 0x141cede7e: imul r14, rdi
    r14 = t116;

    // 0x141cede82: xor r14, r10
    r14 = t117;

    // 0x141cede94: sete cl
    rcx = t118;

    // 0x141cede97: mov r15d, ecx
    r15 = t119;

    // 0x141cedeaa: mov rdx, r9
    rdx = v6470;

    // 0x141cedead: mov rdi, r9
    rdi = v6470;

    // 0x141cedeb0: xor rdx, rbx
    rdx = t120;

    // 0x141cedeb3: imul rdx, rbx
    rdx = t121;

    // 0x141cedeb7: mov r9, rdx
    r9 = v6763;

    // 0x141cedeba: shr r9, 0x3c
    r9 = t122;

    // 0x141cedebe: mov r14, rdx
    r14 = v6763;

    // 0x141cedec3: shr r14, cl
    r14 = t123;

    // 0x141cedec6: mov ecx, r9d
    rcx = t124;

    // 0x141cedec9: shr r14, cl
    r14 = t125;

    // 0x141ceded3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4169;

    // 0x141cededa: mov r9, qword ptr [rbp - 0x90]
    r9 = v4368;

    // 0x141cedee5: xor r14, rdx
    r14 = t126;

    // 0x141cedee8: imul r14, rbx
    r14 = t127;

    // 0x141cedeec: mov ebx, r12d
    rbx = t128;

    // 0x141cedeef: and bl, r15b
    rbx = t129;

    // 0x141cedef2: and bl, r13b
    rbx = t130;

    // 0x141cedef5: xor r14, r10
    r14 = t131;

    // 0x141cedf07: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4965;

    // 0x141cedf0f: mov r14, rsi
    r14 = v6797;

    // 0x141cedf12: sete dl
    rdx = t132;

    // 0x141cedf15: mov r12d, edx
    r12 = t133;

    // 0x141cedf22: xor rdi, rsi
    rdi = t134;

    // 0x141cedf25: imul rdi, rsi
    rdi = t135;

    // 0x141cedf29: mov rax, rdi
    rax = v6886;

    // 0x141cedf2c: shr rax, 0x3c
    rax = t136;

    // 0x141cedf30: mov rdx, rdi
    rdx = v6886;

    // 0x141cedf33: mov cl, byte ptr [rbp - 0x70]
    rcx = t137;

    // 0x141cedf36: shr rdx, cl
    rdx = t138;

    // 0x141cedf39: mov ecx, eax
    rcx = t139;

    // 0x141cedf3b: shr rdx, cl
    rdx = t140;

    // 0x141cedf3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4982;

    // 0x141cedf46: xor rdx, rdi
    rdx = t141;

    // 0x141cedf49: imul rdx, rsi
    rdx = t142;

    // 0x141cedf4d: xor rdx, r10
    rdx = t143;

    // 0x141cedf57: mov rcx, rdx
    rcx = v6944;

    // 0x141cedf5a: sub rcx, qword ptr [rbp - 0x158]
    rcx = t144;

    // 0x141cedf61: sub rcx, qword ptr [rbp - 0x148]
    rcx = v6964;

    // 0x141cedf68: sub rcx, r11
    rcx = t145;

    // 0x141cedf6b: mov rax, qword ptr [rbp - 0x150]
    rax = v6604;

    // 0x141cedf72: sub rcx, rax
    rcx = t146;

    // 0x141cedf7f: add rdx, rcx
    rdx = t147;

    // 0x141cedf82: add r8, qword ptr [rbp - 0x80]
    r8 = t148;

    // 0x141cedf86: add r8, r11
    r8 = t149;

    // 0x141cedf89: add r8, rax
    r8 = t150;

    // 0x141cedf96: add rcx, r8
    rcx = t151;

    // 0x141cedf99: movzx eax, bl
    rax = t152;

    // 0x141cedfa2: mov r11d, r12d
    r11 = t133;

    // 0x141cedfac: and eax, r12d
    rax = t153;

    // 0x141cedfaf: imul rdx, rax
    rdx = t154;

    // 0x141cedfb3: mov r9, rax
    r9 = v7063;

    // 0x141cedfb6: add rcx, rdx
    rcx = t155;

    // 0x141cedfbd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6348;

    // 0x141cedfc4: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2844;

    // 0x141cedfeb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4004;

    // 0x141cedff2: add rdi, qword ptr [rbp - 0xa0]
    rdi = t156;

    // 0x141cee000: add rax, r8
    rax = v7097;

    // 0x141cee00d: imul rcx, r8
    rcx = t157;

    // 0x141cee011: add rcx, rsi
    rcx = v7146;

    // 0x141cee014: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7150;

    // 0x141cee019: add rax, rcx
    rax = t158;

    // 0x141cee01c: sub rsi, rcx
    rsi = t159;

    // 0x141cee01f: mov r12, qword ptr [rbp - 0x50]
    r12 = v2872;

    // 0x141cee02c: mov rdx, rdi
    rdx = v7117;

    // 0x141cee02f: shr rdx, cl
    rdx = t160;

    // 0x141cee032: mov rcx, rsi
    rcx = v7170;

    // 0x141cee035: sub rcx, r8
    rcx = t161;

    // 0x141cee038: add rcx, rdx
    rcx = t162;

    // 0x141cee03b: mov r10, qword ptr [rbp - 0x58]
    r10 = v6586;

    // 0x141cee03f: imul rcx, r10
    rcx = v7216;

    // 0x141cee043: add rax, rcx
    rax = t163;

    // 0x141cee046: sub rsi, rcx
    rsi = t164;

    // 0x141cee04d: imul rsi, r9
    rsi = t165;

    // 0x141cee051: add rsi, rax
    rsi = t166;

    // 0x141cee05b: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3723;

    // 0x141cee062: or rax, qword ptr [rbp - 0x1a8]
    rax = v3852;

    // 0x141cee069: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2891;

    // 0x141cee070: or rdi, r9
    rdi = v7074;

    // 0x141cee073: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v3965;

    // 0x141cee07a: or rbx, rdi
    rbx = v7291;

    // 0x141cee07d: or rbx, rax
    rbx = v7300;

    // 0x141cee080: mov rax, qword ptr [rbp - 0x180]
    rax = v4997;

    // 0x141cee08b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2857;

    // 0x141cee092: sub rcx, rax
    rcx = v7318;

    // 0x141cee095: imul rcx, rbx
    rcx = t167;

    // 0x141cee099: add rcx, rax
    rcx = v7328;

    // 0x141cee0b0: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5177;

    // 0x141cee0b7: or rcx, rax
    rcx = v7353;

    // 0x141cee0ba: mov rax, qword ptr [rbp - 0x168]
    rax = v5539;

    // 0x141cee0c1: or rax, rcx
    rax = v7380;

    // 0x141cee0c4: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5665;

    // 0x141cee0d5: mov eax, dword ptr [rbp - 0x10c]
    rax = t168;

    // 0x141cee0db: and eax, r13d
    rax = t169;

    // 0x141cee0de: mov rsi, r13
    rsi = v6383;

    // 0x141cee0e1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6643;

    // 0x141cee0e5: and ecx, r11d
    rcx = t170;

    // 0x141cee0e8: and ecx, eax
    rcx = t171;

    // 0x141cee0f2: mov al, byte ptr [rbp - 1]
    rax = t172;

    // 0x141cee0f5: and al, r13b
    rax = t172;

    // 0x141cee0fe: or rdx, rcx
    rdx = t173;

    // 0x141cee101: or rdx, rax
    rdx = v7467;

    // 0x141cee104: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3978;

    // 0x141cee115: or r11, rdx
    r11 = t174;

    // 0x141cee122: imul rcx, r11
    rcx = t175;

    // 0x141cee130: mov rax, r11
    rax = v7497;

    // 0x141cee133: mul rdx
    rax = t176;
    rdx = t177;

    // 0x141cee136: add rdx, rcx
    rdx = t178;

    // 0x141cee143: add rax, rcx
    rax = t179;

    // 0x141cee150: adc rcx, rdx
    rcx = t180;

    // 0x141cee153: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3019;

    // 0x141cee15e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3006;

    // 0x141cee173: add rdx, r8
    rdx = v7555;

    // 0x141cee176: add rdx, rcx
    rdx = v7549;

    // 0x141cee18b: or rdx, rdi
    rdx = v7291;

    // 0x141cee18e: mov rax, qword ptr [rbp - 0x78]
    rax = v3032;

    // 0x141cee192: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3149;

    // 0x141cee199: sub rax, rcx
    rax = t181;

    // 0x141cee19c: or rdx, r10
    rdx = t182;

    // 0x141cee19f: imul rdx, rax
    rdx = t183;

    // 0x141cee1a3: add rdx, rcx
    rdx = t184;

    // 0x141cee1b4: imul rcx, r11
    rcx = t185;

    // 0x141cee1c2: mov rax, r11
    rax = v7497;

    // 0x141cee1c5: mul rdx
    rax = t186;
    rdx = t187;

    // 0x141cee1c8: add rdx, rcx
    rdx = t188;

    // 0x141cee1d5: add rax, rcx
    rax = t189;

    // 0x141cee1e2: adc rcx, rdx
    rcx = t190;

    // 0x141cee1e5: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3071;

    // 0x141cee1f0: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3058;

    // 0x141cee205: add rdx, rdi
    rdx = v7715;

    // 0x141cee208: add rdx, rcx
    rdx = v7709;

    // 0x141cee212: mov rax, qword ptr [rbp - 0x188]
    rax = v5012;

    // 0x141cee219: mov r8, r14
    r8 = v6870;

    // 0x141cee220: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3097;

    // 0x141cee227: sub rcx, rax
    rcx = v7768;

    // 0x141cee22a: imul rcx, rbx
    rcx = t191;

    // 0x141cee22e: add rcx, rax
    rcx = v7778;

    // 0x141cee238: mov rax, qword ptr [rbp - 0xf8]
    rax = v3110;

    // 0x141cee23f: sub rax, r15
    rax = v7801;

    // 0x141cee246: add rax, r15
    rax = v6868;

    // 0x141cee25a: imul rcx, r11
    rcx = t192;

    // 0x141cee268: mov rax, r11
    rax = v7497;

    // 0x141cee26b: mul rdx
    rax = t193;
    rdx = t194;

    // 0x141cee26e: mov r14, rax
    r14 = v7844;

    // 0x141cee271: add rdx, rcx
    rdx = t195;

    // 0x141cee27e: add r14, rax
    r14 = t196;

    // 0x141cee28b: adc rdi, rdx
    rdi = t197;

    // 0x141cee28e: mov rax, qword ptr [rbp - 0x190]
    rax = v4650;

    // 0x141cee295: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5027;

    // 0x141cee2aa: mov rax, r14
    rax = v7861;

    // 0x141cee2cc: mov rax, qword ptr [rbp - 0x88]
    rax = v3175;

    // 0x141cee2fb: mov rsi, r12
    rsi = v7992;

    // 0x141cee302: mov r12d, dword ptr [rbp - 0x110]
    r12 = t133;

    // 0x141cee309: and r12b, byte ptr [rbp - 0x98]
    r12 = t198;

    // 0x141cee31e: add rcx, qword ptr [rbp - 0x90]
    rcx = t199;

    // 0x141cee336: mov r13d, ecx
    r13 = t200;

    // 0x141cee339: sub r13b, r8b
    r13 = t201;

    // 0x141cee345: sub r13b, al
    r13 = t201;

    // 0x141cee360: sub r13b, al
    r13 = t202;

    // 0x141cee363: add r13b, 0x93
    r13 = t203;

    // 0x141cee36f: mov eax, r13d
    rax = t204;

    // 0x141cee372: mul r12b
    rax = t205;

    // 0x141cee375: mov r13d, eax
    r13 = t206;

    // 0x141cee397: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3123;

    // 0x141cee3a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v7908;

    // 0x141cee3a6: add r9, rax
    r9 = v8209;

    // 0x141cee3a9: add r9, rdi
    r9 = v8203;

    // 0x141cee3be: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7117;

    // 0x141cee3c5: and r9d, r11d
    r9 = t207;

    // 0x141cee3c8: mov rax, qword ptr [rbp - 0x48]
    rax = v6415;

    // 0x141cee3cc: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v3162;

    // 0x141cee3d3: imul rax, r11
    rax = v8269;

    // 0x141cee3e1: imul rdi, rax
    rdi = t208;

    // 0x141cee3ef: imul r14, rax
    r14 = t209;

    // 0x141cee3f3: add rdi, r11
    rdi = t210;

    // 0x141cee3f6: mov rax, r14
    rax = v8283;

    // 0x141cee3f9: sub rax, r11
    rax = t211;

    // 0x141cee3fc: add rax, r9
    rax = t212;

    // 0x141cee3ff: imul rax, qword ptr [rbp - 0x58]
    rax = v8305;

    // 0x141cee404: add rdi, rax
    rdi = t213;

    // 0x141cee407: sub r14, rax
    r14 = t214;

    // 0x141cee40a: imul r14, qword ptr [rbp - 0x10]
    r14 = t215;

    // 0x141cee40f: add r14, rdi
    r14 = t216;

    // 0x141cee415: mov al, 0x9f
    rax = t217;

    // 0x141cee417: sub al, r8b
    rax = t218;

    // 0x141cee41a: mov r10d, ecx
    r10 = t219;

    // 0x141cee41d: shr r10d, 8
    r10 = t220;

    // 0x141cee421: sub r10b, r8b
    r10 = t221;

    // 0x141cee428: mul r9b
    rax = t222;

    // 0x141cee42b: lea edi, [r8 + rax]
    rdi = t223;

    // 0x141cee42f: sub r10b, al
    r10 = t221;

    // 0x141cee438: add sil, r13b
    rsi = t224;

    // 0x141cee43b: mov al, 0x6b
    rax = t225;

    // 0x141cee43d: sub al, dil
    rax = t226;

    // 0x141cee440: mov r15, qword ptr [rbp - 0x50]
    r15 = v7992;

    // 0x141cee444: mul r15b
    rax = t227;

    // 0x141cee447: mov r8d, eax
    r8 = t228;

    // 0x141cee44a: sub r10b, al
    r10 = t229;

    // 0x141cee44d: add r10b, 0x2c
    r10 = t230;

    // 0x141cee451: mov eax, r10d
    rax = t231;

    // 0x141cee454: mul r12b
    rax = t232;

    // 0x141cee457: add dil, r8b
    rdi = t233;

    // 0x141cee45a: add dil, al
    rdi = t234;

    // 0x141cee45d: add sil, 0x6d
    rsi = t235;

    // 0x141cee461: add dil, 0xd4
    rdi = t236;

    // 0x141cee465: mov r11, rdx
    r11 = v8113;

    // 0x141cee46c: mov rax, qword ptr [rbp - 0x88]
    rax = v3175;

    // 0x141cee485: mov rax, qword ptr [rbp - 0x100]
    rax = v3084;

    // 0x141cee48c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2831;

    // 0x141cee4a3: mov r13b, byte ptr [rbp - 0xa0]
    r13 = t237;

    // 0x141cee4aa: mov eax, r13d
    rax = t238;

    // 0x141cee4ad: mul bl
    rax = t239;

    // 0x141cee4af: mov r8d, eax
    r8 = t240;

    // 0x141cee4b6: mov r12b, byte ptr [rbp - 0x28]
    r12 = t241;

    // 0x141cee4ba: mov eax, r12d
    rax = t242;

    // 0x141cee4bd: mul bl
    rax = t243;

    // 0x141cee4bf: mov r10d, eax
    r10 = t244;

    // 0x141cee4c2: add r10b, r8b
    r10 = t245;

    // 0x141cee4c5: mov al, 0x97
    rax = t246;

    // 0x141cee4c7: sub al, r10b
    rax = t247;

    // 0x141cee4ca: mul r9b
    rax = t243;

    // 0x141cee4cd: mov r8d, eax
    r8 = t248;

    // 0x141cee4d0: add r8b, r10b
    r8 = t249;

    // 0x141cee4d3: mov al, 0xd9
    rax = t250;

    // 0x141cee4d5: sub al, r8b
    rax = t251;

    // 0x141cee4e0: mul r15b
    rax = t252;

    // 0x141cee4e3: mov r15d, eax
    r15 = t253;

    // 0x141cee4e6: mov eax, r13d
    rax = t254;

    // 0x141cee4e9: mul bl
    rax = t255;

    // 0x141cee4eb: mov ebx, eax
    rbx = t256;

    // 0x141cee4ed: mov r10b, 0x57
    r10 = t257;

    // 0x141cee4f0: sub r10b, al
    r10 = t258;

    // 0x141cee4f3: mov eax, r12d
    rax = t259;

    // 0x141cee4f6: mul r10b
    rax = t260;

    // 0x141cee4f9: mov r13d, eax
    r13 = t261;

    // 0x141cee4fc: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x141cee503: mov rax, qword ptr [rbp - 0x70]
    rax = v7076;

    // 0x141cee50b: mov rax, qword ptr [rbp - 0xa8]
    rax = v7261;

    // 0x141cee517: mov rax, qword ptr [rbp - 0xe8]
    rax = v7332;

    // 0x141cee523: mov rax, qword ptr [rbp - 0xb8]
    rax = v7583;

    // 0x141cee52f: mov rax, qword ptr [rbp - 0xc0]
    rax = v7559;

    // 0x141cee53b: mov rax, qword ptr [rbp - 0x78]
    rax = v7645;

    // 0x141cee547: mov rax, qword ptr [rbp - 0xd0]
    rax = v7743;

    // 0x141cee556: mov rax, qword ptr [rbp - 0xd8]
    rax = v7719;

    // 0x141cee565: mov rax, qword ptr [rbp - 0xf0]
    rax = v7782;

    // 0x141cee574: mov rax, qword ptr [rbp - 0xf8]
    rax = v7815;

    // 0x141cee583: mov rax, qword ptr [rbp - 0x18]
    rax = v8223;

    // 0x141cee58f: mov rax, qword ptr [rbp - 0xc8]
    rax = v7907;

    // 0x141cee5b6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8517;

    // 0x141cee5c4: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v5438;

    // 0x141cee5e2: mov r11, qword ptr [rbp - 0x198]
    r11 = v5955;

    // 0x141cee5fd: mov r9, qword ptr [rbp - 0x128]
    r9 = v5353;

    // 0x141cee604: imul rdi, r9
    rdi = v8938;

    // 0x141cee619: add rsi, rdi
    rsi = v8948;

    // 0x141cee62d: shr rcx, 0x10
    rcx = t262;

    // 0x141cee631: sub rcx, rsi
    rcx = t263;

    // 0x141cee634: add rsi, rdi
    rsi = v8966;

    // 0x141cee637: sub rcx, rdi
    rcx = v8995;

    // 0x141cee647: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7353;

    // 0x141cee64e: imul rdi, r14
    rdi = v9021;

    // 0x141cee652: sub rcx, rdi
    rcx = t264;

    // 0x141cee655: add rcx, rax
    rcx = t265;

    // 0x141cee658: imul rcx, qword ptr [rbp - 0x38]
    rcx = t266;

    // 0x141cee66d: add rax, rcx
    rax = t267;

    // 0x141cee678: shr rax, 0x20
    rax = t268;

    // 0x141cee696: imul rax, r9
    rax = v9109;

    // 0x141cee6ab: add rcx, rax
    rcx = v9117;

    // 0x141cee6bf: add rax, rcx
    rax = v9135;

    // 0x141cee6dc: imul rdx, r14
    rdx = v9167;

    // 0x141cee6e0: mov r9, r14
    r9 = v9029;

    // 0x141cee6e6: add r15b, r8b
    r15 = t269;

    // 0x141cee6e9: add r15b, 0xde
    r15 = t270;

    // 0x141cee6f5: add r13b, bl
    r13 = t271;

    // 0x141cee709: mov r13, qword ptr [rbp - 0x50]
    r13 = v7992;

    // 0x141cee73b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2831;

    // 0x141cee778: sub rdi, rax
    rdi = v9337;

    // 0x141cee790: mov r11, rdx
    r11 = v9385;

    // 0x141cee79a: sub r11, r10
    r11 = v9402;

    // 0x141cee79d: imul r11, r9
    r11 = v9410;

    // 0x141cee7a1: add r10, rax
    r10 = v9347;

    // 0x141cee7ae: add r9, r10
    r9 = v9430;

    // 0x141cee7b4: mov r15b, byte ptr [rbp - 0x28]
    r15 = t272;

    // 0x141cee7b8: mov eax, r15d
    rax = t273;

    // 0x141cee7bb: mul cl
    rax = t274;

    // 0x141cee7bd: mov ebx, eax
    rbx = t275;

    // 0x141cee7bf: mov al, 0xfd
    rax = t276;

    // 0x141cee7c1: sub al, bl
    rax = t276;

    // 0x141cee7c7: mul r11b
    rax = t274;

    // 0x141cee7ca: mov edi, eax
    rdi = t277;

    // 0x141cee7cc: add dil, bl
    rdi = t278;

    // 0x141cee7cf: mov al, 4
    rax = t279;

    // 0x141cee7d1: sub al, dil
    rax = t279;

    // 0x141cee7d4: mov r10, r13
    r10 = v9261;

    // 0x141cee7d7: mul r10b
    rax = t280;

    // 0x141cee7da: add al, dil
    rax = t281;

    // 0x141cee7dd: add al, 0xe6
    rax = t282;

    // 0x141cee7ef: mov eax, r15d
    rax = t283;

    // 0x141cee7f2: mul r8b
    rax = t284;

    // 0x141cee7f5: mov ecx, eax
    rcx = t285;

    // 0x141cee7f7: mov al, 1
    rax = t286;

    // 0x141cee7f9: sub al, cl
    rax = t286;

    // 0x141cee7ff: mul r11b
    rax = t284;

    // 0x141cee804: add cl, al
    rcx = t287;

    // 0x141cee80e: mov r8, r13
    r8 = v9261;

    // 0x141cee811: add cl, al
    rcx = t288;

    // 0x141cee813: add cl, 0x41
    rcx = t289;

    // 0x141cee840: mov rcx, rsi
    rcx = v9361;

    // 0x141cee88a: mov rax, rdi
    rax = v9645;

    // 0x141cee8b0: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v5138;

    // 0x141cee8b7: imul rax, rcx
    rax = t290;

    // 0x141cee8c5: imul rdx, rcx
    rdx = t291;

    // 0x141cee8d3: add rcx, rdx
    rcx = t292;

    // 0x141cee8d6: imul rcx, qword ptr [rbp - 0x128]
    rcx = v9809;

    // 0x141cee8de: sub rdx, rcx
    rdx = t293;

    // 0x141cee8eb: add rsi, rdx
    rsi = t294;

    // 0x141cee8f6: sub rdx, rsi
    rdx = v9821;

    // 0x141cee903: add rdi, rdx
    rdi = t295;

    // 0x141cee90e: sub rdx, rdi
    rdx = v9843;

    // 0x141cee91b: add r8, rdx
    r8 = t296;

    // 0x141cee91e: imul r8, qword ptr [rbp - 0x48]
    r8 = v9875;

    // 0x141cee923: sub rdx, r8
    rdx = t297;

    // 0x141cee930: add r9, rdx
    r9 = t298;

    // 0x141cee933: imul r9, qword ptr [rbp - 0x58]
    r9 = v9897;

    // 0x141cee938: sub rdx, r9
    rdx = t299;

    // 0x141cee945: add r10, rdx
    r10 = t300;

    // 0x141cee948: imul r10, qword ptr [rbp - 0x10]
    r10 = t301;

    // 0x141cee94d: add rax, qword ptr [rbp - 0x100]
    rax = t302;

    // 0x141cee954: add rax, rcx
    rax = t303;

    // 0x141cee957: add rax, rsi
    rax = v9939;

    // 0x141cee95a: add rax, rdi
    rax = v9947;

    // 0x141cee95d: add rax, r8
    rax = t304;

    // 0x141cee960: add rax, r9
    rax = t305;

    // 0x141cee963: add rax, r10
    rax = t306;

    // 0x141cee966: add rax, qword ptr [r12]
    rax = t307;

    // 0x141cee974: add rcx, rax
    rcx = t308;

    // 0x141cee97e: pop rbp
    rbp = v2057;

    // 0x1403e4feb: mov rsp, r12
    rsp = v8691;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8706;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8719;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8758;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8797;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8810;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8337;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015fd25: mov r12, r9
    r12 = v10061;

    // 0x14015fd28: mov rsi, r8
    rsi = v10037;

    // 0x14015fd2b: mov rdi, rdx
    rdi = v10087;

    // 0x14015fd2e: shl r12, 0x28
    r12 = t309;

    // 0x14015fd32: or r12, qword ptr [rsp + 0x90]
    r12 = v10219;

    // 0x14015fd3a: mov rbx, rcx
    rbx = v10031;

    // 0x14015fd47: mov r8, r12
    r8 = v10226;

    // 0x14015fd4a: imul r8, rdx
    r8 = t310;

    // 0x14015fd4e: mov rbp, r8
    rbp = v10239;

    // 0x14015fd51: shr rbp, 0x20
    rbp = t311;

    // 0x14015fd55: mov rcx, r8
    rcx = v10239;

    // 0x14015fd58: shr rcx, 0x3c
    rcx = t312;

    // 0x14015fd5c: shr rbp, cl
    rbp = t313;

    // 0x14015fd73: xor rbp, r8
    rbp = t314;

    // 0x14015fd76: imul rbp, rdx
    rbp = t315;

    // 0x14015fd7a: xor rbp, r12
    rbp = t316;

    // 0x14015fd95: imul rcx, rbp
    rcx = t317;

    // 0x14015fda3: xor rdx, rcx
    rdx = t318;

    // 0x14015fdaa: imul r14, rbp
    r14 = t319;

    // 0x14015fdae: xor r14, rax
    r14 = t320;

    // 0x14015fdb1: mov ecx, r14d
    rcx = t321;

    // 0x14015fdb4: shr r15, cl
    r15 = 0x0;

    // 0x14015fdba: imul rdx, r15
    rdx = 0x0;

    // 0x14015fdc8: imul rax, rbp
    rax = t322;

    // 0x14015fdd6: xor rcx, r12
    rcx = t323;

    // 0x14015fdd9: xor rcx, rax
    rcx = t324;

    // 0x14015fde6: imul rax, rbp
    rax = t325;

    // 0x14015fdf1: sub r8, rax
    r8 = t326;

    // 0x14015fdf4: call r8
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140434089: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140231af2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140231b00: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140231b12: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140231b24: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140231b39: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141ced1f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ced201: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x18;
    *(uint8_t*)0x7fff001fedb6 = 0x2b;
    *(uint8_t*)0x7fff001fedb5 = 0x76;
    *(uint8_t*)0x7fff001fedb4 = 0xaf;
    *(uint8_t*)0x7fff001fedb3 = 0x19;
    *(uint8_t*)0x7fff001fedb2 = 0xce;
    *(uint8_t*)0x7fff001fedb1 = 0x91;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141ced20a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t411;
    *(uint8_t*)0x7fff001fed8e = t412;
    *(uint8_t*)0x7fff001fed8d = t413;
    *(uint8_t*)0x7fff001fed8c = t414;
    *(uint8_t*)0x7fff001fed8b = t415;
    *(uint8_t*)0x7fff001fed8a = t416;
    *(uint8_t*)0x7fff001fed89 = t417;
    *(uint64_t*)0x7fff001fed88 = v2844;

    // 0x141ced216: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t418;
    *(uint8_t*)0x7fff001fed4e = t419;
    *(uint8_t*)0x7fff001fed4d = t420;
    *(uint8_t*)0x7fff001fed4c = t421;
    *(uint8_t*)0x7fff001fed4b = t422;
    *(uint8_t*)0x7fff001fed4a = t423;
    *(uint8_t*)0x7fff001fed49 = t424;
    *(uint64_t*)0x7fff001fed48 = v2857;

    // 0x141ced239: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7b9f38499e3bb45;

    // 0x141ced23f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2891;

    // 0x141ced253: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7b9f38499e3bb46;

    // 0x141ced267: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x141ced275: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t425;
    *(uint8_t*)0x7fff001fed96 = t426;
    *(uint8_t*)0x7fff001fed95 = t427;
    *(uint8_t*)0x7fff001fed94 = t428;
    *(uint8_t*)0x7fff001fed93 = t429;
    *(uint8_t*)0x7fff001fed92 = t430;
    *(uint8_t*)0x7fff001fed91 = t431;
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
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v2993;

    // 0x141ced2a9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x141ced2b5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3019;

    // 0x141ced2c4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t439;
    *(uint8_t*)0x7fff001fedbe = t440;
    *(uint8_t*)0x7fff001fedbd = t441;
    *(uint8_t*)0x7fff001fedbc = t442;
    *(uint8_t*)0x7fff001fedbb = t443;
    *(uint8_t*)0x7fff001fedba = t444;
    *(uint8_t*)0x7fff001fedb9 = t445;
    *(uint64_t*)0x7fff001fedb8 = v3032;

    // 0x141ced2d0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3045;

    // 0x141ced2dc: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3058;

    // 0x141ced2eb: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x141ced2fa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3084;

    // 0x141ced309: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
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
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3136;

    // 0x141ced345: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t453;
    *(uint8_t*)0x7fff001fed6e = t454;
    *(uint8_t*)0x7fff001fed6d = t455;
    *(uint8_t*)0x7fff001fed6c = t456;
    *(uint8_t*)0x7fff001fed6b = t457;
    *(uint8_t*)0x7fff001fed6a = t458;
    *(uint8_t*)0x7fff001fed69 = t459;
    *(uint64_t*)0x7fff001fed68 = v3149;

    // 0x141ced354: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t460;
    *(uint8_t*)0x7fff001fec3e = t461;
    *(uint8_t*)0x7fff001fec3d = t462;
    *(uint8_t*)0x7fff001fec3c = t463;
    *(uint8_t*)0x7fff001fec3b = t464;
    *(uint8_t*)0x7fff001fec3a = t465;
    *(uint8_t*)0x7fff001fec39 = t466;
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

    // 0x141ced3f8: mov dword ptr [rdi + rsi], r8d
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x1;
    *(uint32_t*)0x78 = 0x1;

    // 0x141ced44a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x141ced45a: mov dword ptr [rcx + rsi], edi
    *(uint8_t*)0x5ab = 0x0;
    *(uint8_t*)0x5aa = 0x0;
    *(uint8_t*)0x5a9 = 0x0;
    *(uint8_t*)0x5a8 = 0x1;
    *(uint32_t*)0x5a8 = 0x1;

    // 0x141ced519: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint8_t*)0x7fff001fee17 = 0x1a;
    *(uint8_t*)0x7fff001fee16 = 0xa;
    *(uint8_t*)0x7fff001fee15 = 0x4a;
    *(uint8_t*)0x7fff001fee14 = 0x64;
    *(uint64_t*)0x7fff001fee10 = v3697;

    // 0x141ced577: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x1;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x141ced5cc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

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
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint64_t*)0x450 = v4052;

    // 0x141ced68f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t467;
    *(uint8_t*)0x7fff001fed9e = t468;
    *(uint8_t*)0x7fff001fed9d = t469;
    *(uint8_t*)0x7fff001fed9c = t470;
    *(uint8_t*)0x7fff001fed9b = t471;
    *(uint8_t*)0x7fff001fed9a = t472;
    *(uint8_t*)0x7fff001fed99 = t473;
    *(uint64_t*)0x7fff001fed98 = v4169;

    // 0x141ced6c0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced6df: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced6e5: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ced70c: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4368;

    // 0x141ced7b2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4025;

    // 0x141ced7bd: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t474;
    *(uint8_t*)0x7fff001fee0e = t475;
    *(uint8_t*)0x7fff001fee0d = t476;
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint8_t*)0x7fff001fee0b = t478;
    *(uint8_t*)0x7fff001fee0a = t479;
    *(uint8_t*)0x7fff001fee09 = t480;
    *(uint64_t*)0x7fff001fee08 = v4547;

    // 0x141ced7c8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4570;

    // 0x141ced80b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x15;
    *(uint8_t*)0x7fff001feca1 = 0xfd;
    *(uint64_t*)0x7fff001feca0 = v4650;

    // 0x141ced842: mov ecx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x141ced86d: mov ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x141ced8a3: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x141ced8e2: mov ecx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x141ced917: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v4965;

    // 0x141ced923: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4982;

    // 0x141ced92b: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t492;
    *(uint8_t*)0x7fff001fecb6 = t493;
    *(uint8_t*)0x7fff001fecb5 = t494;
    *(uint8_t*)0x7fff001fecb4 = t495;
    *(uint8_t*)0x7fff001fecb3 = t496;
    *(uint8_t*)0x7fff001fecb2 = t497;
    *(uint8_t*)0x7fff001fecb1 = t498;
    *(uint64_t*)0x7fff001fecb0 = v4997;

    // 0x141ced936: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = t499;
    *(uint8_t*)0x7fff001fecae = t500;
    *(uint8_t*)0x7fff001fecad = t501;
    *(uint8_t*)0x7fff001fecac = t502;
    *(uint8_t*)0x7fff001fecab = t503;
    *(uint8_t*)0x7fff001fecaa = t504;
    *(uint8_t*)0x7fff001feca9 = t505;
    *(uint64_t*)0x7fff001feca8 = v5012;

    // 0x141ced941: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5027;

    // 0x141ced973: mov ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x141ced98c: cmp r10, rax
    *(bytes<0>*)<sym> = t507;

    // 0x141ced997: and eax, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x141ced999: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t509;
    *(uint8_t*)0x7fff001fec4e = t510;
    *(uint8_t*)0x7fff001fec4d = t511;
    *(uint8_t*)0x7fff001fec4c = t512;
    *(uint8_t*)0x7fff001fec4b = t513;
    *(uint8_t*)0x7fff001fec4a = t514;
    *(uint8_t*)0x7fff001fec49 = t515;
    *(uint64_t*)0x7fff001fec48 = v5138;

    // 0x141ced9b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f0046c41654dcd9;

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
    *(bytes<0>*)<sym> = 0x6f0046c41654dcda;

    // 0x141ced9f3: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2872;

    // 0x141ceda45: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5353;

    // 0x141ceda4e: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141ceda73: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3cda4326def9de23;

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
    *(bytes<0>*)<sym> = 0x1305658ce28f1e79;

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
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x141cedb2f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3bab985dc5135b6d;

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
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141cedb76: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = 0x75;
    *(uint8_t*)0x7fff001fec5e = 0xf3;
    *(uint8_t*)0x7fff001fec5d = 0xf6;
    *(uint8_t*)0x7fff001fec5c = 0x13;
    *(uint8_t*)0x7fff001fec5b = 0x9b;
    *(uint8_t*)0x7fff001fec5a = 0x9;
    *(uint8_t*)0x7fff001fec59 = 0x11;
    *(uint64_t*)0x7fff001fec58 = v5742;

    // 0x141cedbf4: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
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
    *(bytes<0>*)<sym> = 0x6851f7c422710d5b;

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
    *(bytes<0>*)<sym> = 0x9d5443f99bb4eeff;

    // 0x141cedc71: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141cedca8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141cedcbd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x46386562c1725094;

    // 0x141cedcc5: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141cedcfd: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0xb5;
    *(uint8_t*)0x7fff001fec66 = 0x66;
    *(uint8_t*)0x7fff001fec65 = 0x1f;
    *(uint8_t*)0x7fff001fec64 = 0xa1;
    *(uint8_t*)0x7fff001fec63 = 0xba;
    *(uint8_t*)0x7fff001fec62 = 0x10;
    *(uint8_t*)0x7fff001fec61 = 0xf7;
    *(uint64_t*)0x7fff001fec60 = v6227;

    // 0x141cedd5e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6348;

    // 0x141cedd69: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6366;

    // 0x141cedd7b: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = t516;
    *(uint8_t*)0x7fff001fecde = t517;
    *(uint8_t*)0x7fff001fecdd = t518;
    *(uint8_t*)0x7fff001fecdc = t519;
    *(uint8_t*)0x7fff001fecdb = t520;
    *(uint8_t*)0x7fff001fecda = t521;
    *(uint8_t*)0x7fff001fecd9 = t522;
    *(uint64_t*)0x7fff001fecd8 = v6245;

    // 0x141cedd96: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6415;

    // 0x141cedddf: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141cede12: mov ecx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x141cede25: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6586;

    // 0x141cede2d: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = t525;
    *(uint8_t*)0x7fff001fece6 = t526;
    *(uint8_t*)0x7fff001fece5 = t527;
    *(uint8_t*)0x7fff001fece4 = t528;
    *(uint8_t*)0x7fff001fece3 = t529;
    *(uint8_t*)0x7fff001fece2 = t530;
    *(uint8_t*)0x7fff001fece1 = t531;
    *(uint64_t*)0x7fff001fece0 = v6604;

    // 0x141cede44: cmp rsi, rax
    *(bytes<0>*)<sym> = t532;

    // 0x141cede4b: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v6643;

    // 0x141cede76: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x141cede91: cmp r14, rdx
    *(bytes<0>*)<sym> = t534;

    // 0x141cede97: mov r15d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x141cede9a: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t536;
    *(uint32_t*)0x7fff001fed24 = t535;

    // 0x141cedec6: mov ecx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x141cedee1: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint64_t*)0x458 = v6801;

    // 0x141cedeec: mov ebx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x141cedf04: cmp r14, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x141cedf15: mov r12d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x141cedf39: mov ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141cedf42: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6868;

    // 0x141cedf50: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t542;
    *(uint8_t*)0x7fff001feda6 = t543;
    *(uint8_t*)0x7fff001feda5 = t544;
    *(uint8_t*)0x7fff001feda4 = t545;
    *(uint8_t*)0x7fff001feda3 = t546;
    *(uint8_t*)0x7fff001feda2 = t547;
    *(uint8_t*)0x7fff001feda1 = t548;
    *(uint64_t*)0x7fff001feda0 = v6944;

    // 0x141cedf99: movzx eax, bl
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x141cedf9c: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t551;
    *(uint8_t*)0x7fff001fed9a = t552;
    *(uint8_t*)0x7fff001fed99 = t553;
    *(uint32_t*)0x7fff001fed98 = v7043;

    // 0x141cedfa5: mov dword ptr [rbp - 0x110], r12d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = t554;
    *(uint32_t*)0x7fff001fed20 = v6874;

    // 0x141cedfac: and eax, r12d
    *(bytes<0>*)<sym> = t555;

    // 0x141cedfb9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t556;
    *(uint8_t*)0x7fff001fedc6 = t557;
    *(uint8_t*)0x7fff001fedc5 = t558;
    *(uint8_t*)0x7fff001fedc4 = t559;
    *(uint8_t*)0x7fff001fedc3 = t560;
    *(uint8_t*)0x7fff001fedc2 = t561;
    *(uint8_t*)0x7fff001fedc1 = t562;
    *(uint64_t*)0x7fff001fedc0 = v7076;

    // 0x141cedff9: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t563;
    *(uint8_t*)0x7fff001fed56 = t564;
    *(uint8_t*)0x7fff001fed55 = t565;
    *(uint8_t*)0x7fff001fed54 = t566;
    *(uint8_t*)0x7fff001fed53 = t567;
    *(uint8_t*)0x7fff001fed52 = t568;
    *(uint8_t*)0x7fff001fed51 = t569;
    *(uint64_t*)0x7fff001fed50 = v7117;

    // 0x141cee049: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t570;
    *(uint8_t*)0x7fff001fee26 = t571;
    *(uint8_t*)0x7fff001fee25 = t572;
    *(uint8_t*)0x7fff001fee24 = t573;
    *(uint8_t*)0x7fff001fee23 = t574;
    *(uint8_t*)0x7fff001fee22 = t575;
    *(uint8_t*)0x7fff001fee21 = t576;
    *(uint64_t*)0x7fff001fee20 = v7074;

    // 0x141cee054: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t577;
    *(uint8_t*)0x7fff001fed8e = t578;
    *(uint8_t*)0x7fff001fed8d = t579;
    *(uint8_t*)0x7fff001fed8c = t580;
    *(uint8_t*)0x7fff001fed8b = t581;
    *(uint8_t*)0x7fff001fed8a = t582;
    *(uint8_t*)0x7fff001fed89 = t583;
    *(uint64_t*)0x7fff001fed88 = v7261;

    // 0x141cee09c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t584;
    *(uint8_t*)0x7fff001fed4e = t585;
    *(uint8_t*)0x7fff001fed4d = t586;
    *(uint8_t*)0x7fff001fed4c = t587;
    *(uint8_t*)0x7fff001fed4b = t588;
    *(uint8_t*)0x7fff001fed4a = t589;
    *(uint8_t*)0x7fff001fed49 = t590;
    *(uint64_t*)0x7fff001fed48 = v7332;

    // 0x141cee0a9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7353;

    // 0x141cee0d5: mov eax, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t535;

    // 0x141cee0db: and eax, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x141cee0e5: and ecx, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x141cee0e8: and ecx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x141cee0ea: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v7429;

    // 0x141cee16c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7559;

    // 0x141cee179: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7583;

    // 0x141cee1a6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t601;
    *(uint8_t*)0x7fff001fedbe = t602;
    *(uint8_t*)0x7fff001fedbd = t603;
    *(uint8_t*)0x7fff001fedbc = t604;
    *(uint8_t*)0x7fff001fedbb = t605;
    *(uint8_t*)0x7fff001fedba = t606;
    *(uint8_t*)0x7fff001fedb9 = t607;
    *(uint64_t*)0x7fff001fedb8 = v7645;

    // 0x141cee1fe: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7719;

    // 0x141cee20b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7743;

    // 0x141cee231: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t608;
    *(uint8_t*)0x7fff001fed46 = t609;
    *(uint8_t*)0x7fff001fed45 = t610;
    *(uint8_t*)0x7fff001fed44 = t611;
    *(uint8_t*)0x7fff001fed43 = t612;
    *(uint8_t*)0x7fff001fed42 = t613;
    *(uint8_t*)0x7fff001fed41 = t614;
    *(uint64_t*)0x7fff001fed40 = v7782;

    // 0x141cee249: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7815;

    // 0x141cee299: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v7879;

    // 0x141cee2b4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7907;

    // 0x141cee2bb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7908;

    // 0x141cee2fe: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xd6;
    *(uint8_t*)0x7fff001fede6 = 0xc9;
    *(uint8_t*)0x7fff001fede5 = 0xef;
    *(uint8_t*)0x7fff001fede4 = 0x6c;
    *(uint8_t*)0x7fff001fede3 = 0xc8;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0xc7;
    *(uint64_t*)0x7fff001fede0 = v7992;

    // 0x141cee32e: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141cee336: mov r13d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x141cee341: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x41;

    // 0x141cee36f: mov eax, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x141cee375: mov r13d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x141cee3ac: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8223;

    // 0x141cee3c5: and r9d, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x141cee41a: mov r10d, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x141cee41d: shr r10d, 8
    *(bytes<0>*)<sym> = t619;

    // 0x141cee42b: lea edi, [r8 + rax]
    *(bytes<0>*)<sym> = t620;

    // 0x141cee447: mov r8d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141cee451: mov eax, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x141cee477: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x78adc1b2a6;

    // 0x141cee47e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x60;
    *(uint8_t*)0x7fff001feda9 = 0xf4;
    *(uint64_t*)0x7fff001feda8 = v8517;

    // 0x141cee4aa: mov eax, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x141cee4af: mov r8d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x141cee4ba: mov eax, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x141cee4bf: mov r10d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x141cee4cd: mov r8d, eax
    *(bytes<0>*)<sym> = t627;

    // 0x141cee4e3: mov r15d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141cee4e6: mov eax, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x141cee4eb: mov ebx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141cee4f3: mov eax, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x141cee4f9: mov r13d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x141cee507: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t631;
    *(uint8_t*)0x7fff001fee46 = t632;
    *(uint8_t*)0x7fff001fee45 = t633;
    *(uint8_t*)0x7fff001fee44 = t634;
    *(uint8_t*)0x7fff001fee43 = t635;
    *(uint8_t*)0x7fff001fee42 = t636;
    *(uint8_t*)0x7fff001fee41 = t637;
    *(uint64_t*)0x7fff001fee40 = v8693;

    // 0x141cee512: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t638;
    *(uint8_t*)0x7fff001fee4e = t639;
    *(uint8_t*)0x7fff001fee4d = t640;
    *(uint8_t*)0x7fff001fee4c = t641;
    *(uint8_t*)0x7fff001fee4b = t642;
    *(uint8_t*)0x7fff001fee4a = t643;
    *(uint8_t*)0x7fff001fee49 = t644;
    *(uint64_t*)0x7fff001fee48 = v8706;

    // 0x141cee51e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v8719;

    // 0x141cee52a: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8732;

    // 0x141cee536: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8745;

    // 0x141cee53f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t652;
    *(uint8_t*)0x7fff001feece = t653;
    *(uint8_t*)0x7fff001feecd = t654;
    *(uint8_t*)0x7fff001feecc = t655;
    *(uint8_t*)0x7fff001feecb = t656;
    *(uint8_t*)0x7fff001feeca = t657;
    *(uint8_t*)0x7fff001feec9 = t658;
    *(uint64_t*)0x7fff001feec8 = v8758;

    // 0x141cee54e: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8771;

    // 0x141cee55d: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8784;

    // 0x141cee56c: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t659;
    *(uint8_t*)0x7fff001fef2e = t660;
    *(uint8_t*)0x7fff001fef2d = t661;
    *(uint8_t*)0x7fff001fef2c = t662;
    *(uint8_t*)0x7fff001fef2b = t663;
    *(uint8_t*)0x7fff001fef2a = t664;
    *(uint8_t*)0x7fff001fef29 = t665;
    *(uint64_t*)0x7fff001fef28 = v8797;

    // 0x141cee57b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8810;

    // 0x141cee587: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8823;

    // 0x141cee596: mov qword ptr [r12 + 0x110], rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8836;

    // 0x141cee59e: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v8337;

    // 0x141cee5ae: mov byte ptr [r12 + 0x199], dil
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint8_t*)0x7fff001fefd9 = t673;

    // 0x141cee670: mov dword ptr [r12 + 0x19a], eax
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint32_t*)0x7fff001fefda = t678;

    // 0x141cee67c: mov word ptr [r12 + 0x19e], ax
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint16_t*)0x7fff001fefde = t681;

    // 0x141cee71c: mov dword ptr [r12 + 0x1a2], ecx
    *(uint32_t*)0x7fff001fefe2 = 0x2859c1f4;

    // 0x141cee728: mov word ptr [r12 + 0x1a6], cx
    *(uint16_t*)0x7fff001fefe6 = 0x4424;

    // 0x141cee7b8: mov eax, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x141cee7bd: mov ebx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x141cee7ca: mov edi, eax
    *(bytes<0>*)<sym> = t684;

    // 0x141cee7ef: mov eax, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x141cee7f5: mov ecx, eax
    *(bytes<0>*)<sym> = t685;

    // 0x141cee81e: mov dword ptr [r12 + 0x1aa], r9d
    *(uint32_t*)0x7fff001fefea = 0xe4037af4;

    // 0x141cee82a: mov word ptr [r12 + 0x1ae], r9w
    *(uint16_t*)0x7fff001fefee = 0x44c8;

    // 0x141cee895: mov word ptr [r12 + 0x1b6], di
    *(uint16_t*)0x7fff001feff6 = 0xc315;

    // 0x141cee89e: mov dword ptr [r12 + 0x1b2], eax
    *(uint32_t*)0x7fff001feff2 = 0x60365b78;

    // 0x1403e4fee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4ff3;

    // 0x1403e4ffb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4fff;

    // 0x14015fd15: push r15
    *(uint8_t*)0x7fff001feff7 = t686;
    *(uint8_t*)0x7fff001feff6 = t687;
    *(uint8_t*)0x7fff001feff5 = t688;
    *(uint8_t*)0x7fff001feff4 = t689;
    *(uint8_t*)0x7fff001feff3 = t690;
    *(uint8_t*)0x7fff001feff2 = t691;
    *(uint8_t*)0x7fff001feff1 = t692;
    *(uint64_t*)0x7fff001feff0 = v10067;

    // 0x14015fd17: push r14
    *(uint8_t*)0x7fff001fefef = t693;
    *(uint8_t*)0x7fff001fefee = t694;
    *(uint8_t*)0x7fff001fefed = t695;
    *(uint8_t*)0x7fff001fefec = t696;
    *(uint8_t*)0x7fff001fefeb = t697;
    *(uint8_t*)0x7fff001fefea = t698;
    *(uint8_t*)0x7fff001fefe9 = t699;
    *(uint64_t*)0x7fff001fefe8 = v10043;

    // 0x14015fd19: push r13
    *(uint8_t*)0x7fff001fefe7 = t700;
    *(uint8_t*)0x7fff001fefe6 = t701;
    *(uint8_t*)0x7fff001fefe5 = t702;
    *(uint8_t*)0x7fff001fefe4 = t703;
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint64_t*)0x7fff001fefe0 = v10065;

    // 0x14015fd1b: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10041;

    // 0x14015fd1d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t707;
    *(uint8_t*)0x7fff001fefd6 = t708;
    *(uint8_t*)0x7fff001fefd5 = t709;
    *(uint8_t*)0x7fff001fefd4 = t710;
    *(uint8_t*)0x7fff001fefd3 = t711;
    *(uint8_t*)0x7fff001fefd2 = t712;
    *(uint8_t*)0x7fff001fefd1 = t713;
    *(uint64_t*)0x7fff001fefd0 = v10051;

    // 0x14015fd1e: push rdi
    *(uint8_t*)0x7fff001fefcf = t714;
    *(uint8_t*)0x7fff001fefce = t715;
    *(uint8_t*)0x7fff001fefcd = t716;
    *(uint8_t*)0x7fff001fefcc = t717;
    *(uint8_t*)0x7fff001fefcb = t718;
    *(uint8_t*)0x7fff001fefca = t719;
    *(uint8_t*)0x7fff001fefc9 = t720;
    *(uint64_t*)0x7fff001fefc8 = v10083;

    // 0x14015fd1f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t721;
    *(uint8_t*)0x7fff001fefc6 = t722;
    *(uint8_t*)0x7fff001fefc5 = t723;
    *(uint8_t*)0x7fff001fefc4 = t724;
    *(uint8_t*)0x7fff001fefc3 = t725;
    *(uint8_t*)0x7fff001fefc2 = t726;
    *(uint8_t*)0x7fff001fefc1 = t727;
    *(uint64_t*)0x7fff001fefc0 = v10073;

    // 0x14015fd20: push rbx
    *(uint8_t*)0x7fff001fefbf = t728;
    *(uint8_t*)0x7fff001fefbe = t729;
    *(uint8_t*)0x7fff001fefbd = t730;
    *(uint8_t*)0x7fff001fefbc = t731;
    *(uint8_t*)0x7fff001fefbb = t732;
    *(uint8_t*)0x7fff001fefba = t733;
    *(uint8_t*)0x7fff001fefb9 = t734;
    *(uint64_t*)0x7fff001fefb8 = v10081;

    // 0x14015fd81: cmp r15, qword ptr [rsi + 0x10]
    *(bytes<0>*)<sym> = v10290;

    // 0x14015fdb1: mov ecx, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x14015fdf4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x15;
    *(uint8_t*)0x7fff001fef89 = 0xfd;
    *(uint64_t*)0x7fff001fef88 = 0x14015fdf7;

    // 0xf2f3326b645e2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xf2f3326b645e2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xf2f3326b645e2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xf2f3326b645e2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xf2f3326b645e2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xf2f3326b645e2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xf2f3326b645e2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xf2f3326b645e2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xf2f3326b645e2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xf2f3326b645e2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xf2f3326b645e2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xf2f3326b645e300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xf2f3326b645e302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xf2f3326b645e304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xf2f3326b645e306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xf2f3326b645e308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xf2f3326b645e30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xf2f3326b645e30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xf2f3326b645e30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xf2f3326b645e310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xf2f3326b645e312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xf2f3326b645e314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xf2f3326b645e316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xf2f3326b645e318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xf2f3326b645e31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xf2f3326b645e31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xf2f3326b645e31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xf2f3326b645e320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xf2f3326b645e322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xf2f3326b645e324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xf2f3326b645e326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xf2f3326b645e328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xf2f3326b645e32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xf2f3326b645e32c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xf2f3326b645e32e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xf2f3326b645e330: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xf2f3326b645e332: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xf2f3326b645e334: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xf2f3326b645e336: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xf2f3326b645e338: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xf2f3326b645e33a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;
```
