# Devirtualized pseudocode — chain bdll_1803bc790

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc790` |
| seed | `0x9486bbf36703cee4` |
| insns_emulated | `4000` |
| expected_insns | `2654` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5fdc9dea330bbf83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2526 |
| raw mem_writes | 4374 |
| stmts after lifting | 4500 |
| constant-only writes before fold | 2569 |
| constant-only writes after fold  | 2569 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1881 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.76 |

## Final register state (meta.final_regs)

```
   rax = 0x2d53916f071f6efe
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5fdc9dea330bbf85
```

## CSE common sub-expressions

```
    t1 = (v3052 ^ v3013)
    t2 = (v3838 * v2818)
    t3 = zext<?>(v3844)
    t4 = zext<?>(v3847)
    t5 = zext<?>(v3857)
    t6 = zext<?>(v3860)
    t7 = zext<?>(v3868)
    t8 = zext<?>(v3871)
    t9 = concat(extract<63:16>(v3848), (extract<15:0>(v3847) + zext<?>(v3881)))
   t10 = zext<?>(v3895)
   t11 = zext<?>(v3903)
   t12 = zext<?>(v3911)
   t13 = zext<?>(v3930)
   t14 = zext<?>(v3933)
   t15 = concat(extract<63:8>(v3941), (extract<7:0>(v3933) ^ extract<7:0>(v3911)))
   t16 = concat(extract<63:8>(v3941), ((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)))
   t17 = concat(extract<63:8>(v3941), (((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911)))
   t18 = zext<?>(v3975)
   t19 = (v3980 ^ v3978)
   t20 = (v3982 * v3978)
   t21 = (v3993 >> 0x3c)
   t22 = (v4002 >> 0x20)
   t23 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
   t24 = (v4020 ^ v4018)
   t25 = (v4022 * v4018)
   t26 = (v4033 >> 0x3c)
   t27 = (v4042 >> 0x20)
   t28 = (v4044 >> (zext<64>(extract<7:0>(v4035)) & 0x3f))
   t29 = (v4011 ^ v3989)
   t30 = (v4058 * v3978)
   t31 = (v4051 ^ v4029)
   t32 = (v4069 * v4018)
   t33 = (v4065 ^ v4076)
   t34 = (v4087 ^ v4080)
   t35 = (v4098 ^ v4096)
   t36 = (v4100 * v4096)
   t37 = (v4111 >> 0x3c)
   t38 = (v4120 >> 0x20)
   t39 = (v4122 >> (zext<64>(extract<7:0>(v4113)) & 0x3f))
   t40 = (v4129 ^ v4107)
   t41 = (v4136 * v4096)
   t42 = (v4143 ^ v4076)
   t43 = (v4154 ^ v4147)
   t44 = (v4156 | v4089)
   t45 = (v3976 ^ v4170)
   t46 = (v4172 * v4170)
   t47 = (v4183 >> 0x3c)
   t48 = (v4192 >> 0x20)
   t49 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t50 = (v4201 ^ v4179)
   t51 = (v4208 * v4170)
   t52 = (v4215 ^ v4076)
   t53 = (v4226 ^ v4219)
   t54 = (v4228 | v4163)
   t55 = concat(extract<63:8>(v3941), ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))
   t56 = concat(0x0, ((v4240 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911)))))
   t58 = concat(extract<63:8>(v4268), (extract<7:0>(v3933) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))))
   t59 = concat(extract<63:8>(v4268), ((extract<7:0>(v3933) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))) & extract<7:0>(v3933)))
   t60 = concat(extract<63:8>(v4268), (((extract<7:0>(v3933) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))) & extract<7:0>(v3933)) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))))
   t61 = zext<?>(v4331)
   t62 = (v3830 * v4332)
   t63 = (v4315 + v4345)
   t64 = (v5526 * v4332)
   t65 = (v5581 + v5589)
   t66 = (v6343 * v6351)
   t67 = (v6353 + v6324)
   t68 = (v6357 + v6367)
   t69 = (v6375 - v6395)
   t70 = (v6407 + v6399)
   t71 = zext<?>(v6455)
   t72 = zext<?>(v6458)
   t73 = zext<?>(v6497)
   t74 = zext<?>(v6500)
   t75 = concat(0x0, (((~(v6517) & ~(v6521)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6525)
   t77 = zext<?>(v6534)
   t78 = zext<?>(v6543)
   t79 = (v6535 << 0x1a)
   t80 = (v6459 | v6551)
   t81 = concat(0x0, (((~(v6583) & ~(v6587)) == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, ((v6603 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6607)
   t84 = zext<?>(v6615)
   t85 = (v6631 & v6558)
   t86 = (v6623 << 0x34)
   t87 = (v6633 | v6640)
   t88 = (v6654 - v6647)
   t89 = (v6647 - v6383)
   t90 = (v6656 * v6351)
   t91 = (v6672 + v6664)
   t92 = zext<?>(v6688)
   t93 = zext<?>(v6691)
   t94 = concat(extract<63:8>(v6692), (extract<7:0>((0xffffffffffffffff + v6689)) & 0x1f))
   t95 = concat(extract<63:8>(v6664), ((v6707 == 0) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v6689), (extract<7:0>((v6453 * 0x8)) & 0x18))
   t97 = concat(extract<63:8>(v6664), (((v6707 == 0) ? 0x1 : 0x0) - zext<?>(v6720)))
   t98 = concat(extract<63:8>(v6664), ((((v6707 == 0) ? 0x1 : 0x0) - zext<?>(v6720)) << 0x5))
   t99 = concat(extract<63:8>(v6664), (((((v6707 == 0) ? 0x1 : 0x0) - zext<?>(v6720)) << 0x5) | (extract<7:0>((v6453 * 0x8)) & 0x18)))
  t100 = zext<?>(v6748)
  t101 = concat(extract<63:8>(v6756), (extract<7:0>(v6748) & 0x3c))
  t102 = zext<?>(v6765)
  t103 = zext<?>(v6770)
  t104 = concat(extract<63:8>(v6766), (extract<7:0>((v6749 + v6434)) - extract<7:0>((v6758 + v6758))))
  t105 = concat(extract<63:8>(v6781), (extract<7:0>(v6748) & 0x1f))
  t106 = concat(extract<63:8>(v6768), (extract<7:0>((v6749 + v6434)) & 0x1f))
  t107 = concat(extract<63:8>(v6749), (extract<7:0>(v6748) >> 0x5))
  t108 = concat(extract<63:8>(v6756), ((extract<7:0>(v6748) & 0x3c) >> 0x4))
  t109 = concat(extract<63:8>(v6749), (((extract<7:0>(v6748) >> 0x5) + 0x1) + zext<?>(v6822)))
  t110 = concat(extract<63:8>(v6766), ((extract<7:0>((v6749 + v6434)) - extract<7:0>((v6758 + v6758))) & 0x1f))
  t111 = concat(extract<63:8>(v6749), ((((extract<7:0>(v6748) >> 0x5) + 0x1) + zext<?>(v6822)) - (((extract<7:0>(v6748) & 0x3c) >> 0x4) + zext<?>(v6845))))
  t112 = concat(extract<63:8>(v6749), (((((extract<7:0>(v6748) >> 0x5) + 0x1) + zext<?>(v6822)) - (((extract<7:0>(v6748) & 0x3c) >> 0x4) + zext<?>(v6845))) << 0x5))
  t113 = concat(extract<63:8>(v6749), ((((((extract<7:0>(v6748) >> 0x5) + 0x1) + zext<?>(v6822)) - (((extract<7:0>(v6748) & 0x3c) >> 0x4) + zext<?>(v6845))) << 0x5) | ((extract<7:0>((v6749 + v6434)) - extract<7:0>((v6758 + v6758))) & 0x1f)))
  t114 = zext<?>(v6879)
  t115 = zext<?>(v6895)
  t116 = zext<?>(v6903)
  t117 = zext<?>(v6912)
  t118 = zext<?>(v6917)
  t119 = zext<?>(v6928)
  t120 = zext<?>(v6936)
  t121 = concat(extract<63:16>(v6937), (extract<15:0>(v6936) + zext<?>(v6946)))
  t122 = zext<?>(v6960)
  t123 = concat(extract<63:16>(v6937), ((extract<15:0>(v6936) + zext<?>(v6946)) - zext<?>(v6972)))
  t124 = zext<?>(v6986)
  t125 = zext<?>(v6994)
  t126 = (v7034 * v6351)
  t127 = (v7052 + v7060)
  t128 = zext<?>(v7091)
  t129 = zext<?>(v7106)
  t130 = zext<?>(v7114)
  t131 = concat(extract<63:16>(v7130), (extract<15:0>(v7091) + zext<?>(v7124)))
  t132 = (v7144 ^ v7140)
  t133 = (v7146 * v7140)
  t134 = (v7157 >> 0x3c)
  t135 = (v7166 >> 0x20)
  t136 = (v7168 >> (zext<64>(extract<7:0>(v7159)) & 0x3f))
  t137 = zext<?>(v7182)
  t138 = zext<?>(v7190)
  t139 = (v7175 ^ v7153)
  t140 = (v7209 * v7140)
  t141 = (v7222 ^ v7220)
  t142 = (v7224 * v7220)
  t143 = (v7235 >> 0x3c)
  t144 = (v7244 >> 0x20)
  t145 = (v7246 >> (zext<64>(extract<7:0>(v7237)) & 0x3f))
  t146 = (v7253 ^ v7231)
  t147 = (v7260 * v7220)
  t148 = (v7267 ^ v7216)
  t149 = (v7280 ^ v7278)
  t150 = (v7282 * v7278)
  t151 = (v7293 >> 0x3c)
  t152 = (v7302 >> 0x20)
  t153 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
  t154 = (v7318 ^ v7271)
  t155 = (v7311 ^ v7289)
  t156 = (v7327 * v7278)
  t157 = (v7334 ^ v7216)
  t158 = (v7345 ^ v7338)
  t159 = (v7347 | v7320)
  t160 = (v7363 ^ v7361)
  t161 = (v7365 * v7361)
  t162 = (v7376 >> 0x3c)
  t163 = (v7385 >> 0x20)
  t164 = (v7387 >> (zext<64>(extract<7:0>(v7378)) & 0x3f))
  t165 = (v7394 ^ v7372)
  t166 = (v7401 * v7361)
  t167 = (v7408 ^ v7216)
  t168 = (v7419 ^ v7412)
  t169 = (v7421 | v7354)
  t170 = concat(0x0, ((v7506 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7512)
  t172 = (v7535 ^ v7533)
  t173 = (v7537 * v7533)
  t174 = (v7548 >> 0x3c)
  t175 = (v7557 >> 0x20)
  t176 = (v7559 >> (zext<64>(extract<7:0>(v7550)) & 0x3f))
  t177 = (v7566 ^ v7544)
  t178 = (v7573 * v7533)
  t179 = (v7580 ^ v7216)
  t180 = (v7591 + v7584)
  t181 = (v7593 + v7788)
  t182 = (v7796 * v7520)
  t183 = (v7788 - v7804)
  t184 = (v7827 + v7819)
  t185 = concat(extract<63:8>(v8045), 0x0)
  t186 = (v8037 + v8054)
  t187 = (v8082 + v8074)
  t188 = (v8102 + v7804)
  t189 = concat(extract<63:8>(v7804), 0x0)
  t190 = (v8596 * v7191)
  t191 = zext<?>(v8722)
  t192 = zext<?>(v8725)
  t193 = zext<?>(v8747)
  t194 = (v8755 | v7463)
  t195 = (v8766 | v8757)
  t196 = (v8788 * v8768)
  t197 = (v8800 - v8796)
  t198 = concat(0x0, ((0xa28 + extract<15:0>(v7091)) + zext<?>(v8841)))
  t199 = zext<?>(v8855)
  t200 = zext<?>(v8863)
  t201 = (v8871 - v8796)
  t202 = (v8881 - v8796)
  t203 = (v8955 + v8957)
  t204 = (v8959 + 0x42058)
  t205 = (v9059 - v9057)
  t206 = (v9089 | v9071)
  t207 = (v9061 * v9091)
  t208 = (v9028 ^ v9102)
  t209 = (v9098 + v9057)
  t210 = (v9104 - v9111)
  t211 = (v9049 ^ v9102)
  t212 = (v9131 - v9111)
  t213 = (v9365 + v9357)
  t214 = (v9367 * v9091)
  t215 = (v9398 - v9375)
  t216 = (v9414 + v9406)
  t217 = (v9441 + v9379)
  t218 = (v9433 - v9379)
  t219 = (v9485 + v9477)
  t220 = (v9575 * v9577)
  t221 = (v9583 * v8768)
  t222 = (v9695 - v9591)
  t223 = (v9717 - v9591)
  t224 = (v9821 - v9591)
  t225 = (v9896 * v9898)
  t226 = (v9929 - v9927)
  t227 = (v9941 | v9948)
  t228 = (v9950 * v9931)
  t229 = (v9957 + v9927)
  t230 = (v10187 * v10179)
  t231 = (v10179 - v10189)
  t232 = (v10203 + v10193)
  t233 = (v10229 + v10227)
  t234 = (v10259 + v10201)
  t235 = (v10287 + v10285)
  t236 = (v10289 + v8967)
  t237 = (v11586 & v11588)
  t238 = (0x108 + v10353)
  t239 = (v11597 & v11588)
  t240 = (v10353 >> 0x23)
  t241 = zext<?>(v11621)
  t242 = (v11622 << 0x23)
  t243 = (v11599 - v11679)
  t244 = (v11681 + v11630)
  t245 = (v12640 + v10340)
  t246 = (v13249 + v13000)
  t247 = (v13265 + v13257)
  t248 = (v13311 * v13313)
  t249 = (v13347 * v13313)
  t250 = (v13392 * v13313)
  t251 = (v13313 * v13333)
  t252 = -(v13412)
  t253 = (v13398 + v13416)
  t254 = (v13365 + v13436)
  t255 = (v13402 - v13436)
  t256 = (v13532 + v13474)
  t257 = (v13683 & v13685)
  t258 = (v13687 + v13687)
  t259 = (v13675 + v13685)
  t260 = (v13702 - v13694)
  t261 = (v13714 >> 0x22)
  t262 = zext<?>(v13734)
  t263 = (v13770 * v13744)
  t264 = (v13704 & v13796)
  t265 = (v13812 >> 0x23)
  t266 = zext<?>(v13836)
  t267 = (v13706 & v13796)
  t268 = zext<?>(v13862)
  t269 = (v13863 << 0x23)
  t270 = (v13879 + v13845)
  t271 = -(v13744)
  t272 = (v13744 * v13756)
  t273 = (v13886 + v13896)
  t274 = -(v13918)
  t275 = (v13904 + v13922)
  t276 = (v13788 + v13942)
  t277 = (v13908 - v13942)
  t278 = (v13973 ^ v13685)
  t279 = (v13981 + v13896)
  t280 = (v13988 - v13918)
  t281 = (v14072 + v14054)
  t282 = (v14136 * v14138)
  t283 = (v14138 - v14144)
  t284 = (v14140 - v14162)
  t285 = (v14275 + v14146)
  t286 = (v14758 * v14760)
  t287 = (v14792 * v14760)
  t288 = (v14760 * v14778)
  t289 = -(v14810)
  t290 = (v14798 + v14814)
  t291 = (v14784 + v14834)
  t292 = (v14802 - v14834)
  t293 = (v14888 + v14872)
  t294 = (v14909 * v14911)
  t295 = (v14913 - v14902)
  t296 = (v14917 + v14925)
  t297 = (v14943 * v14911)
  t298 = (v14949 - v14902)
  t299 = (v14957 + v14925)
  t300 = (v14981 - v14902)
  t301 = (v14989 + v14925)
  t302 = (v15021 - v15027)
  t303 = (v15013 + v15027)
  t304 = (v14927 - v15031)
  t305 = -(v15031)
  t306 = (v15121 + v15113)
  t307 = (v15123 + v15131)
  t308 = (v15170 + v15178)
  t309 = (v15220 * v15178)
  t310 = (v15227 + v15170)
  t311 = (v15319 + v15327)
  t312 = concat(extract<63:8>(v15725), 0x1)
  t313 = (v16482 + v16474)
  t314 = (v16689 + v13292)
  t315 = (v16883 * v16881)
  t316 = (v16889 >> 0x20)
  t317 = (v16898 >> 0x3c)
  t318 = (v16891 >> (zext<64>(extract<7:0>(v16900)) & 0x3f))
  t319 = (v16907 ^ v16885)
  t320 = (v16916 * v16881)
  t321 = (v16923 ^ v16879)
  t322 = (v16934 * v16927)
  t323 = -(v16936)
  t324 = (v16952 * v16927)
  t325 = -(v16954)
  t326 = (v16970 * v16927)
  t327 = -(v16972)
  t328 = (v16988 * v16927)
  t329 = (v16994 ^ v16879)
  t330 = (v16996 ^ v16990)
  t331 = (v17010 * v16927)
  t332 = (v17016 - v17012)
  t333 = extract<63:56>(v2059)
  t334 = extract<55:48>(v2059)
  t335 = extract<47:40>(v2059)
  t336 = extract<39:32>(v2059)
  t337 = extract<31:24>(v2059)
  t338 = extract<23:16>(v2059)
  t339 = extract<15:8>(v2059)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2051)
  t383 = extract<55:48>(v2051)
  t384 = extract<47:40>(v2051)
  t385 = extract<39:32>(v2051)
  t386 = extract<31:24>(v2051)
  t387 = extract<23:16>(v2051)
  t388 = extract<15:8>(v2051)
  t389 = extract<63:56>(v2247)
  t390 = extract<55:48>(v2247)
  t391 = extract<47:40>(v2247)
  t392 = extract<39:32>(v2247)
  t393 = extract<31:24>(v2247)
  t394 = extract<23:16>(v2247)
  t395 = extract<15:8>(v2247)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2805)
  t418 = extract<55:48>(v2805)
  t419 = extract<47:40>(v2805)
  t420 = extract<39:32>(v2805)
  t421 = extract<31:24>(v2805)
  t422 = extract<23:16>(v2805)
  t423 = extract<15:8>(v2805)
  t424 = extract<63:56>(v2818)
  t425 = extract<55:48>(v2818)
  t426 = extract<47:40>(v2818)
  t427 = extract<39:32>(v2818)
  t428 = extract<31:24>(v2818)
  t429 = extract<23:16>(v2818)
  t430 = extract<15:8>(v2818)
  t431 = extract<63:56>(v2928)
  t432 = extract<55:48>(v2928)
  t433 = extract<47:40>(v2928)
  t434 = extract<39:32>(v2928)
  t435 = extract<31:24>(v2928)
  t436 = extract<23:16>(v2928)
  t437 = extract<15:8>(v2928)
  t438 = extract<63:56>(v2961)
  t439 = extract<55:48>(v2961)
  t440 = extract<47:40>(v2961)
  t441 = extract<39:32>(v2961)
  t442 = extract<31:24>(v2961)
  t443 = extract<23:16>(v2961)
  t444 = extract<15:8>(v2961)
  t445 = extract<63:56>(v2987)
  t446 = extract<55:48>(v2987)
  t447 = extract<47:40>(v2987)
  t448 = extract<39:32>(v2987)
  t449 = extract<31:24>(v2987)
  t450 = extract<23:16>(v2987)
  t451 = extract<15:8>(v2987)
  t452 = extract<63:56>(v3000)
  t453 = extract<55:48>(v3000)
  t454 = extract<47:40>(v3000)
  t455 = extract<39:32>(v3000)
  t456 = extract<31:24>(v3000)
  t457 = extract<23:16>(v3000)
  t458 = extract<15:8>(v3000)
  t459 = extract<63:56>(v3013)
  t460 = extract<55:48>(v3013)
  t461 = extract<47:40>(v3013)
  t462 = extract<39:32>(v3013)
  t463 = extract<31:24>(v3013)
  t464 = extract<23:16>(v3013)
  t465 = extract<15:8>(v3013)
  t466 = extract<63:56>(v3317)
  t467 = extract<55:48>(v3317)
  t468 = extract<47:40>(v3317)
  t469 = extract<39:32>(v3317)
  t470 = extract<31:24>(v3317)
  t471 = extract<23:16>(v3317)
  t472 = extract<15:8>(v3317)
  t473 = extract<31:0>(v3840)
  t474 = (v3844 >> 0x14)
  t475 = (v3857 & 0xfffff)
  t476 = extract<31:0>((0xf8001 + v3840))
  t477 = (v3868 & 0xfffff)
  t478 = (v3871 - v3860)
  t479 = (extract<31:0>(v3887) - 0x1)
  t480 = (v3895 >> 0xb)
  t481 = (v3903 & 0x1)
  t482 = extract<63:56>(v3840)
  t483 = extract<55:48>(v3840)
  t484 = extract<47:40>(v3840)
  t485 = extract<39:32>(v3840)
  t486 = extract<31:24>(v3840)
  t487 = extract<23:16>(v3840)
  t488 = extract<15:8>(v3840)
  t489 = (v3930 >> 0x1f)
  t490 = (((extract<7:0>(v3933) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911))))) & extract<7:0>(v3933)) ^ (((v4240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3933) ^ extract<7:0>(v3911)) & extract<7:0>(v3933)) ^ extract<7:0>(v3911)))))
  t491 = zext<?>(v4330)
  t492 = extract<63:56>(v4332)
  t493 = extract<55:48>(v4332)
  t494 = extract<47:40>(v4332)
  t495 = extract<39:32>(v4332)
  t496 = extract<31:24>(v4331)
  t497 = extract<23:16>(v4331)
  t498 = extract<15:8>(v4331)
  t499 = extract<31:0>((v6442 + v6453))
  t500 = (v6455 & 0x3ffffff)
  t501 = extract<31:0>(v6453)
  t502 = (v6497 >> 0x1a)
  t503 = (0x3ea3f3c - v6458)
  t504 = (v6500 + extract<31:0>(v6523))
  t505 = (0x10 + v6525)
  t506 = (0x3ffffff & v6534)
  t507 = (0x10 - v6543)
  t508 = (extract<31:0>(v6605) & extract<31:0>(v6523))
  t509 = (v6607 | extract<31:0>(v6589))
  t510 = extract<31:0>((v6453 * 0x8))
  t511 = extract<31:0>((0xffffffffffffffff + v6689))
  t512 = ((extract<7:0>((0xffffffffffffffff + v6689)) & 0x1f) - 0x1f)
  t513 = ((extract<7:0>((0xffffffffffffffff + v6689)) & 0x1f) - (extract<7:0>((v6453 * 0x8)) & 0x18))
  t514 = (0x43ea3f3c >> (zext<32>((((((v6707 == 0) ? 0x1 : 0x0) - zext<?>(v6720)) << 0x5) | (extract<7:0>((v6453 * 0x8)) & 0x18))) & 0x1f))
  t515 = extract<31:0>((v6749 + v6434))
  t516 = extract<31:0>((v6758 + v6758))
  t517 = ((extract<7:0>((v6749 + v6434)) & 0x1f) - (extract<7:0>(v6748) & 0x1f))
  t518 = ((extract<7:0>((v6749 + v6434)) & 0x1f) - ((extract<7:0>((v6749 + v6434)) - extract<7:0>((v6758 + v6758))) & 0x1f))
  t519 = concat(v6428, v6429, v6430, v6874)
  t520 = (v6879 & 0x3c)
  t521 = (v6895 + v6895)
  t522 = extract<31:0>((v6880 + v6434))
  t523 = (v6912 - v6903)
  t524 = (v6912 & 0xfffff)
  t525 = (v6879 >> 0x14)
  t526 = (v6928 - 0x3c)
  t527 = (v6917 & 0xfffff)
  t528 = (v6928 - v6960)
  t529 = (extract<31:0>(v6978) << 0x14)
  t530 = (v6986 | v6960)
  t531 = extract<31:24>(v6994)
  t532 = extract<23:16>(v6994)
  t533 = extract<15:8>(v6994)
  t534 = extract<63:56>(v7076)
  t535 = extract<55:48>(v7076)
  t536 = extract<47:40>(v7076)
  t537 = extract<39:32>(v7076)
  t538 = (v6994 >> 0x14)
  t539 = extract<31:24>(v7091)
  t540 = extract<23:16>(v7091)
  t541 = extract<15:8>(v7091)
  t542 = extract<7:0>(v7091)
  t543 = (v6994 + 0x1)
  t544 = (v7106 & 0xfffff)
  t545 = (v7114 - 0x1)
  t546 = (extract<31:0>(v7132) << 0x14)
  t547 = (v7182 | v7114)
  t548 = extract<63:56>(v7191)
  t549 = extract<55:48>(v7191)
  t550 = extract<47:40>(v7191)
  t551 = extract<39:32>(v7191)
  t552 = extract<31:24>(v7190)
  t553 = extract<23:16>(v7190)
  t554 = extract<15:8>(v7190)
  t555 = (extract<31:0>(v7510) & 0x1)
  t556 = extract<63:56>(v7513)
  t557 = extract<55:48>(v7513)
  t558 = extract<47:40>(v7513)
  t559 = extract<39:32>(v7513)
  t560 = extract<31:24>(v7512)
  t561 = extract<23:16>(v7512)
  t562 = extract<15:8>(v7512)
  t563 = extract<63:56>(v8140)
  t564 = extract<55:48>(v8140)
  t565 = extract<47:40>(v8140)
  t566 = extract<39:32>(v8140)
  t567 = extract<31:24>(v8140)
  t568 = extract<23:16>(v8140)
  t569 = extract<15:8>(v8140)
  t570 = extract<31:0>((v8720 + v8713))
  t571 = (v8722 + 0x8da1ca8f)
  t572 = (v8725 & 0xfffff)
  t573 = extract<63:56>(v8768)
  t574 = extract<55:48>(v8768)
  t575 = extract<47:40>(v8768)
  t576 = extract<39:32>(v8768)
  t577 = extract<31:24>(v8768)
  t578 = extract<23:16>(v8768)
  t579 = extract<15:8>(v8768)
  t580 = (v8747 - 0x788c7)
  t581 = (extract<31:0>(v8847) << 0x14)
  t582 = (v8855 | v8747)
  t583 = extract<63:56>(v8967)
  t584 = extract<55:48>(v8967)
  t585 = extract<47:40>(v8967)
  t586 = extract<39:32>(v8967)
  t587 = extract<31:24>(v8967)
  t588 = extract<23:16>(v8967)
  t589 = extract<15:8>(v8967)
  t590 = extract<63:56>(v8947)
  t591 = extract<55:48>(v8947)
  t592 = extract<47:40>(v8947)
  t593 = extract<39:32>(v8947)
  t594 = extract<31:24>(v8947)
  t595 = extract<23:16>(v8947)
  t596 = extract<15:8>(v8947)
  t597 = extract<63:56>(v9071)
  t598 = extract<55:48>(v9071)
  t599 = extract<47:40>(v9071)
  t600 = extract<39:32>(v9071)
  t601 = extract<31:24>(v9071)
  t602 = extract<23:16>(v9071)
  t603 = extract<15:8>(v9071)
  t604 = extract<63:56>(v9166)
  t605 = extract<55:48>(v9166)
  t606 = extract<47:40>(v9166)
  t607 = extract<39:32>(v9166)
  t608 = extract<31:24>(v9166)
  t609 = extract<23:16>(v9166)
  t610 = extract<15:8>(v9166)
  t611 = extract<63:56>(v9499)
  t612 = extract<55:48>(v9499)
  t613 = extract<47:40>(v9499)
  t614 = extract<39:32>(v9499)
  t615 = extract<31:24>(v9499)
  t616 = extract<23:16>(v9499)
  t617 = extract<15:8>(v9499)
  t618 = extract<63:56>(v9875)
  t619 = extract<55:48>(v9875)
  t620 = extract<47:40>(v9875)
  t621 = extract<39:32>(v9875)
  t622 = extract<31:24>(v9875)
  t623 = extract<23:16>(v9875)
  t624 = extract<15:8>(v9875)
  t625 = extract<63:56>(v9908)
  t626 = extract<55:48>(v9908)
  t627 = extract<47:40>(v9908)
  t628 = extract<39:32>(v9908)
  t629 = extract<31:24>(v9908)
  t630 = extract<23:16>(v9908)
  t631 = extract<15:8>(v9908)
  t632 = extract<63:56>(v9961)
  t633 = extract<55:48>(v9961)
  t634 = extract<47:40>(v9961)
  t635 = extract<39:32>(v9961)
  t636 = extract<31:24>(v9961)
  t637 = extract<23:16>(v9961)
  t638 = extract<15:8>(v9961)
  t639 = extract<63:56>(v10313)
  t640 = extract<55:48>(v10313)
  t641 = extract<47:40>(v10313)
  t642 = extract<39:32>(v10313)
  t643 = extract<31:24>(v10313)
  t644 = extract<23:16>(v10313)
  t645 = extract<15:8>(v10313)
  t646 = extract<63:56>(v10340)
  t647 = extract<55:48>(v10340)
  t648 = extract<47:40>(v10340)
  t649 = extract<39:32>(v10340)
  t650 = extract<31:24>(v10340)
  t651 = extract<23:16>(v10340)
  t652 = extract<15:8>(v10340)
  t653 = extract<63:56>(v10355)
  t654 = extract<55:48>(v10355)
  t655 = extract<47:40>(v10355)
  t656 = extract<39:32>(v10355)
  t657 = extract<31:24>(v10355)
  t658 = extract<23:16>(v10355)
  t659 = extract<15:8>(v10355)
  t660 = extract<63:56>(v10514)
  t661 = extract<55:48>(v10514)
  t662 = extract<47:40>(v10514)
  t663 = extract<39:32>(v10514)
  t664 = extract<31:24>(v10514)
  t665 = extract<23:16>(v10514)
  t666 = extract<15:8>(v10514)
  t667 = extract<63:56>(v10527)
  t668 = extract<55:48>(v10527)
  t669 = extract<47:40>(v10527)
  t670 = extract<39:32>(v10527)
  t671 = extract<31:24>(v10527)
  t672 = extract<23:16>(v10527)
  t673 = extract<15:8>(v10527)
  t674 = extract<63:56>(v10553)
  t675 = extract<55:48>(v10553)
  t676 = extract<47:40>(v10553)
  t677 = extract<39:32>(v10553)
  t678 = extract<31:24>(v10553)
  t679 = extract<23:16>(v10553)
  t680 = extract<15:8>(v10553)
  t681 = extract<63:56>(v10566)
  t682 = extract<55:48>(v10566)
  t683 = extract<47:40>(v10566)
  t684 = extract<39:32>(v10566)
  t685 = extract<31:24>(v10566)
  t686 = extract<23:16>(v10566)
  t687 = extract<15:8>(v10566)
  t688 = extract<63:56>(v10579)
  t689 = extract<55:48>(v10579)
  t690 = extract<47:40>(v10579)
  t691 = extract<39:32>(v10579)
  t692 = extract<31:24>(v10579)
  t693 = extract<23:16>(v10579)
  t694 = extract<15:8>(v10579)
  t695 = extract<63:56>(v10592)
  t696 = extract<55:48>(v10592)
  t697 = extract<47:40>(v10592)
  t698 = extract<39:32>(v10592)
  t699 = extract<31:24>(v10592)
  t700 = extract<23:16>(v10592)
  t701 = extract<15:8>(v10592)
  t702 = extract<63:56>(v10618)
  t703 = extract<55:48>(v10618)
  t704 = extract<47:40>(v10618)
  t705 = extract<39:32>(v10618)
  t706 = extract<31:24>(v10618)
  t707 = extract<23:16>(v10618)
  t708 = extract<15:8>(v10618)
  t709 = extract<63:56>(v10644)
  t710 = extract<55:48>(v10644)
  t711 = extract<47:40>(v10644)
  t712 = extract<39:32>(v10644)
  t713 = extract<31:24>(v10644)
  t714 = extract<23:16>(v10644)
  t715 = extract<15:8>(v10644)
  t716 = (v11599 - v11590)
  t717 = (extract<31:0>(v11606) + zext<?>(v11615))
  t718 = extract<63:56>(v13292)
  t719 = extract<55:48>(v13292)
  t720 = extract<47:40>(v13292)
  t721 = extract<39:32>(v13292)
  t722 = extract<31:24>(v13292)
  t723 = extract<23:16>(v13292)
  t724 = extract<15:8>(v13292)
  t725 = extract<63:56>(v13576)
  t726 = extract<55:48>(v13576)
  t727 = extract<47:40>(v13576)
  t728 = extract<39:32>(v13576)
  t729 = extract<31:24>(v13576)
  t730 = extract<23:16>(v13576)
  t731 = extract<15:8>(v13576)
  t732 = (extract<31:0>(v13716) & 0x65c8734)
  t733 = (v13805 - v13798)
  t734 = ((0x32e439a + extract<31:0>(v13814)) + zext<?>(v13830))
  t735 = (v13805 - v13845)
  t736 = (v13836 - (v13734 + zext<?>(v13856)))
  t737 = extract<63:56>(v14076)
  t738 = extract<55:48>(v14076)
  t739 = extract<47:40>(v14076)
  t740 = extract<39:32>(v14076)
  t741 = extract<31:24>(v14076)
  t742 = extract<23:16>(v14076)
  t743 = extract<15:8>(v14076)
  t744 = extract<63:56>(v14743)
  t745 = extract<55:48>(v14743)
  t746 = extract<47:40>(v14743)
  t747 = extract<39:32>(v14743)
  t748 = extract<31:24>(v14743)
  t749 = extract<23:16>(v14743)
  t750 = extract<15:8>(v14743)
  t751 = extract<63:56>(v15135)
  t752 = extract<55:48>(v15135)
  t753 = extract<47:40>(v15135)
  t754 = extract<39:32>(v15135)
  t755 = extract<31:24>(v15135)
  t756 = extract<23:16>(v15135)
  t757 = extract<15:8>(v15135)
  t758 = extract<63:56>(v15636)
  t759 = extract<55:48>(v15636)
  t760 = extract<47:40>(v15636)
  t761 = extract<39:32>(v15636)
  t762 = extract<31:24>(v15636)
  t763 = extract<23:16>(v15636)
  t764 = extract<15:8>(v15636)
  t765 = extract<63:56>(v15651)
  t766 = extract<55:48>(v15651)
  t767 = extract<47:40>(v15651)
  t768 = extract<39:32>(v15651)
  t769 = extract<31:24>(v15651)
  t770 = extract<23:16>(v15651)
  t771 = extract<15:8>(v15651)
  t772 = extract<63:56>(v15664)
  t773 = extract<55:48>(v15664)
  t774 = extract<47:40>(v15664)
  t775 = extract<39:32>(v15664)
  t776 = extract<31:24>(v15664)
  t777 = extract<23:16>(v15664)
  t778 = extract<15:8>(v15664)
  t779 = extract<63:56>(v15701)
  t780 = extract<55:48>(v15701)
  t781 = extract<47:40>(v15701)
  t782 = extract<39:32>(v15701)
  t783 = extract<31:24>(v15701)
  t784 = extract<23:16>(v15701)
  t785 = extract<15:8>(v15701)
  t786 = extract<63:56>(v14892)
  t787 = extract<55:48>(v14892)
  t788 = extract<47:40>(v14892)
  t789 = extract<39:32>(v14892)
  t790 = extract<31:24>(v14892)
  t791 = extract<23:16>(v14892)
  t792 = extract<15:8>(v14892)
  t793 = extract<63:56>(v15725)
  t794 = extract<55:48>(v15725)
  t795 = extract<47:40>(v15725)
  t796 = extract<39:32>(v15725)
  t797 = extract<31:24>(v15725)
  t798 = extract<23:16>(v15725)
  t799 = extract<15:8>(v15725)
  t800 = extract<63:56>(v15331)
  t801 = extract<55:48>(v15331)
  t802 = extract<47:40>(v15331)
  t803 = extract<39:32>(v15331)
  t804 = extract<31:24>(v15331)
  t805 = extract<23:16>(v15331)
  t806 = extract<15:8>(v15331)
  t807 = extract<63:56>(v16498)
  t808 = extract<55:48>(v16498)
  t809 = extract<47:40>(v16498)
  t810 = extract<39:32>(v16498)
  t811 = extract<31:24>(v16498)
  t812 = extract<23:16>(v16498)
  t813 = extract<15:8>(v16498)
  t814 = extract<63:56>(v16755)
  t815 = extract<55:48>(v16755)
  t816 = extract<47:40>(v16755)
  t817 = extract<39:32>(v16755)
  t818 = extract<31:24>(v16755)
  t819 = extract<23:16>(v16755)
  t820 = extract<15:8>(v16755)
  t821 = extract<63:56>(v16759)
  t822 = extract<55:48>(v16759)
  t823 = extract<47:40>(v16759)
  t824 = extract<39:32>(v16759)
  t825 = extract<31:24>(v16759)
  t826 = extract<23:16>(v16759)
  t827 = extract<15:8>(v16759)
  t828 = extract<63:56>(v16775)
  t829 = extract<55:48>(v16775)
  t830 = extract<47:40>(v16775)
  t831 = extract<39:32>(v16775)
  t832 = extract<31:24>(v16775)
  t833 = extract<23:16>(v16775)
  t834 = extract<15:8>(v16775)
  t835 = extract<63:56>(v16733)
  t836 = extract<55:48>(v16733)
  t837 = extract<47:40>(v16733)
  t838 = extract<39:32>(v16733)
  t839 = extract<31:24>(v16733)
  t840 = extract<23:16>(v16733)
  t841 = extract<15:8>(v16733)
  t842 = extract<63:56>(v16767)
  t843 = extract<55:48>(v16767)
  t844 = extract<47:40>(v16767)
  t845 = extract<39:32>(v16767)
  t846 = extract<31:24>(v16767)
  t847 = extract<23:16>(v16767)
  t848 = extract<15:8>(v16767)
  t849 = extract<7:0>(v17012)
  t850 = (0x2 * extract<7:0>(v17012))
  t851 = (0x3 * extract<7:0>(v17012))
  t852 = (0x4 * extract<7:0>(v17012))
  t853 = (0x5 * extract<7:0>(v17012))
  t854 = (0x6 * extract<7:0>(v17012))
  t855 = (0x7 * extract<7:0>(v17012))
  t856 = (0x8 * extract<7:0>(v17012))
  t857 = (0x9 * extract<7:0>(v17012))
  t858 = (0xa * extract<7:0>(v17012))
  t859 = (0xb * extract<7:0>(v17012))
  t860 = (0xc * extract<7:0>(v17012))
  t861 = (0xd * extract<7:0>(v17012))
  t862 = (0xe * extract<7:0>(v17012))
  t863 = (0xf * extract<7:0>(v17012))
  t864 = (0x10 * extract<7:0>(v17012))
  t865 = (0x11 * extract<7:0>(v17012))
  t866 = (0x12 * extract<7:0>(v17012))
  t867 = (0x13 * extract<7:0>(v17012))
  t868 = (0x14 * extract<7:0>(v17012))
  t869 = (0x15 * extract<7:0>(v17012))
  t870 = (0x16 * extract<7:0>(v17012))
  t871 = (0x17 * extract<7:0>(v17012))
  t872 = (0x18 * extract<7:0>(v17012))
  t873 = (0x19 * extract<7:0>(v17012))
  t874 = (0x1a * extract<7:0>(v17012))
  t875 = (0x1b * extract<7:0>(v17012))
  t876 = (0x1c * extract<7:0>(v17012))
  t877 = (0x1d * extract<7:0>(v17012))
  t878 = (0x1e * extract<7:0>(v17012))
  t879 = (0x1f * extract<7:0>(v17012))
  t880 = (0x20 * extract<7:0>(v17012))
  t881 = (0x21 * extract<7:0>(v17012))
  t882 = (0x22 * extract<7:0>(v17012))
  t883 = (0x23 * extract<7:0>(v17012))
  t884 = (0x24 * extract<7:0>(v17012))
  t885 = (0x25 * extract<7:0>(v17012))
  t886 = (0x26 * extract<7:0>(v17012))
  t887 = (0x27 * extract<7:0>(v17012))
  t888 = (0x28 * extract<7:0>(v17012))
  t889 = (0x29 * extract<7:0>(v17012))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801ac583: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057b9ea: mov rbp, rsp
    rbp = v2770;

    // 0x18057b9f4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18057b9ff: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18057ba0b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18057ba17: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18057ba20: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18057ba28: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18057ba5f: mov rcx, r13
    rcx = v2900;

    // 0x18057ba72: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18057ba7e: imul rdx, rsi
    rdx = v2920;

    // 0x18057ba88: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18057baa6: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18057bab5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18057bac4: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x18057bad3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18057baf1: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x18057bb11: mov rsi, rbx
    rsi = v3056;

    // 0x18057bb14: xor rsi, rax
    rsi = v3058;

    // 0x18057bb1b: mov rcx, rsi
    rcx = v3069;

    // 0x18057bb22: mov rdx, rsi
    rdx = v3069;

    // 0x18057bb3d: mov rdi, rbx
    rdi = v3056;

    // 0x18057bb40: xor rdi, rsi
    rdi = v3109;

    // 0x18057bb47: mov rcx, rdi
    rcx = v3120;

    // 0x18057bb4e: mov rax, rdi
    rax = v3120;

    // 0x18057bb6c: mov rdi, rbx
    rdi = v3056;

    // 0x18057bb6f: xor rdi, rsi
    rdi = v3167;

    // 0x18057bb76: mov rcx, rdi
    rcx = v3178;

    // 0x18057bb7d: mov r8, rdi
    r8 = v3178;

    // 0x18057bbb8: mov rdi, rbx
    rdi = v3056;

    // 0x18057bbbb: xor rdi, rsi
    rdi = v3250;

    // 0x18057bbc2: mov rcx, rdi
    rcx = v3261;

    // 0x18057bbc9: mov r8, rdi
    r8 = v3261;

    // 0x18057bbea: xor r15, r10
    r15 = t1;

    // 0x18057bc27: mov r11, rbx
    r11 = v3056;

    // 0x18057bc2a: mov rax, rbx
    rax = v3056;

    // 0x18057bc31: mov r8, rax
    r8 = v3401;

    // 0x18057bc3b: mov rax, rbx
    rax = v3056;

    // 0x18057bc42: mov rsi, rax
    rsi = v3423;

    // 0x18057bcd5: imul rax, rdx
    rax = v3627;

    // 0x18057bce2: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3720;

    // 0x18057bcf6: mov r14, qword ptr [rbp - 0x40]
    r14 = v2846;

    // 0x18057bd18: mov r13, qword ptr [rbp - 0x78]
    r13 = v2831;

    // 0x18057bd3d: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t2;

    // 0x18057bd45: mov eax, esi
    rax = t3;

    // 0x18057bd47: shr eax, 0x14
    rax = t4;

    // 0x18057bd4f: mov ecx, esi
    rcx = t5;

    // 0x18057bd51: and ecx, ebx
    rcx = t6;

    // 0x18057bd53: lea edx, [rsi + 0xf8001]
    rdx = t7;

    // 0x18057bd59: and edx, ebx
    rdx = t8;

    // 0x18057bd5d: adc ax, 0
    rax = t9;

    // 0x18057bd61: dec eax
    rax = t10;

    // 0x18057bd63: shr eax, 0xb
    rax = t11;

    // 0x18057bd66: and eax, 1
    rax = t12;

    // 0x18057bd70: mov r14d, esi
    r14 = t13;

    // 0x18057bd73: shr r14d, 0x1f
    r14 = t14;

    // 0x18057bd77: mov r15d, r14d
    r15 = t14;

    // 0x18057bd7a: xor r15b, al
    r15 = t15;

    // 0x18057bd7d: and r15b, r14b
    r15 = t16;

    // 0x18057bd80: xor r15b, al
    r15 = t17;

    // 0x18057bd8a: mov r12d, esi
    r12 = t18;

    // 0x18057bd97: mov r8, r12
    r8 = v3976;

    // 0x18057bd9a: xor r8, r10
    r8 = t19;

    // 0x18057bd9d: imul r8, r10
    r8 = t20;

    // 0x18057bda1: mov rcx, r8
    rcx = v3989;

    // 0x18057bda4: shr rcx, 0x3c
    rcx = t21;

    // 0x18057bda8: mov rdx, r8
    rdx = v3989;

    // 0x18057bdab: shr rdx, 0x20
    rdx = t22;

    // 0x18057bdaf: shr rdx, cl
    rdx = t23;

    // 0x18057bdbc: mov rax, r12
    rax = v3976;

    // 0x18057bdbf: xor rax, rbx
    rax = t24;

    // 0x18057bdc2: imul rax, rbx
    rax = t25;

    // 0x18057bdc6: mov rcx, rax
    rcx = v4029;

    // 0x18057bdc9: shr rcx, 0x3c
    rcx = t26;

    // 0x18057bdcd: mov rsi, rax
    rsi = v4029;

    // 0x18057bdd0: shr rsi, 0x20
    rsi = t27;

    // 0x18057bdd4: shr rsi, cl
    rsi = t28;

    // 0x18057bdd7: xor rdx, r8
    rdx = t29;

    // 0x18057bdda: imul rdx, r10
    rdx = t30;

    // 0x18057bdde: xor rsi, rax
    rsi = t31;

    // 0x18057bde1: imul rsi, rbx
    rsi = t32;

    // 0x18057bde5: xor rdx, rsi
    rdx = t33;

    // 0x18057bdf2: xor rax, rdx
    rax = t34;

    // 0x18057bdff: mov r8, r12
    r8 = v3976;

    // 0x18057be02: xor r8, rdx
    r8 = t35;

    // 0x18057be05: imul r8, rdx
    r8 = t36;

    // 0x18057be09: mov rcx, r8
    rcx = v4107;

    // 0x18057be0c: shr rcx, 0x3c
    rcx = t37;

    // 0x18057be10: mov r10, r8
    r10 = v4107;

    // 0x18057be13: shr r10, 0x20
    r10 = t38;

    // 0x18057be17: shr r10, cl
    r10 = t39;

    // 0x18057be1a: xor r10, r8
    r10 = t40;

    // 0x18057be1d: imul r10, rdx
    r10 = t41;

    // 0x18057be21: xor r10, rsi
    r10 = t42;

    // 0x18057be2e: xor rdx, r10
    rdx = t43;

    // 0x18057be31: or rdx, rax
    rdx = t44;

    // 0x18057be3e: xor r12, rax
    r12 = t45;

    // 0x18057be41: imul r12, rax
    r12 = t46;

    // 0x18057be45: mov rcx, r12
    rcx = v4179;

    // 0x18057be48: shr rcx, 0x3c
    rcx = t47;

    // 0x18057be4c: mov r8, r12
    r8 = v4179;

    // 0x18057be4f: shr r8, 0x20
    r8 = t48;

    // 0x18057be53: shr r8, cl
    r8 = t49;

    // 0x18057be56: xor r8, r12
    r8 = t50;

    // 0x18057be59: imul r8, rax
    r8 = t51;

    // 0x18057be5d: xor r8, rsi
    r8 = t52;

    // 0x18057be6a: xor rax, r8
    rax = t53;

    // 0x18057be6d: or rax, rdx
    rax = t54;

    // 0x18057be85: not r15b
    r15 = t55;

    // 0x18057be88: setne al
    rax = t56;

    // 0x18057be8b: and al, r15b
    rax = t57;

    // 0x18057be8e: mov ecx, r14d
    rcx = t14;

    // 0x18057be91: xor cl, al
    rcx = t58;

    // 0x18057be93: and cl, r14b
    rcx = t59;

    // 0x18057beb1: xor cl, al
    rcx = t60;

    // 0x18057beb3: movzx eax, cl
    rax = t61;

    // 0x18057beba: imul r11, rax
    r11 = t62;

    // 0x18057bebe: add rsi, r11
    rsi = t63;

    // 0x18057bec1: mov r13, qword ptr [rbp - 0x30]
    r13 = v3775;

    // 0x18057c153: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3026;

    // 0x18057c15e: add rax, qword ptr [rbp - 0x60]
    rax = v3357;

    // 0x18057c180: mov r8, qword ptr [rbp - 0x50]
    r8 = v2844;

    // 0x18057c1a0: add r8, rax
    r8 = v5546;

    // 0x18057c1b0: imul rdx, qword ptr [rbp - 0x38]
    rdx = t64;

    // 0x18057c1b5: add rsi, rdx
    rsi = t65;

    // 0x18057c1bc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4244;

    // 0x18057c1e4: mov r8, rdx
    r8 = v5605;

    // 0x18057c1e7: mov r9, rdx
    r9 = v5605;

    // 0x18057c205: mov r8, rdx
    r8 = v5679;

    // 0x18057c20f: mov r8, r9
    r8 = v5640;

    // 0x18057c254: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3056;

    // 0x18057c258: mov rdx, rbx
    rdx = v5782;

    // 0x18057c25b: xor rdx, r8
    rdx = v5780;

    // 0x18057c262: mov rcx, rdx
    rcx = v5793;

    // 0x18057c269: mov rax, rdx
    rax = v5793;

    // 0x18057c280: mov r11, rbx
    r11 = v5782;

    // 0x18057c283: mov r15, rbx
    r15 = v5782;

    // 0x18057c286: xor r11, r9
    r11 = v5829;

    // 0x18057c28d: mov rcx, r11
    rcx = v5842;

    // 0x18057c294: mov rdx, r11
    rdx = v5842;

    // 0x18057c2b6: mov r9, rbx
    r9 = v5782;

    // 0x18057c2b9: xor r9, r8
    r9 = v5893;

    // 0x18057c2c0: mov rcx, r9
    rcx = v5904;

    // 0x18057c2c7: mov r11, r9
    r11 = v5904;

    // 0x18057c302: mov r9, rbx
    r9 = v5782;

    // 0x18057c305: xor r9, r8
    r9 = v5976;

    // 0x18057c30c: mov rcx, r9
    rcx = v5987;

    // 0x18057c313: mov r11, r9
    r11 = v5987;

    // 0x18057c388: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3423;

    // 0x18057c3a3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3401;

    // 0x18057c3d3: or rax, qword ptr [rbp - 0x20]
    rax = v6279;

    // 0x18057c3de: imul rcx, rax
    rcx = v6045;

    // 0x18057c3f3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3801;

    // 0x18057c407: mov r13, qword ptr [rbp - 0x38]
    r13 = v4332;

    // 0x18057c40b: imul r9, r13
    r9 = t66;

    // 0x18057c40f: add r9, rax
    r9 = t67;

    // 0x18057c412: mov rax, qword ptr [rbp - 0x78]
    rax = v2831;

    // 0x18057c419: add r9, rax
    r9 = t68;

    // 0x18057c420: mov rax, r15
    rax = v6383;

    // 0x18057c426: imul rax, qword ptr [rbp - 0x18]
    rax = v6387;

    // 0x18057c42b: sub r9, rax
    r9 = t69;

    // 0x18057c438: add rdx, r9
    rdx = t70;

    // 0x18057c43e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4359;

    // 0x18057c44b: mov r11, qword ptr [rbp - 0x30]
    r11 = v3775;

    // 0x18057c45d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3840;

    // 0x18057c464: lea eax, [r9 + r8]
    rax = t71;

    // 0x18057c468: and eax, r14d
    rax = t72;

    // 0x18057c46b: mov rsi, r9
    rsi = v6442;

    // 0x18057c46e: mov r10, r9
    r10 = v6442;

    // 0x18057c47e: mov r9d, r8d
    r9 = t73;

    // 0x18057c481: shr r9d, 0x1a
    r9 = t74;

    // 0x18057c489: seta cl
    rcx = t75;

    // 0x18057c48c: add r9d, ecx
    r9 = t76;

    // 0x18057c48f: add esi, r9d
    rsi = t77;

    // 0x18057c492: and r14d, esi
    r14 = t78;

    // 0x18057c495: shl rsi, 0x1a
    rsi = t79;

    // 0x18057c499: or rax, rsi
    rax = t80;

    // 0x18057c49c: mov rdx, r10
    rdx = v6468;

    // 0x18057c4a8: seta sil
    rsi = t81;

    // 0x18057c4b2: sete r10b
    r10 = t82;

    // 0x18057c4b6: and r10d, ecx
    r10 = t83;

    // 0x18057c4b9: or r10d, esi
    r10 = t84;

    // 0x18057c4bc: add r10d, edx
    r10 = t84;

    // 0x18057c4c9: and rcx, rax
    rcx = t85;

    // 0x18057c4cc: shl r10, 0x34
    r10 = t86;

    // 0x18057c4d0: or rcx, r10
    rcx = t87;

    // 0x18057c4da: sub r10, rcx
    r10 = t88;

    // 0x18057c4dd: sub rcx, r15
    rcx = t89;

    // 0x18057c4e0: imul r10, r13
    r10 = t90;

    // 0x18057c4e4: add r10, rcx
    r10 = t91;

    // 0x18057c4eb: lea eax, [r8*8]
    rax = t92;

    // 0x18057c4f3: lea edx, [rax - 1]
    rdx = t93;

    // 0x18057c4f6: and dl, 0x1f
    rdx = t94;

    // 0x18057c4fc: setne cl
    rcx = t95;

    // 0x18057c4ff: and al, 0x18
    rax = t96;

    // 0x18057c503: sbb cl, 0
    rcx = t97;

    // 0x18057c506: shl cl, 5
    rcx = t98;

    // 0x18057c509: or cl, al
    rcx = t99;

    // 0x18057c50b: shr edi, cl
    rdi = t100;

    // 0x18057c50d: mov eax, edi
    rax = t100;

    // 0x18057c50f: and al, r12b
    rax = t101;

    // 0x18057c512: lea ecx, [rdi + r12]
    rcx = t102;

    // 0x18057c516: mov edx, ecx
    rdx = t102;

    // 0x18057c518: lea esi, [rax + rax]
    rsi = t103;

    // 0x18057c51b: sub cl, sil
    rcx = t104;

    // 0x18057c51e: mov ebx, edi
    rbx = t100;

    // 0x18057c520: and bl, 0x1f
    rbx = t105;

    // 0x18057c523: and dl, 0x1f
    rdx = t106;

    // 0x18057c52d: shr dil, 5
    rdi = t107;

    // 0x18057c531: shr al, 4
    rax = t108;

    // 0x18057c536: adc dil, sil
    rdi = t109;

    // 0x18057c539: and cl, 0x1f
    rcx = t110;

    // 0x18057c53e: sbb dil, al
    rdi = t111;

    // 0x18057c541: shl dil, 5
    rdi = t112;

    // 0x18057c545: or dil, cl
    rdi = t113;

    // 0x18057c54c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4359;

    // 0x18057c550: mov eax, dword ptr [rdi + r15]
    rax = t114;

    // 0x18057c554: mov ecx, eax
    rcx = t114;

    // 0x18057c55d: and ecx, r12d
    rcx = t115;

    // 0x18057c560: add ecx, ecx
    rcx = t116;

    // 0x18057c562: lea edx, [rax + r12]
    rdx = t117;

    // 0x18057c566: mov esi, edx
    rsi = t117;

    // 0x18057c568: sub edx, ecx
    rdx = t118;

    // 0x18057c56f: and esi, ecx
    rsi = t119;

    // 0x18057c571: shr eax, 0x14
    rax = t120;

    // 0x18057c577: adc ax, 0
    rax = t121;

    // 0x18057c57b: and edx, ecx
    rdx = t122;

    // 0x18057c584: sbb ax, 0
    rax = t123;

    // 0x18057c588: shl eax, 0x14
    rax = t124;

    // 0x18057c58b: or eax, edx
    rax = t125;

    // 0x18057c58d: mov rsi, r15
    rsi = v6383;

    // 0x18057c59e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2846;

    // 0x18057c5a5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3801;

    // 0x18057c5ca: imul rcx, r13
    rcx = t126;

    // 0x18057c5ce: add r15, rcx
    r15 = t127;

    // 0x18057c5d5: mov eax, dword ptr [r15 + rsi]
    rax = t125;

    // 0x18057c5e0: mov ecx, eax
    rcx = t125;

    // 0x18057c5e2: shr ecx, 0x14
    rcx = t128;

    // 0x18057c5eb: inc eax
    rax = t129;

    // 0x18057c5ed: and eax, ebx
    rax = t130;

    // 0x18057c5f2: mov edi, ecx
    rdi = t128;

    // 0x18057c5f4: adc di, 0
    rdi = t131;

    // 0x18057c602: mov r11, qword ptr [rbp - 0x88]
    r11 = v2805;

    // 0x18057c609: mov r9, r11
    r9 = v7142;

    // 0x18057c60c: xor r9, rdx
    r9 = t132;

    // 0x18057c60f: imul r9, rdx
    r9 = t133;

    // 0x18057c613: mov rcx, r9
    rcx = v7153;

    // 0x18057c616: shr rcx, 0x3c
    rcx = t134;

    // 0x18057c61a: mov r14, r9
    r14 = v7153;

    // 0x18057c61d: shr r14, 0x20
    r14 = t135;

    // 0x18057c621: shr r14, cl
    r14 = t136;

    // 0x18057c624: shl edi, 0x14
    rdi = t137;

    // 0x18057c627: or edi, eax
    rdi = t138;

    // 0x18057c62d: xor r14, r9
    r14 = t139;

    // 0x18057c630: imul r14, rdx
    r14 = t140;

    // 0x18057c63e: mov r9, r11
    r9 = v7142;

    // 0x18057c641: xor r9, rdx
    r9 = t141;

    // 0x18057c644: imul r9, rdx
    r9 = t142;

    // 0x18057c648: mov rcx, r9
    rcx = v7231;

    // 0x18057c64b: shr rcx, 0x3c
    rcx = t143;

    // 0x18057c64f: mov rax, r9
    rax = v7231;

    // 0x18057c652: shr rax, 0x20
    rax = t144;

    // 0x18057c656: shr rax, cl
    rax = t145;

    // 0x18057c659: xor rax, r9
    rax = t146;

    // 0x18057c65c: imul rax, rdx
    rax = t147;

    // 0x18057c660: xor rax, r14
    rax = t148;

    // 0x18057c66d: mov r9, r11
    r9 = v7142;

    // 0x18057c670: xor r9, rdx
    r9 = t149;

    // 0x18057c673: imul r9, rdx
    r9 = t150;

    // 0x18057c677: mov rcx, r9
    rcx = v7289;

    // 0x18057c67a: shr rcx, 0x3c
    rcx = t151;

    // 0x18057c67e: mov r10, r9
    r10 = v7289;

    // 0x18057c681: shr r10, 0x20
    r10 = t152;

    // 0x18057c685: shr r10, cl
    r10 = t153;

    // 0x18057c692: xor rcx, rax
    rcx = t154;

    // 0x18057c695: xor r10, r9
    r10 = t155;

    // 0x18057c698: imul r10, rdx
    r10 = t156;

    // 0x18057c69c: xor r10, r14
    r10 = t157;

    // 0x18057c6a9: xor rbx, r10
    rbx = t158;

    // 0x18057c6ac: or rbx, rcx
    rbx = t159;

    // 0x18057c6b9: mov rdx, r11
    rdx = v7142;

    // 0x18057c6bc: xor rdx, rax
    rdx = t160;

    // 0x18057c6bf: imul rdx, rax
    rdx = t161;

    // 0x18057c6c3: mov rcx, rdx
    rcx = v7372;

    // 0x18057c6c6: shr rcx, 0x3c
    rcx = t162;

    // 0x18057c6ca: mov r9, rdx
    r9 = v7372;

    // 0x18057c6cd: shr r9, 0x20
    r9 = t163;

    // 0x18057c6d1: shr r9, cl
    r9 = t164;

    // 0x18057c6d4: xor r9, rdx
    r9 = t165;

    // 0x18057c6d7: imul r9, rax
    r9 = t166;

    // 0x18057c6db: xor r9, r14
    r9 = t167;

    // 0x18057c6e8: xor rax, r9
    rax = t168;

    // 0x18057c6fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v3703;

    // 0x18057c701: imul rcx, r10
    rcx = v7432;

    // 0x18057c70c: mov rdi, r8
    rdi = v7013;

    // 0x18057c70f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2885;

    // 0x18057c724: imul r10, r8
    r10 = v7481;

    // 0x18057c735: imul r9, r12
    r9 = v7489;

    // 0x18057c739: or rax, rbx
    rax = t169;

    // 0x18057c741: sete al
    rax = t170;

    // 0x18057c744: and eax, edx
    rax = t171;

    // 0x18057c746: mov r8, rax
    r8 = v7513;

    // 0x18057c757: mov rdx, r11
    rdx = v7142;

    // 0x18057c75a: xor rdx, rax
    rdx = t172;

    // 0x18057c75d: imul rdx, rax
    rdx = t173;

    // 0x18057c761: mov rcx, rdx
    rcx = v7544;

    // 0x18057c764: shr rcx, 0x3c
    rcx = t174;

    // 0x18057c768: mov r11, rdx
    r11 = v7544;

    // 0x18057c76b: shr r11, 0x20
    r11 = t175;

    // 0x18057c76f: shr r11, cl
    r11 = t176;

    // 0x18057c772: xor r11, rdx
    r11 = t177;

    // 0x18057c775: imul r11, rax
    r11 = t178;

    // 0x18057c779: xor r11, r14
    r11 = t179;

    // 0x18057c786: add r14, r11
    r14 = t180;

    // 0x18057c793: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5556;

    // 0x18057c797: mov r13, rsi
    r13 = v7603;

    // 0x18057c79a: xor r13, rdx
    r13 = v7601;

    // 0x18057c7a1: mov rcx, r13
    rcx = v7614;

    // 0x18057c7a8: mov r12, r13
    r12 = v7614;

    // 0x18057c7bc: mov rbx, rsi
    rbx = v7603;

    // 0x18057c7bf: xor rbx, r11
    rbx = v7643;

    // 0x18057c7c6: mov rcx, rbx
    rcx = v7654;

    // 0x18057c7cd: mov rax, rbx
    rax = v7654;

    // 0x18057c7ff: mov rbx, rsi
    rbx = v7603;

    // 0x18057c802: xor rbx, rdx
    rbx = v7721;

    // 0x18057c809: mov rcx, rbx
    rcx = v7732;

    // 0x18057c810: mov r12, rbx
    r12 = v7732;

    // 0x18057c817: shr r12, cl
    r12 = v7747;

    // 0x18057c834: add r14, r10
    r14 = t181;

    // 0x18057c837: imul r14, r8
    r14 = t182;

    // 0x18057c83d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3775;

    // 0x18057c844: sub r10, r14
    r10 = t183;

    // 0x18057c851: add r12, r10
    r12 = t184;

    // 0x18057c86f: mov rbx, rsi
    rbx = v7603;

    // 0x18057c872: mov r8, rsi
    r8 = v7603;

    // 0x18057c875: xor rbx, r11
    rbx = v7863;

    // 0x18057c87c: mov rcx, rbx
    rcx = v7876;

    // 0x18057c883: mov r13, rbx
    r13 = v7876;

    // 0x18057c88d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7191;

    // 0x18057c8d2: mov r11, r8
    r11 = v7867;

    // 0x18057c8d5: mov r13, r8
    r13 = v7867;

    // 0x18057c8d8: xor r11, rdx
    r11 = v7975;

    // 0x18057c8df: mov rcx, r11
    rcx = v7988;

    // 0x18057c8e6: mov rbx, r11
    rbx = v7988;

    // 0x18057c907: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4332;

    // 0x18057c90b: and dl, dil
    rdx = t185;

    // 0x18057c90e: sub r10, r12
    r10 = v7819;

    // 0x18057c911: add rax, r10
    rax = t186;

    // 0x18057c918: sub r10, rax
    r10 = v8054;

    // 0x18057c925: add rcx, r10
    rcx = t187;

    // 0x18057c928: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7442;

    // 0x18057c936: add rsi, r14
    rsi = t188;

    // 0x18057c939: add rsi, r12
    rsi = v8110;

    // 0x18057c93c: add rsi, rax
    rsi = v8118;

    // 0x18057c947: add rsi, rcx
    rsi = v8126;

    // 0x18057c954: mov r8, qword ptr [rbp - 0x58]
    r8 = v6442;

    // 0x18057c98a: mov r9, rdx
    r9 = v8244;

    // 0x18057c991: or rcx, r9
    rcx = v8201;

    // 0x18057c9a1: sete r14b
    r14 = t189;

    // 0x18057c9d0: or rcx, rax
    rcx = v8349;

    // 0x18057c9d3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4244;

    // 0x18057ca12: mov r10, rdx
    r10 = v8452;

    // 0x18057ca19: or r9, r10
    r9 = v8462;

    // 0x18057ca1c: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5642;

    // 0x18057ca4f: or r9, rax
    r9 = v8555;

    // 0x18057ca55: imul r9, qword ptr [rbp - 0x68]
    r9 = v8576;

    // 0x18057ca67: imul r10, qword ptr [rbp - 0x50]
    r10 = t190;

    // 0x18057ca76: mov r11, r13
    r11 = v7979;

    // 0x18057ca79: mov rbx, r13
    rbx = v7979;

    // 0x18057ca7c: xor rbx, rax
    rbx = v8602;

    // 0x18057ca83: mov rcx, rbx
    rcx = v8615;

    // 0x18057ca8a: mov r13, rbx
    r13 = v8615;

    // 0x18057ca9e: xor r11, rdx
    r11 = v8644;

    // 0x18057caa5: mov rcx, r11
    rcx = v8653;

    // 0x18057caac: mov rdi, r11
    rdi = v8653;

    // 0x18057cace: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7076;

    // 0x18057cad5: lea edx, [rcx + rax]
    rdx = t191;

    // 0x18057cad8: add edx, 0x8da1ca8f
    rdx = t192;

    // 0x18057caef: and edx, eax
    rdx = t193;

    // 0x18057caf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v7513;

    // 0x18057caf5: or r14, qword ptr [rbp - 0x28]
    r14 = t194;

    // 0x18057caf9: mov r8, qword ptr [rbp - 0x20]
    r8 = v3703;

    // 0x18057cafd: mov rax, r8
    rax = v8764;

    // 0x18057cb00: or rax, r14
    rax = t195;

    // 0x18057cb07: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2818;

    // 0x18057cb0e: sub r12, r9
    r12 = v8786;

    // 0x18057cb11: imul r12, rax
    r12 = t196;

    // 0x18057cb15: sub r10, r9
    r10 = v8598;

    // 0x18057cb18: sub r10, r12
    r10 = t197;

    // 0x18057cb1b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7837;

    // 0x18057cb23: lea rax, [r9 + r12]
    rax = v8796;

    // 0x18057cb27: add rax, r10
    rax = v8822;

    // 0x18057cb30: adc cx, word ptr [rbp - 0x9c]
    rcx = t198;

    // 0x18057cb37: shl ecx, 0x14
    rcx = t199;

    // 0x18057cb3a: or ecx, edx
    rcx = t200;

    // 0x18057cb3c: sub rcx, r9
    rcx = v8864;

    // 0x18057cb3f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3840;

    // 0x18057cb46: sub rdx, r9
    rdx = v8879;

    // 0x18057cb49: sub rcx, r12
    rcx = t201;

    // 0x18057cb4c: sub rdx, r12
    rdx = t202;

    // 0x18057cb4f: sub rcx, r10
    rcx = v8889;

    // 0x18057cb52: sub rdx, r10
    rdx = v8897;

    // 0x18057cb55: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7957;

    // 0x18057cb60: add rax, rcx
    rax = v8824;

    // 0x18057cb63: sub rdx, rcx
    rdx = v8913;

    // 0x18057cb6a: add rdx, rax
    rdx = v8927;

    // 0x18057cb77: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8140;

    // 0x18057cb7b: add rax, rcx
    rax = t203;

    // 0x18057cb7e: add rax, 0x42058
    rax = t204;

    // 0x18057cb88: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x18057cbbf: mov r11, qword ptr [rbp - 0x40]
    r11 = v2846;

    // 0x18057cbd3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3317;

    // 0x18057cbda: mov r10, qword ptr [rbp - 0x120]
    r10 = v2928;

    // 0x18057cbe1: sub r10, r9
    r10 = t205;

    // 0x18057cbe4: mov r13, r14
    r13 = v8757;

    // 0x18057cbe7: or r13, rsi
    r13 = v9069;

    // 0x18057cbee: mov rcx, r8
    rcx = v8764;

    // 0x18057cbf1: or rcx, r13
    rcx = t206;

    // 0x18057cbf4: imul r10, rcx
    r10 = t207;

    // 0x18057cbf8: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3013;

    // 0x18057cbff: xor rax, rsi
    rax = t208;

    // 0x18057cc02: add r10, r9
    r10 = t209;

    // 0x18057cc05: sub rax, r10
    rax = t210;

    // 0x18057cc0c: xor rdx, rsi
    rdx = t211;

    // 0x18057cc0f: sub rdx, r10
    rdx = t212;

    // 0x18057cc12: sub rdx, rax
    rdx = v9138;

    // 0x18057cc15: add rax, r10
    rax = v9111;

    // 0x18057cc1c: add rax, rdx
    rax = v9154;

    // 0x18057cc24: mov rax, qword ptr [rbp - 0x48]
    rax = v3056;

    // 0x18057cc3d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3423;

    // 0x18057cc46: mov rdx, rsi
    rdx = v9217;

    // 0x18057cc4d: or r13, rdx
    r13 = v9191;

    // 0x18057cc75: or r13, rax
    r13 = v9276;

    // 0x18057cc78: mov rax, qword ptr [rbp - 0x108]
    rax = v6171;

    // 0x18057cc83: mov r10, qword ptr [rbp - 0x110]
    r10 = v6143;

    // 0x18057cc8a: or r10, rax
    r10 = v9299;

    // 0x18057cc98: or r10, rax
    r10 = v9308;

    // 0x18057cc9b: mov rax, r13
    rax = v9283;

    // 0x18057cca4: mov r8, qword ptr [rbp - 0x68]
    r8 = v6279;

    // 0x18057cca8: imul r10, r8
    r10 = v9341;

    // 0x18057ccac: mov rdx, rax
    rdx = v9333;

    // 0x18057ccb2: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2961;

    // 0x18057ccb9: add rsi, rdx
    rsi = t213;

    // 0x18057ccbc: imul rsi, rcx
    rsi = t214;

    // 0x18057ccc0: mov r9, rsi
    r9 = v9375;

    // 0x18057ccd7: sub rcx, rsi
    rcx = t215;

    // 0x18057cce4: add rsi, rcx
    rsi = t216;

    // 0x18057ccfa: add r10, r9
    r10 = t217;

    // 0x18057ccfd: sub rcx, r9
    rcx = t218;

    // 0x18057cd04: add r10, rsi
    r10 = v9449;

    // 0x18057cd07: sub rcx, rsi
    rcx = v9457;

    // 0x18057cd14: add rdx, rcx
    rdx = t219;

    // 0x18057cd1b: add rdx, r10
    rdx = v9469;

    // 0x18057cd26: mov rdx, r11
    rdx = v9038;

    // 0x18057cd31: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6442;

    // 0x18057cd38: mov r12, qword ptr [rbp - 0x90]
    r12 = v4244;

    // 0x18057cd45: imul r12, r8
    r12 = v9555;

    // 0x18057cd56: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2987;

    // 0x18057cd5d: imul rcx, rdx
    rcx = t220;

    // 0x18057cd61: sub rdx, r12
    rdx = v9577;

    // 0x18057cd64: imul rdx, qword ptr [rbp - 0x30]
    rdx = t221;

    // 0x18057cd69: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3056;

    // 0x18057cd70: imul rsi, qword ptr [rbp - 0x118]
    rsi = v9597;

    // 0x18057cd7f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3026;

    // 0x18057cd86: add rsi, rax
    rsi = v9620;

    // 0x18057cd8d: sub rsi, r14
    rsi = v9630;

    // 0x18057cd9a: add r10, rsi
    r10 = v9650;

    // 0x18057cdaa: add rax, qword ptr [rbp - 0x60]
    rax = v5556;

    // 0x18057cdc5: mov r11, qword ptr [rbp - 0x100]
    r11 = v6434;

    // 0x18057cdd0: sub r8, r12
    r8 = v9691;

    // 0x18057cdd3: sub r8, rdx
    r8 = t222;

    // 0x18057cdd6: mov r9, qword ptr [rbp - 0x18]
    r9 = v7837;

    // 0x18057cdde: sub r11, r12
    r11 = v9689;

    // 0x18057cde1: sub r11, rdx
    r11 = t223;

    // 0x18057cde4: sub r11, r8
    r11 = v9725;

    // 0x18057cdef: sub rax, r14
    rax = v9669;

    // 0x18057cdf2: sub rax, r10
    rax = v9749;

    // 0x18057cdf5: add rdi, rax
    rdi = v9679;

    // 0x18057cdfc: mov r9, rbx
    r9 = v8921;

    // 0x18057cdff: mov rsi, r15
    rsi = v8134;

    // 0x18057ce02: or r9, r15
    r9 = v8134;

    // 0x18057ce0f: mov r15, qword ptr [rbp - 0x138]
    r15 = v2974;

    // 0x18057ce1e: add rbx, r15
    rbx = v9790;

    // 0x18057ce21: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x18057ce2f: sub rcx, r12
    rcx = v9579;

    // 0x18057ce32: lea rbx, [r12 + rdx]
    rbx = v9591;

    // 0x18057ce36: sub rcx, rdx
    rcx = t224;

    // 0x18057ce39: add rbx, r8
    rbx = v9829;

    // 0x18057ce3c: sub rcx, r8
    rcx = v9831;

    // 0x18057ce3f: add rbx, r11
    rbx = v9839;

    // 0x18057ce42: sub rcx, r11
    rcx = v9847;

    // 0x18057ce49: add rcx, rbx
    rcx = v9855;

    // 0x18057ce4c: mov r12, r15
    r12 = v9808;

    // 0x18057ce60: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3000;

    // 0x18057ce67: imul rcx, rdx
    rcx = t225;

    // 0x18057ce6f: add rcx, rdx
    rcx = v9898;

    // 0x18057ce79: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3317;

    // 0x18057ce80: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3013;

    // 0x18057ce87: sub r11, rdx
    r11 = t226;

    // 0x18057ce8a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9071;

    // 0x18057ce8e: or rcx, r9
    rcx = v9939;

    // 0x18057ce91: mov r8, qword ptr [rbp - 0x20]
    r8 = v3703;

    // 0x18057ce95: or rcx, r8
    rcx = t227;

    // 0x18057ce98: imul rcx, r11
    rcx = t228;

    // 0x18057ce9c: add rcx, rdx
    rcx = t229;

    // 0x18057cea6: sub rax, rdi
    rax = v9757;

    // 0x18057cead: add r14, r13
    r14 = v9283;

    // 0x18057ceb4: add r14, r10
    r14 = v9745;

    // 0x18057ceb7: add r14, rdi
    r14 = v9773;

    // 0x18057ceba: add r14, rax
    r14 = v9988;

    // 0x18057cece: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3039;

    // 0x18057cedd: add rax, rcx
    rax = v10045;

    // 0x18057cef1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7463;

    // 0x18057cef5: imul rax, rdi
    rax = v10074;

    // 0x18057cf10: imul rax, rdi
    rax = v10092;

    // 0x18057cf28: mov r10, qword ptr [rbp - 0x18]
    r10 = v7837;

    // 0x18057cf30: add rdx, rcx
    rdx = v10108;

    // 0x18057cf4c: mov rcx, r8
    rcx = v9948;

    // 0x18057cf4f: imul rsi, r8
    rsi = v10145;

    // 0x18057cf5d: imul rcx, rax
    rcx = v10159;

    // 0x18057cf6e: imul rax, rdi
    rax = v10167;

    // 0x18057cf75: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7513;

    // 0x18057cf79: imul rdx, rcx
    rdx = t230;

    // 0x18057cf7d: sub rcx, rdx
    rcx = t231;

    // 0x18057cf80: mov rdi, rdx
    rdi = v10189;

    // 0x18057cf8d: add rdx, rcx
    rdx = t232;

    // 0x18057cf94: sub rcx, rdx
    rcx = v10193;

    // 0x18057cf97: mov r8, rdx
    r8 = v10213;

    // 0x18057cf9a: mov rdx, rcx
    rdx = v10217;

    // 0x18057cfa7: add rcx, rdx
    rcx = t233;

    // 0x18057cfb5: mov rax, rsi
    rax = v10251;

    // 0x18057cfb8: add rax, rdi
    rax = t234;

    // 0x18057cfbb: add rax, r8
    rax = v10261;

    // 0x18057cfbe: add rax, rcx
    rax = v10269;

    // 0x18057cfc1: mov rcx, rax
    rcx = v10277;

    // 0x18057cfce: add rax, rcx
    rax = t235;

    // 0x18057cfd1: add rax, qword ptr [rbp - 0x38]
    rax = t236;

    // 0x18057cfdc: pop rbp
    rbp = v2057;

    // 0x1811226bc: mov rbp, rsp
    rbp = v10318;

    // 0x1811226c6: mov rax, qword ptr [r12]
    rax = v8967;

    // 0x1811226d1: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x1811226d6: mov rax, qword ptr [r12 + 0x38]
    rax = v8947;

    // 0x1811226df: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1811226e7: mov rdx, qword ptr [r12 + 0x198]
    rdx = v10122;

    // 0x181122720: mov rdi, rsi
    rdi = v10412;

    // 0x181122735: mov rax, r15
    rax = v10440;

    // 0x181122738: mov r14, r15
    r14 = v10440;

    // 0x18112274f: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18112275b: imul rsi, rdi
    rsi = v10473;

    // 0x181122765: mov rax, qword ptr [r12 + 0x78]
    rax = v9166;

    // 0x18112276e: mov rax, qword ptr [r12 + 0x80]
    rax = v9499;

    // 0x18112277a: mov rax, qword ptr [r12 + 0x88]
    rax = v9800;

    // 0x181122789: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181122795: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811227a4: mov rax, qword ptr [r12 + 0xc8]
    rax = v9875;

    // 0x1811227b0: mov rax, qword ptr [r12 + 0xf0]
    rax = v9908;

    // 0x1811227ce: mov rax, qword ptr [r12 + 0x120]
    rax = v9961;

    // 0x1811227dd: mov rax, qword ptr [r12 + 0x170]
    rax = v10024;

    // 0x1811227e9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1811227f8: mov rax, qword ptr [r12 + 0x190]
    rax = v10055;

    // 0x181122811: mov rdi, qword ptr [rax + rcx]
    rdi = v2673;

    // 0x18112281f: mov r8, rdi
    r8 = v10672;

    // 0x181122829: mov rcx, r8
    rcx = v10685;

    // 0x181122830: mov rsi, r8
    rsi = v10685;

    // 0x18112284b: mov r9, rdi
    r9 = v10672;

    // 0x181122855: mov rcx, r9
    rcx = v10736;

    // 0x18112285c: mov rax, r9
    rax = v10736;

    // 0x18112287a: mov r9, rdi
    r9 = v10672;

    // 0x181122884: mov rcx, r9
    rcx = v10794;

    // 0x18112288b: mov r10, r9
    r10 = v10794;

    // 0x1811228c6: mov r9, rdi
    r9 = v10672;

    // 0x1811228d0: mov rcx, r9
    rcx = v10877;

    // 0x1811228d7: mov r10, r9
    r10 = v10877;

    // 0x181122905: mov r15, rdx
    r15 = v10370;

    // 0x181122913: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10368;

    // 0x18112292e: mov r9, rdi
    r9 = v10672;

    // 0x181122935: mov rax, rdi
    rax = v10672;

    // 0x181122998: sub rcx, rax
    rcx = v11155;

    // 0x18112299e: add r13, rax
    r13 = v11171;

    // 0x1811229a1: mov r14, qword ptr [rbp - 0x18]
    r14 = v10412;

    // 0x1811229a5: imul rcx, r14
    rcx = v11163;

    // 0x1811229b6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10631;

    // 0x1811229ba: mov r8, rsi
    r8 = v11203;

    // 0x1811229bd: xor r8, rdx
    r8 = v11201;

    // 0x1811229c4: mov rcx, r8
    rcx = v11214;

    // 0x1811229cb: mov rdi, r8
    rdi = v11214;

    // 0x1811229df: mov rax, rsi
    rax = v11203;

    // 0x1811229e2: xor rax, r9
    rax = v11243;

    // 0x1811229e9: mov rcx, rax
    rcx = v11254;

    // 0x1811229f0: mov r10, rax
    r10 = v11254;

    // 0x181122a22: mov r8, rsi
    r8 = v11203;

    // 0x181122a25: xor r8, rdx
    r8 = v11321;

    // 0x181122a2c: mov rcx, r8
    rcx = v11332;

    // 0x181122a33: mov r9, r8
    r9 = v11332;

    // 0x181122a74: or rcx, rax
    rcx = v11314;

    // 0x181122a85: xor rsi, r15
    rsi = v11431;

    // 0x181122a8c: mov rcx, rsi
    rcx = v11440;

    // 0x181122a93: mov rdx, rsi
    rdx = v11440;

    // 0x181122abe: mov rax, qword ptr [rax + r13]
    rax = v2673;

    // 0x181122ae0: imul r11, rax
    r11 = v11407;

    // 0x181122aea: imul r9, r14
    r9 = v11554;

    // 0x181122afb: mov rsi, qword ptr [rax + r8]
    rsi = v2673;

    // 0x181122aff: mov rcx, rbx
    rcx = v10353;

    // 0x181122b0c: and rcx, rdx
    rcx = t237;

    // 0x181122b0f: lea rax, [rbx + 0x108]
    rax = t238;

    // 0x181122b16: and rax, rdx
    rax = t239;

    // 0x181122b19: shr rbx, 0x23
    rbx = t240;

    // 0x181122b20: adc ebx, 0
    rbx = t241;

    // 0x181122b23: shl rbx, 0x23
    rbx = t242;

    // 0x181122b31: mov r8, rsi
    r8 = v11584;

    // 0x181122b34: mov r10, rsi
    r10 = v11584;

    // 0x181122b3e: mov rcx, r8
    rcx = v11650;

    // 0x181122b45: mov rsi, r8
    rsi = v11650;

    // 0x181122b56: sub rax, rcx
    rax = t243;

    // 0x181122b59: add rax, rbx
    rax = t244;

    // 0x181122b6d: mov r9, r10
    r9 = v11641;

    // 0x181122b77: mov rcx, r9
    rcx = v11719;

    // 0x181122b7e: mov rbx, r9
    rbx = v11719;

    // 0x181122b92: mov r15, r10
    r15 = v11641;

    // 0x181122b9c: mov rcx, r10
    rcx = v11759;

    // 0x181122ba3: mov r11, r10
    r11 = v11759;

    // 0x181122bcb: mov r11, rcx
    r11 = v11819;

    // 0x181122bdf: mov r8, r15
    r8 = v11750;

    // 0x181122bf0: mov rcx, r8
    rcx = v11861;

    // 0x181122bf7: mov r9, r8
    r9 = v11861;

    // 0x181122c1f: imul rax, r14
    rax = v11689;

    // 0x181122c4e: mov r9, r15
    r9 = v11750;

    // 0x181122c58: mov rcx, r9
    rcx = v11987;

    // 0x181122c5f: mov r11, r9
    r11 = v11987;

    // 0x181122c98: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10631;

    // 0x181122c9c: mov r9, rbx
    r9 = v12065;

    // 0x181122c9f: xor r9, rdx
    r9 = v12063;

    // 0x181122ca6: mov rcx, r9
    rcx = v12076;

    // 0x181122cad: mov rsi, r9
    rsi = v12076;

    // 0x181122ccb: mov r8, rbx
    r8 = v12065;

    // 0x181122cce: xor r8, rdx
    r8 = v12123;

    // 0x181122cd5: mov rcx, r8
    rcx = v12134;

    // 0x181122cdc: mov r9, r8
    r9 = v12134;

    // 0x181122ced: mov r8, r14
    r8 = v12105;

    // 0x181122d1e: mov r11, rbx
    r11 = v12065;

    // 0x181122d21: mov r15, rbx
    r15 = v12065;

    // 0x181122d24: xor r11, rsi
    r11 = v12227;

    // 0x181122d2b: mov rcx, r11
    rcx = v12240;

    // 0x181122d32: mov rbx, r11
    rbx = v12240;

    // 0x181122d73: mov r11, r15
    r11 = v12231;

    // 0x181122d76: mov r13, r15
    r13 = v12231;

    // 0x181122d79: xor r11, rdx
    r11 = v12332;

    // 0x181122d80: mov rcx, r11
    rcx = v12345;

    // 0x181122d87: mov rbx, r11
    rbx = v12345;

    // 0x181122dc7: mov rbx, r11
    rbx = v12433;

    // 0x181122dd4: mov rdx, r13
    rdx = v12336;

    // 0x181122dd7: xor rdx, rax
    rdx = v12437;

    // 0x181122dde: mov rcx, rdx
    rcx = v12448;

    // 0x181122de5: mov r11, rdx
    r11 = v12448;

    // 0x181122e06: mov rax, r11
    rax = v12506;

    // 0x181122e09: sub rax, r8
    rax = v12524;

    // 0x181122e23: mov rdx, r13
    rdx = v12336;

    // 0x181122e26: xor rdx, rax
    rdx = v12544;

    // 0x181122e2d: mov rcx, rdx
    rcx = v12555;

    // 0x181122e34: mov r9, rdx
    r9 = v12555;

    // 0x181122e4c: add rsi, r8
    rsi = v12187;

    // 0x181122e4f: sub r9, rsi
    r9 = v12595;

    // 0x181122e5f: mov rax, rdi
    rax = v12624;

    // 0x181122e62: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11516;

    // 0x181122e66: imul rax, rdx
    rax = v12632;

    // 0x181122e6a: add rsi, rax
    rsi = v12636;

    // 0x181122e6d: mov r8, rsi
    r8 = v12640;

    // 0x181122e73: mov r9, qword ptr [rbp - 0x28]
    r9 = v11136;

    // 0x181122e7b: add rax, r8
    rax = v12636;

    // 0x181122e84: mov rax, r9
    rax = v12658;

    // 0x181122e90: sub r10, r8
    r10 = v12702;

    // 0x181122e9d: sub rdi, r10
    rdi = v12672;

    // 0x181122eac: add rax, rsi
    rax = v12640;

    // 0x181122eaf: add rax, rdi
    rax = v12765;

    // 0x181122ebc: mov r14, r15
    r14 = v12418;

    // 0x181122ebf: xor r15, rbx
    r15 = v12781;

    // 0x181122ec6: mov rcx, r15
    rcx = v12792;

    // 0x181122ecd: mov r11, r15
    r11 = v12792;

    // 0x181122ef5: mov r15, r14
    r15 = v12783;

    // 0x181122ef8: xor r15, rbx
    r15 = v12842;

    // 0x181122eff: mov rcx, r15
    rcx = v12853;

    // 0x181122f06: mov rax, r15
    rax = v12853;

    // 0x181122f24: mov r15, r14
    r15 = v12783;

    // 0x181122f27: xor r15, rbx
    r15 = v12900;

    // 0x181122f2e: mov rcx, r15
    rcx = v12911;

    // 0x181122f35: mov r13, r15
    r13 = v12911;

    // 0x181122f63: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10412;

    // 0x181122f76: imul r9, rbx
    r9 = v12823;

    // 0x181122f8a: mov r15, r14
    r15 = v12783;

    // 0x181122f94: xor r15, r11
    r15 = v13013;

    // 0x181122f9b: mov rcx, r15
    rcx = v13035;

    // 0x181122fa2: mov r13, r15
    r13 = v13035;

    // 0x181122fd5: mov r13, r11
    r13 = v13105;

    // 0x181122fe2: xor r14, r11
    r14 = v13114;

    // 0x181122fe9: mov rcx, r14
    rcx = v13123;

    // 0x181122ff0: mov r15, r14
    r15 = v13123;

    // 0x18112300b: mov rax, r15
    rax = v13163;

    // 0x181123011: sub rax, r8
    rax = v13183;

    // 0x181123014: sub rax, r10
    rax = v13191;

    // 0x181123017: sub rax, rdi
    rax = v13199;

    // 0x18112302a: add rsi, qword ptr [rbp - 0xb0]
    rsi = t245;

    // 0x181123031: add rsi, qword ptr [rbp - 0x38]
    rsi = v13233;

    // 0x181123035: add rsi, rdi
    rsi = v13241;

    // 0x181123038: add rsi, r9
    rsi = t246;

    // 0x181123045: add rax, rsi
    rax = t247;

    // 0x18112304c: mov r14, r13
    r14 = v13112;

    // 0x181123056: add rax, rcx
    rax = v13267;

    // 0x181123067: mov r8, qword ptr [rbp - 0x58]
    r8 = v10355;

    // 0x18112306b: imul rsi, r8
    rsi = t248;

    // 0x18112306f: mov r13, qword ptr [rbp - 0x40]
    r13 = v12105;

    // 0x181123073: mov rdx, r13
    rdx = v13319;

    // 0x181123096: add rdx, rsi
    rdx = v13315;

    // 0x1811230a3: imul rsi, r8
    rsi = t249;

    // 0x1811230a7: add rsi, rcx
    rsi = v13349;

    // 0x1811230af: add rdx, rsi
    rdx = v13339;

    // 0x1811230b2: sub rcx, rsi
    rcx = v13329;

    // 0x1811230c6: imul rsi, r8
    rsi = t250;

    // 0x1811230ca: imul r8, rax
    r8 = t251;

    // 0x1811230ce: add rsi, rcx
    rsi = v13394;

    // 0x1811230d1: mov rax, rsi
    rax = v13402;

    // 0x1811230d4: imul rax, qword ptr [rbp - 0x30]
    rax = v13410;

    // 0x1811230d9: sub rcx, rax
    rcx = t252;

    // 0x1811230dc: add r8, rcx
    r8 = t253;

    // 0x1811230e4: add rax, rcx
    rax = v13412;

    // 0x1811230e7: sub r8, rcx
    r8 = v13424;

    // 0x1811230ea: add rdx, rax
    rdx = t254;

    // 0x1811230ed: sub rsi, rax
    rsi = t255;

    // 0x1811230f0: mov rax, r8
    rax = v13444;

    // 0x1811230f8: add rdx, rax
    rdx = v13452;

    // 0x1811230fb: sub rsi, rax
    rsi = v13460;

    // 0x1811230fe: or r14, qword ptr [rbp - 0x88]
    r14 = v12987;

    // 0x18112310c: mov rax, r14
    rax = v13490;

    // 0x18112310f: or rax, qword ptr [rbp - 0x20]
    rax = v13508;

    // 0x181123117: imul rsi, rax
    rsi = v13482;

    // 0x18112311b: mov r9, rsi
    r9 = v13528;

    // 0x181123128: mov r8, qword ptr [rbp - 0x50]
    r8 = v10631;

    // 0x18112312c: mov rdi, r8
    rdi = v13536;

    // 0x18112312f: xor rdi, rsi
    rdi = v13534;

    // 0x181123136: mov rcx, rdi
    rcx = v13547;

    // 0x18112313d: mov rax, rdi
    rax = v13547;

    // 0x181123144: shr rax, cl
    rax = v13562;

    // 0x181123147: add r9, rdx
    r9 = t256;

    // 0x18112315f: mov rdi, r8
    rdi = v13536;

    // 0x181123162: xor rdi, rsi
    rdi = v13606;

    // 0x181123169: mov rcx, rdi
    rcx = v13617;

    // 0x181123170: mov r11, rdi
    r11 = v13617;

    // 0x18112319e: mov rax, rdi
    rax = v13675;

    // 0x1811231a1: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10618;

    // 0x1811231a8: and rax, rbx
    rax = t257;

    // 0x1811231ab: add rax, rax
    rax = t258;

    // 0x1811231ae: lea rsi, [rdi + rbx]
    rsi = t259;

    // 0x1811231b2: mov r10, rsi
    r10 = v13702;

    // 0x1811231b5: sub rsi, rax
    rsi = t260;

    // 0x1811231b8: mov r9, rbx
    r9 = v13685;

    // 0x1811231bb: shr r9, 0x22
    r9 = t261;

    // 0x1811231bf: mov r15, rdi
    r15 = v13675;

    // 0x1811231c2: mov rcx, rdi
    rcx = v13675;

    // 0x1811231c9: and r9d, edi
    r9 = t262;

    // 0x1811231cc: mov rdi, r13
    rdi = v13319;

    // 0x1811231cf: mov r12, qword ptr [rbp - 0x60]
    r12 = v10514;

    // 0x1811231f3: add rdi, r12
    rdi = v13744;

    // 0x181123200: imul rax, r12
    rax = t263;

    // 0x181123204: add rax, r8
    rax = v13772;

    // 0x18112320c: add rdi, rax
    rdi = v13762;

    // 0x18112321c: and r10, r13
    r10 = t264;

    // 0x18112321f: mov rdx, rbx
    rdx = v13685;

    // 0x181123222: shr rdx, 0x23
    rdx = t265;

    // 0x18112322d: adc ecx, edx
    rcx = t266;

    // 0x18112322f: and rsi, r13
    rsi = t267;

    // 0x181123232: mov r15, r13
    r15 = v13796;

    // 0x181123238: sbb ecx, r9d
    rcx = t268;

    // 0x18112323b: sub r8, rax
    r8 = v13752;

    // 0x18112323e: shl rcx, 0x23
    rcx = t269;

    // 0x181123242: add rcx, rsi
    rcx = t270;

    // 0x181123245: mov r9, r8
    r9 = v13871;

    // 0x181123248: sub r9, r12
    r9 = t271;

    // 0x18112324b: imul r12, r14
    r12 = t272;

    // 0x18112324f: add rcx, r9
    rcx = t273;

    // 0x181123252: mov rax, rcx
    rax = v13908;

    // 0x181123255: imul rax, qword ptr [rbp - 0x30]
    rax = v13916;

    // 0x18112325a: sub r8, rax
    r8 = t274;

    // 0x18112325d: add r12, r8
    r12 = t275;

    // 0x181123265: lea rdx, [rax + r8]
    rdx = v13918;

    // 0x181123269: add rdi, rdx
    rdi = t276;

    // 0x18112326c: sub rcx, rdx
    rcx = t277;

    // 0x181123279: mov r14, qword ptr [rbp - 0x80]
    r14 = v10370;

    // 0x18112328d: xor rsi, rbx
    rsi = t278;

    // 0x181123290: add rsi, r9
    rsi = t279;

    // 0x181123293: sub rsi, rax
    rsi = t280;

    // 0x181123296: mov rax, r12
    rax = v13930;

    // 0x181123299: sub rax, r8
    rax = v14004;

    // 0x18112329c: sub rsi, r8
    rsi = v13996;

    // 0x1811232a4: add rdi, rax
    rdi = v13944;

    // 0x1811232a7: sub rcx, rax
    rcx = v13952;

    // 0x1811232aa: sub rsi, rax
    rsi = v14014;

    // 0x1811232b2: add rdi, rcx
    rdi = v14026;

    // 0x1811232b5: sub rsi, rcx
    rsi = v14042;

    // 0x1811232b8: mov r13, qword ptr [rbp - 0xc0]
    r13 = v13490;

    // 0x1811232bf: imul rsi, r13
    rsi = v14062;

    // 0x1811232c3: add rsi, rdi
    rsi = t281;

    // 0x1811232e4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10481;

    // 0x1811232eb: mov r10, rdx
    r10 = v14114;

    // 0x1811232f5: mov rbx, rdx
    rbx = v14114;

    // 0x181123305: mov r8, qword ptr [rbp - 0x68]
    r8 = v10527;

    // 0x181123309: imul rdi, r8
    rdi = t282;

    // 0x18112330d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v11750;

    // 0x181123314: sub r8, r12
    r8 = t283;

    // 0x181123317: mov r15, qword ptr [rbp - 0x40]
    r15 = v12105;

    // 0x18112331b: mov r9, r15
    r9 = v14154;

    // 0x181123322: lea rdx, [r12 + r9]
    rdx = v14144;

    // 0x181123326: sub rdi, rdx
    rdi = t284;

    // 0x18112332e: mov r11, rbx
    r11 = v14127;

    // 0x181123343: add rcx, rax
    rcx = v14129;

    // 0x181123346: add r9, rdi
    r9 = v14172;

    // 0x181123349: mov rax, rbx
    rax = v14127;

    // 0x18112334c: sub rax, r9
    rax = v14231;

    // 0x181123352: mov r10, r9
    r10 = v14241;

    // 0x18112335b: mov r10, rcx
    r10 = v14259;

    // 0x18112335e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11516;

    // 0x181123362: imul r10, rsi
    r10 = v14267;

    // 0x181123369: mov r11, r9
    r11 = v14275;

    // 0x18112336c: add r9, r8
    r9 = t285;

    // 0x18112337c: mov rbx, r14
    rbx = v13962;

    // 0x181123385: mov r14, qword ptr [rbp - 0x28]
    r14 = v11136;

    // 0x18112338d: sub r9, r11
    r9 = v14285;

    // 0x181123393: lea r8, [r10 + r11]
    r8 = v14271;

    // 0x181123397: sub rax, r11
    rax = v14334;

    // 0x18112339a: mov r12, qword ptr [rbp - 0x48]
    r12 = v12684;

    // 0x1811233a5: sub rcx, r9
    rcx = v14358;

    // 0x1811233ad: sub rax, r9
    rax = v14344;

    // 0x1811233b0: sub rax, rcx
    rax = v14378;

    // 0x1811233c4: add rdi, rdx
    rdi = v14162;

    // 0x1811233ca: add rdi, r9
    rdi = v14416;

    // 0x1811233cd: add rdi, rcx
    rdi = v14424;

    // 0x1811233d0: add rdi, r10
    rdi = v14432;

    // 0x1811233e1: mov r9, qword ptr [rbp - 0x108]
    r9 = v10540;

    // 0x1811233ec: mov rcx, r15
    rcx = v14154;

    // 0x18112340f: add rcx, r8
    rcx = v14463;

    // 0x181123420: add r8, rdx
    r8 = v14475;

    // 0x181123423: mov r10, qword ptr [rbp - 0x10]
    r10 = v12477;

    // 0x18112342b: add rcx, r8
    rcx = v14509;

    // 0x18112342e: sub rdx, r8
    rdx = v14475;

    // 0x181123443: add r13, rdx
    r13 = v14521;

    // 0x181123446: mov rax, r13
    rax = v14539;

    // 0x18112344d: sub rdx, rax
    rdx = v14521;

    // 0x181123450: add r9, rdx
    r9 = v14553;

    // 0x181123457: add rax, rdx
    rax = v14569;

    // 0x18112345a: sub r9, rdx
    r9 = v14561;

    // 0x18112345d: add rcx, rax
    rcx = v14573;

    // 0x181123460: sub r13, rax
    r13 = v14539;

    // 0x181123463: mov rax, r9
    rax = v14581;

    // 0x18112346a: add rcx, rax
    rcx = v14607;

    // 0x18112346d: sub r13, rax
    r13 = v14597;

    // 0x181123470: mov r11, qword ptr [rbp - 0x18]
    r11 = v13510;

    // 0x181123478: add r13, rcx
    r13 = v14611;

    // 0x18112347b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12043;

    // 0x181123495: mov rcx, rsi
    rcx = v14269;

    // 0x181123498: mov rdi, rsi
    rdi = v14269;

    // 0x18112349b: or rcx, r10
    rcx = v14666;

    // 0x1811234a0: mov r9, r14
    r9 = v14320;

    // 0x1811234c6: imul rax, r8
    rax = v14727;

    // 0x1811234d7: imul rdx, qword ptr [rbp - 0x70]
    rdx = v10553;

    // 0x1811234ea: mov r10, qword ptr [rbp - 0x110]
    r10 = v10566;

    // 0x1811234f1: imul rax, r10
    rax = t286;

    // 0x1811234f5: mov rdx, r15
    rdx = v14154;

    // 0x181123518: add rdx, rax
    rdx = v14762;

    // 0x181123525: imul r14, r10
    r14 = t287;

    // 0x181123529: imul r10, rsi
    r10 = t288;

    // 0x18112352d: add r14, r8
    r14 = v14794;

    // 0x181123530: imul rcx, r14
    rcx = v14802;

    // 0x181123534: sub r8, rcx
    r8 = t289;

    // 0x181123537: add r10, r8
    r10 = t290;

    // 0x18112353e: add rcx, r8
    rcx = v14810;

    // 0x181123541: sub r10, r8
    r10 = v14822;

    // 0x181123544: add rdx, rcx
    rdx = t291;

    // 0x181123547: sub r14, rcx
    r14 = t292;

    // 0x18112354a: mov rax, r10
    rax = v14842;

    // 0x181123551: add rdx, rax
    rdx = v14850;

    // 0x181123554: sub r14, rax
    r14 = v14858;

    // 0x181123557: imul r14, r11
    r14 = v14880;

    // 0x18112355b: add r14, rdx
    r14 = t293;

    // 0x181123575: mov r10, qword ptr [rbp - 0x78]
    r10 = v10579;

    // 0x181123579: imul rcx, r10
    rcx = t294;

    // 0x18112357d: sub rcx, rdx
    rcx = t295;

    // 0x18112358a: add rcx, rax
    rcx = t296;

    // 0x18112358d: mov r8, r15
    r8 = v14154;

    // 0x181123590: mov r11, r15
    r11 = v14154;

    // 0x1811235a1: imul r15, r10
    r15 = t297;

    // 0x1811235a5: sub r15, r8
    r15 = v14945;

    // 0x1811235a8: sub r15, rdx
    r15 = t298;

    // 0x1811235ab: add r15, rax
    r15 = t299;

    // 0x1811235ae: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12477;

    // 0x1811235ba: sub r10, r9
    r10 = v14911;

    // 0x1811235bd: sub r10, rdx
    r10 = t300;

    // 0x1811235c0: add r10, rax
    r10 = t301;

    // 0x1811235c3: add r8, rdx
    r8 = v14902;

    // 0x1811235c6: add r8, r15
    r8 = v15005;

    // 0x1811235c9: mov rdx, r10
    rdx = v14997;

    // 0x1811235cc: mov rax, r10
    rax = v14997;

    // 0x1811235cf: mov rsi, rdi
    rsi = v14668;

    // 0x1811235d2: imul rax, rdi
    rax = v15023;

    // 0x1811235d6: add r9, rax
    r9 = v15027;

    // 0x1811235d9: sub rdx, rax
    rdx = t302;

    // 0x1811235dc: add r8, rax
    r8 = t303;

    // 0x1811235df: sub rcx, r9
    rcx = t304;

    // 0x1811235e2: neg r9
    r9 = t305;

    // 0x1811235e5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11136;

    // 0x1811235ed: sub rcx, r9
    rcx = v15055;

    // 0x1811235f0: sub rdx, r9
    rdx = v15039;

    // 0x1811235f3: add r8, r9
    r8 = v15047;

    // 0x1811235fa: sub rdx, rcx
    rdx = v15085;

    // 0x1811235fd: add r8, rcx
    r8 = v15093;

    // 0x18112360a: add rax, r8
    rax = t306;

    // 0x18112360d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v15105;

    // 0x181123612: add rax, rdx
    rax = t307;

    // 0x181123619: mov r9, r11
    r9 = v14937;

    // 0x18112361c: mov r10, qword ptr [rbp - 0x100]
    r10 = v11499;

    // 0x181123635: mov r11, r8
    r11 = v15164;

    // 0x18112363b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10592;

    // 0x181123642: lea rcx, [r11 + rdx]
    rcx = t308;

    // 0x18112364a: sub r8, rbx
    r8 = v15164;

    // 0x181123651: sub rcx, rbx
    rcx = v15180;

    // 0x181123654: sub rcx, r8
    rcx = v15198;

    // 0x181123668: imul r15, rdx
    r15 = t309;

    // 0x18112366c: add r15, r11
    r15 = t310;

    // 0x18112366f: add r9, r10
    r9 = v15156;

    // 0x181123672: sub r15, rbx
    r15 = v15231;

    // 0x181123675: add r9, rbx
    r9 = v15239;

    // 0x18112367c: sub r15, rdi
    r15 = v15247;

    // 0x18112367f: sub r15, r8
    r15 = v15267;

    // 0x181123682: add r9, r8
    r9 = v15255;

    // 0x181123685: sub rcx, rdi
    rcx = v15206;

    // 0x181123688: add r9, rdi
    r9 = v15283;

    // 0x18112368f: sub rcx, r15
    rcx = v15291;

    // 0x181123692: add r9, r15
    r9 = v15299;

    // 0x181123695: imul rcx, qword ptr [rbp - 0x18]
    rcx = v15311;

    // 0x18112369a: add r9, rcx
    r9 = t311;

    // 0x1811236a7: mov r10, qword ptr [rbp - 0xd0]
    r10 = v12783;

    // 0x1811236ae: mov r8, r10
    r8 = v15341;

    // 0x1811236b1: xor r8, rdx
    r8 = v15339;

    // 0x1811236b8: mov rcx, r8
    rcx = v15352;

    // 0x1811236bf: mov r15, r8
    r15 = v15352;

    // 0x1811236d6: mov r8, r10
    r8 = v15341;

    // 0x1811236d9: xor r8, r11
    r8 = v15388;

    // 0x1811236e0: mov rcx, r8
    rcx = v15399;

    // 0x1811236e7: mov rax, r8
    rax = v15399;

    // 0x181123709: mov r11, r10
    r11 = v15341;

    // 0x18112370c: xor r11, rdx
    r11 = v15450;

    // 0x181123713: mov rcx, r11
    rcx = v15461;

    // 0x18112371a: mov r8, r11
    r8 = v15461;

    // 0x181123755: mov r8, r10
    r8 = v15341;

    // 0x181123758: xor r8, rdx
    r8 = v15533;

    // 0x18112375f: mov rcx, r8
    rcx = v15544;

    // 0x181123766: mov r15, r8
    r15 = v15544;

    // 0x181123787: mov r15, qword ptr [rbp - 0x80]
    r15 = v10370;

    // 0x1811237a4: mov rax, qword ptr [rbp - 0x38]
    rax = v13292;

    // 0x1811237a8: mov r11, qword ptr [rbp - 0x98]
    r11 = v9883;

    // 0x1811237b2: mov rax, qword ptr [rbp - 0x58]
    rax = v13576;

    // 0x1811237ba: mov rax, qword ptr [rbp - 0x60]
    rax = v14076;

    // 0x1811237c2: mov rax, qword ptr [rbp - 0x68]
    rax = v14440;

    // 0x1811237d4: mov rax, qword ptr [rbp - 0x70]
    rax = v14743;

    // 0x1811237e6: mov rax, qword ptr [rbp - 0x78]
    rax = v15135;

    // 0x1811237f8: setne al
    rax = t312;

    // 0x1811237fb: mov r9, r10
    r9 = v15341;

    // 0x181123829: mov rsi, r15
    rsi = v15600;

    // 0x18112383a: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13112;

    // 0x181123841: or rsi, r14
    rsi = v15849;

    // 0x181123844: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10644;

    // 0x18112384b: sub rdi, r10
    rdi = v15858;

    // 0x181123852: add rdi, r10
    rdi = v15341;

    // 0x18112388a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10605;

    // 0x181123891: sub rcx, rax
    rcx = v15980;

    // 0x181123898: add rcx, rax
    rcx = v15972;

    // 0x1811238ac: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12105;

    // 0x1811238b4: mov r15, qword ptr [rbp - 0x150]
    r15 = v10657;

    // 0x1811238db: add r9, r8
    r9 = v16035;

    // 0x1811238de: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12477;

    // 0x1811238f4: sub r8, r9
    r8 = v16035;

    // 0x1811238f7: add rdi, r8
    rdi = v16059;

    // 0x1811238fa: mov r10, rdi
    r10 = v16067;

    // 0x1811238fd: mov r11, qword ptr [rbp - 0x30]
    r11 = v11516;

    // 0x18112390f: add rsi, rax
    rsi = v16083;

    // 0x181123916: sub rax, rsi
    rax = v16017;

    // 0x181123923: lea r12, [rax + rdx]
    r12 = v16105;

    // 0x181123927: imul r12, r11
    r12 = v16107;

    // 0x181123932: or r11, qword ptr [rbp - 0x118]
    r11 = v16113;

    // 0x181123940: or r11, qword ptr [rbp - 0x128]
    r11 = v16127;

    // 0x181123947: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11136;

    // 0x18112394b: or r11, rcx
    r11 = v16134;

    // 0x18112394e: or r11, r14
    r11 = v16143;

    // 0x18112395b: imul r14, r11
    r14 = v16157;

    // 0x181123971: mov r13, qword ptr [rbp - 0x98]
    r13 = v9883;

    // 0x18112397f: mov r11, qword ptr [rbp - 0x90]
    r11 = v15872;

    // 0x1811239a9: add rbx, r11
    rbx = v16205;

    // 0x1811239ac: add rbx, r9
    rbx = v16049;

    // 0x1811239af: mov r9, r15
    r9 = v16021;

    // 0x1811239b6: sub r8, r10
    r8 = v16059;

    // 0x1811239b9: add r9, r8
    r9 = v16237;

    // 0x1811239bc: mov r14, rcx
    r14 = v16141;

    // 0x1811239c3: add r10, r8
    r10 = v16255;

    // 0x1811239c6: sub r9, r8
    r9 = v16245;

    // 0x1811239c9: add rbx, r10
    rbx = v16259;

    // 0x1811239cc: sub rdi, r10
    rdi = v16067;

    // 0x1811239cf: mov r11, qword ptr [rbp - 0x48]
    r11 = v12684;

    // 0x1811239d7: add rbx, r9
    rbx = v16293;

    // 0x1811239da: sub rdi, r9
    rdi = v16283;

    // 0x1811239e2: add rdi, rbx
    rdi = v16297;

    // 0x1811239fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12105;

    // 0x181123a01: mov r8, rcx
    r8 = v16346;

    // 0x181123a08: mov r10, qword ptr [rbp - 0x120]
    r10 = v12506;

    // 0x181123a0f: sub r10, r8
    r10 = v16354;

    // 0x181123a24: add r9, r8
    r9 = v16350;

    // 0x181123a27: mov r8, r9
    r8 = v16378;

    // 0x181123a31: sub rdi, r9
    rdi = v16338;

    // 0x181123a34: sub rdi, r8
    rdi = v16400;

    // 0x181123a3b: mov r10, qword ptr [rbp - 0xf8]
    r10 = v13163;

    // 0x181123a42: sub r10, r9
    r10 = v16420;

    // 0x181123a45: sub r10, r8
    r10 = v16422;

    // 0x181123a48: sub r10, rdi
    r10 = v16430;

    // 0x181123a4b: mov rbx, r10
    rbx = v16438;

    // 0x181123a5b: add r9, qword ptr [rbp - 0xb0]
    r9 = v10340;

    // 0x181123a62: add r9, r8
    r9 = v16458;

    // 0x181123a65: add r9, rdi
    r9 = v16466;

    // 0x181123a72: add rdi, r9
    rdi = t313;

    // 0x181123a75: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v13112;

    // 0x181123a80: add rdi, r10
    rdi = v16484;

    // 0x181123a8d: mov r8, rax
    r8 = v16517;

    // 0x181123a94: mov rdi, rcx
    rdi = v16346;

    // 0x181123aa5: sub rax, r8
    rax = v16517;

    // 0x181123aaf: sub rax, r9
    rax = v16539;

    // 0x181123aba: sub rax, rdx
    rax = v16559;

    // 0x181123aca: imul r10, qword ptr [rbp - 0x88]
    r10 = v16589;

    // 0x181123ae6: add rdi, qword ptr [rbp - 0xa8]
    rdi = v10481;

    // 0x181123aed: add rdi, rsi
    rdi = v16623;

    // 0x181123af3: add rdi, r8
    rdi = v16639;

    // 0x181123af6: add rdi, r9
    rdi = v16647;

    // 0x181123af9: add rdi, rdx
    rdi = v16655;

    // 0x181123aff: add rdi, r11
    rdi = v16671;

    // 0x181123b0f: add rax, qword ptr [rbp - 0x38]
    rax = t314;

    // 0x181123b13: mov r12, r13
    r12 = v16177;

    // 0x181123b1d: pop rbp
    rbp = v10313;

    // 0x1803e44aa: mov rsp, r12
    rsp = v16705;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15651;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15664;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15677;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14633;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15701;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14892;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15725;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15331;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15994;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9961;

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
    rax = v16173;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16190;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v16317;

    // 0x1801987f6: mov rdi, rcx
    rdi = v16747;

    // 0x180198803: mov r8, rcx
    r8 = v16747;

    // 0x180198806: imul r8, rax
    r8 = t315;

    // 0x18019880a: mov r14, r8
    r14 = v16885;

    // 0x18019880d: shr r14, 0x20
    r14 = t316;

    // 0x180198811: mov rcx, r8
    rcx = v16885;

    // 0x180198814: shr rcx, 0x3c
    rcx = t317;

    // 0x180198818: shr r14, cl
    r14 = t318;

    // 0x18019881b: mov rsi, rdx
    rsi = v16749;

    // 0x18019881e: xor r14, r8
    r14 = t319;

    // 0x180198821: imul r14, rax
    r14 = t320;

    // 0x180198825: xor r14, rdi
    r14 = t321;

    // 0x180198832: imul rax, r14
    rax = t322;

    // 0x18019883d: neg rax
    rax = t323;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t324;

    // 0x180198859: neg rax
    rax = t325;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t326;

    // 0x180198875: neg rax
    rax = t327;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t328;

    // 0x180198894: xor r8, rdi
    r8 = t329;

    // 0x180198897: xor r8, rax
    r8 = t330;

    // 0x1801988a4: imul rax, r14
    rax = t331;

    // 0x1801988af: sub r9, rax
    r9 = t332;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee7f = t340;
    *(uint8_t*)0x7fff001fee7e = t341;
    *(uint8_t*)0x7fff001fee7d = t342;
    *(uint8_t*)0x7fff001fee7c = t343;
    *(uint8_t*)0x7fff001fee7b = t344;
    *(uint8_t*)0x7fff001fee7a = t345;
    *(uint8_t*)0x7fff001fee79 = t346;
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
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001feebf = t354;
    *(uint8_t*)0x7fff001feebe = t355;
    *(uint8_t*)0x7fff001feebd = t356;
    *(uint8_t*)0x7fff001feebc = t357;
    *(uint8_t*)0x7fff001feebb = t358;
    *(uint8_t*)0x7fff001feeba = t359;
    *(uint8_t*)0x7fff001feeb9 = t360;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t361;
    *(uint8_t*)0x7fff001feec6 = t362;
    *(uint8_t*)0x7fff001feec5 = t363;
    *(uint8_t*)0x7fff001feec4 = t364;
    *(uint8_t*)0x7fff001feec3 = t365;
    *(uint8_t*)0x7fff001feec2 = t366;
    *(uint8_t*)0x7fff001feec1 = t367;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t368;
    *(uint8_t*)0x7fff001feee6 = t369;
    *(uint8_t*)0x7fff001feee5 = t370;
    *(uint8_t*)0x7fff001feee4 = t371;
    *(uint8_t*)0x7fff001feee3 = t372;
    *(uint8_t*)0x7fff001feee2 = t373;
    *(uint8_t*)0x7fff001feee1 = t374;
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
    *(uint8_t*)0x7fff001feeff = t375;
    *(uint8_t*)0x7fff001feefe = t376;
    *(uint8_t*)0x7fff001feefd = t377;
    *(uint8_t*)0x7fff001feefc = t378;
    *(uint8_t*)0x7fff001feefb = t379;
    *(uint8_t*)0x7fff001feefa = t380;
    *(uint8_t*)0x7fff001feef9 = t381;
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
    *(uint8_t*)0x7fff001fef0f = t382;
    *(uint8_t*)0x7fff001fef0e = t383;
    *(uint8_t*)0x7fff001fef0d = t384;
    *(uint8_t*)0x7fff001fef0c = t385;
    *(uint8_t*)0x7fff001fef0b = t386;
    *(uint8_t*)0x7fff001fef0a = t387;
    *(uint8_t*)0x7fff001fef09 = t388;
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
    *(uint8_t*)0x7fff001fef37 = t389;
    *(uint8_t*)0x7fff001fef36 = t390;
    *(uint8_t*)0x7fff001fef35 = t391;
    *(uint8_t*)0x7fff001fef34 = t392;
    *(uint8_t*)0x7fff001fef33 = t393;
    *(uint8_t*)0x7fff001fef32 = t394;
    *(uint8_t*)0x7fff001fef31 = t395;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef7f = t403;
    *(uint8_t*)0x7fff001fef7e = t404;
    *(uint8_t*)0x7fff001fef7d = t405;
    *(uint8_t*)0x7fff001fef7c = t406;
    *(uint8_t*)0x7fff001fef7b = t407;
    *(uint8_t*)0x7fff001fef7a = t408;
    *(uint8_t*)0x7fff001fef79 = t409;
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
    *(uint8_t*)0x7fff001fefbf = t410;
    *(uint8_t*)0x7fff001fefbe = t411;
    *(uint8_t*)0x7fff001fefbd = t412;
    *(uint8_t*)0x7fff001fefbc = t413;
    *(uint8_t*)0x7fff001fefbb = t414;
    *(uint8_t*)0x7fff001fefba = t415;
    *(uint8_t*)0x7fff001fefb9 = t416;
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

    // 0x1803bc7a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801ac594: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801ac5a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057b9e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18057b9f8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x18057ba04: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x18057ba10: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t424;
    *(uint8_t*)0x7fff001fed56 = t425;
    *(uint8_t*)0x7fff001fed55 = t426;
    *(uint8_t*)0x7fff001fed54 = t427;
    *(uint8_t*)0x7fff001fed53 = t428;
    *(uint8_t*)0x7fff001fed52 = t429;
    *(uint8_t*)0x7fff001fed51 = t430;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x18057ba1c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x18057ba49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1468237d1ec56586;

    // 0x18057ba4c: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x18057ba54: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x18057ba77: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t431;
    *(uint8_t*)0x7fff001fed16 = t432;
    *(uint8_t*)0x7fff001fed15 = t433;
    *(uint8_t*)0x7fff001fed14 = t434;
    *(uint8_t*)0x7fff001fed13 = t435;
    *(uint8_t*)0x7fff001fed12 = t436;
    *(uint8_t*)0x7fff001fed11 = t437;
    *(uint64_t*)0x7fff001fed10 = v2928;

    // 0x18057ba90: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t438;
    *(uint8_t*)0x7fff001fed0e = t439;
    *(uint8_t*)0x7fff001fed0d = t440;
    *(uint8_t*)0x7fff001fed0c = t441;
    *(uint8_t*)0x7fff001fed0b = t442;
    *(uint8_t*)0x7fff001fed0a = t443;
    *(uint8_t*)0x7fff001fed09 = t444;
    *(uint64_t*)0x7fff001fed08 = v2961;

    // 0x18057ba9f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v2974;

    // 0x18057baae: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t445;
    *(uint8_t*)0x7fff001fed06 = t446;
    *(uint8_t*)0x7fff001fed05 = t447;
    *(uint8_t*)0x7fff001fed04 = t448;
    *(uint8_t*)0x7fff001fed03 = t449;
    *(uint8_t*)0x7fff001fed02 = t450;
    *(uint8_t*)0x7fff001fed01 = t451;
    *(uint64_t*)0x7fff001fed00 = v2987;

    // 0x18057babd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t452;
    *(uint8_t*)0x7fff001fecf6 = t453;
    *(uint8_t*)0x7fff001fecf5 = t454;
    *(uint8_t*)0x7fff001fecf4 = t455;
    *(uint8_t*)0x7fff001fecf3 = t456;
    *(uint8_t*)0x7fff001fecf2 = t457;
    *(uint8_t*)0x7fff001fecf1 = t458;
    *(uint64_t*)0x7fff001fecf0 = v3000;

    // 0x18057bacc: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t459;
    *(uint8_t*)0x7fff001fed5e = t460;
    *(uint8_t*)0x7fff001fed5d = t461;
    *(uint8_t*)0x7fff001fed5c = t462;
    *(uint8_t*)0x7fff001fed5b = t463;
    *(uint8_t*)0x7fff001fed5a = t464;
    *(uint8_t*)0x7fff001fed59 = t465;
    *(uint64_t*)0x7fff001fed58 = v3013;

    // 0x18057badb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3026;

    // 0x18057baea: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3039;

    // 0x18057bbed: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v3317;

    // 0x18057bc08: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x18057bc0f: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3357;

    // 0x18057bc34: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3401;

    // 0x18057bc45: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3423;

    // 0x18057bc62: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3056;

    // 0x18057bc71: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bc7b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18057bc84: cmp edx, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x18057bc8d: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bc9e: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3590;

    // 0x18057bca2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bcd1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3703;

    // 0x18057bcfa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfdefbfb738f8b476;

    // 0x18057bd00: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3775;

    // 0x18057bd1f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3801;

    // 0x18057bd45: mov eax, esi
    *(bytes<0>*)<sym> = t473;

    // 0x18057bd47: shr eax, 0x14
    *(bytes<0>*)<sym> = t474;

    // 0x18057bd4f: mov ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x18057bd51: and ecx, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x18057bd53: lea edx, [rsi + 0xf8001]
    *(bytes<0>*)<sym> = t476;

    // 0x18057bd59: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x18057bd5b: cmp edx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x18057bd61: dec eax
    *(bytes<0>*)<sym> = t479;

    // 0x18057bd63: shr eax, 0xb
    *(bytes<0>*)<sym> = t480;

    // 0x18057bd66: and eax, 1
    *(bytes<0>*)<sym> = t481;

    // 0x18057bd69: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t482;
    *(uint8_t*)0x7fff001fed8e = t483;
    *(uint8_t*)0x7fff001fed8d = t484;
    *(uint8_t*)0x7fff001fed8c = t485;
    *(uint8_t*)0x7fff001fed8b = t486;
    *(uint8_t*)0x7fff001fed8a = t487;
    *(uint8_t*)0x7fff001fed89 = t488;
    *(uint64_t*)0x7fff001fed88 = v3840;

    // 0x18057bd70: mov r14d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x18057bd73: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t489;

    // 0x18057bd83: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18057bd8a: mov r12d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x18057be7e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x18057be9d: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4286;

    // 0x18057beb3: movzx eax, cl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x18057beb6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t492;
    *(uint8_t*)0x7fff001fedfe = t493;
    *(uint8_t*)0x7fff001fedfd = t494;
    *(uint8_t*)0x7fff001fedfc = t495;
    *(uint8_t*)0x7fff001fedfb = t496;
    *(uint8_t*)0x7fff001fedfa = t497;
    *(uint8_t*)0x7fff001fedf9 = t498;
    *(uint64_t*)0x7fff001fedf8 = v4332;

    // 0x18057bec9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4359;

    // 0x18057bee6: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0xed;

    // 0x18057beec: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x18057bf21: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bf27: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bfcc: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bfd2: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057bfda: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c026: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x6b0;

    // 0x18057c02c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x27358;

    // 0x18057c06c: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xd;

    // 0x18057c07c: cmp esi, eax
    *(bytes<0>*)<sym> = 0xa;

    // 0x18057c10f: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfdc70000;

    // 0x18057c115: cmp esi, eax
    *(bytes<0>*)<sym> = 0x742000;

    // 0x18057c11e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xdb0d8;

    // 0x18057c19c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5556;

    // 0x18057c1cc: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18057c1ee: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v5642;

    // 0x18057c1f7: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c218: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c221: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c357: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c362: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c37d: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v6143;

    // 0x18057c384: cmp r8d, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c393: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v6171;

    // 0x18057c3a0: cmp ebx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057c3cf: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6279;

    // 0x18057c3d7: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v6292;

    // 0x18057c464: lea eax, [r9 + r8]
    *(bytes<0>*)<sym> = t499;

    // 0x18057c468: and eax, r14d
    *(bytes<0>*)<sym> = t500;

    // 0x18057c471: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x18057c47e: mov r9d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x18057c481: shr r9d, 0x1a
    *(bytes<0>*)<sym> = t502;

    // 0x18057c487: cmp edx, eax
    *(bytes<0>*)<sym> = t503;

    // 0x18057c48c: add r9d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x18057c48f: add esi, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x18057c492: and r14d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x18057c4a5: cmp ebx, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x18057c4af: test r9d, r9d
    *(bytes<0>*)<sym> = v6525;

    // 0x18057c4b6: and r10d, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x18057c4b9: or r10d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x18057c4eb: lea eax, [r8*8]
    *(bytes<0>*)<sym> = t510;

    // 0x18057c4f3: lea edx, [rax - 1]
    *(bytes<0>*)<sym> = t511;

    // 0x18057c4f9: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t512;

    // 0x18057c501: cmp dl, al
    *(bytes<0>*)<sym> = t513;

    // 0x18057c50b: shr edi, cl
    *(bytes<0>*)<sym> = t514;

    // 0x18057c512: lea ecx, [rdi + r12]
    *(bytes<0>*)<sym> = t515;

    // 0x18057c518: lea esi, [rax + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x18057c534: cmp dl, bl
    *(bytes<0>*)<sym> = t517;

    // 0x18057c53c: cmp dl, cl
    *(bytes<0>*)<sym> = t518;

    // 0x18057c550: mov eax, dword ptr [rdi + r15]
    *(bytes<0>*)<sym> = t519;

    // 0x18057c556: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v6434;

    // 0x18057c55d: and ecx, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x18057c560: add ecx, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x18057c562: lea edx, [rax + r12]
    *(bytes<0>*)<sym> = t522;

    // 0x18057c568: sub edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x18057c56f: and esi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x18057c571: shr eax, 0x14
    *(bytes<0>*)<sym> = t525;

    // 0x18057c574: cmp esi, r12d
    *(bytes<0>*)<sym> = t526;

    // 0x18057c57b: and edx, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x18057c582: cmp esi, edx
    *(bytes<0>*)<sym> = t528;

    // 0x18057c588: shl eax, 0x14
    *(bytes<0>*)<sym> = t529;

    // 0x18057c58b: or eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x18057c590: mov dword ptr [rdi + r15], eax
    *(uint8_t*)0x7fff001fedb3 = t531;
    *(uint8_t*)0x7fff001fedb2 = t532;
    *(uint8_t*)0x7fff001fedb1 = t533;
    *(uint32_t*)0x7fff001fedb0 = v6994;

    // 0x18057c5d9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t534;
    *(uint8_t*)0x7fff001fed46 = t535;
    *(uint8_t*)0x7fff001fed45 = t536;
    *(uint8_t*)0x7fff001fed44 = t537;
    *(uint8_t*)0x7fff001fed43 = t531;
    *(uint8_t*)0x7fff001fed42 = t532;
    *(uint8_t*)0x7fff001fed41 = t533;
    *(uint64_t*)0x7fff001fed40 = v7076;

    // 0x18057c5e2: shr ecx, 0x14
    *(bytes<0>*)<sym> = t538;

    // 0x18057c5e5: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = t539;
    *(uint8_t*)0x7fff001fed96 = t540;
    *(uint8_t*)0x7fff001fed95 = t541;
    *(uint8_t*)0x7fff001fed94 = t542;
    *(uint32_t*)0x7fff001fed94 = v7091;

    // 0x18057c5eb: inc eax
    *(bytes<0>*)<sym> = t543;

    // 0x18057c5ed: and eax, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x18057c5ef: cmp eax, 1
    *(bytes<0>*)<sym> = t545;

    // 0x18057c624: shl edi, 0x14
    *(bytes<0>*)<sym> = t546;

    // 0x18057c627: or edi, eax
    *(bytes<0>*)<sym> = t547;

    // 0x18057c629: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t548;
    *(uint8_t*)0x7fff001fede6 = t549;
    *(uint8_t*)0x7fff001fede5 = t550;
    *(uint8_t*)0x7fff001fede4 = t551;
    *(uint8_t*)0x7fff001fede3 = t552;
    *(uint8_t*)0x7fff001fede2 = t553;
    *(uint8_t*)0x7fff001fede1 = t554;
    *(uint64_t*)0x7fff001fede0 = v7191;

    // 0x18057c705: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7442;

    // 0x18057c716: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7463;

    // 0x18057c744: and eax, edx
    *(bytes<0>*)<sym> = t555;

    // 0x18057c749: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t556;
    *(uint8_t*)0x7fff001fedc6 = t557;
    *(uint8_t*)0x7fff001fedc5 = t558;
    *(uint8_t*)0x7fff001fedc4 = t559;
    *(uint8_t*)0x7fff001fedc3 = t560;
    *(uint8_t*)0x7fff001fedc2 = t561;
    *(uint8_t*)0x7fff001fedc1 = t562;
    *(uint64_t*)0x7fff001fedc0 = v7513;

    // 0x18057c857: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7837;

    // 0x18057c895: mov dword ptr [r15 + rsi], ecx
    *(uint8_t*)0x7fff001fedb3 = t552;
    *(uint8_t*)0x7fff001fedb2 = t553;
    *(uint8_t*)0x7fff001fedb1 = t554;
    *(uint32_t*)0x7fff001fedb0 = v7190;

    // 0x18057c8b0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x185a58df75246eb1;

    // 0x18057c8c1: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7957;

    // 0x18057c94a: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v8140;

    // 0x18057c979: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x3ea3f3c;

    // 0x18057c981: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfc15c001;

    // 0x18057c9a8: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x18057c9fc: cmp dword ptr [rbp - 0xa0], r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18057ca08: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18057ca2a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057ca3e: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057cad5: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t570;

    // 0x18057cad8: add edx, 0x8da1ca8f
    *(bytes<0>*)<sym> = t571;

    // 0x18057caef: and edx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x18057cb03: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v8768;

    // 0x18057cb2d: cmp edx, r11d
    *(bytes<0>*)<sym> = t580;

    // 0x18057cb37: shl ecx, 0x14
    *(bytes<0>*)<sym> = t581;

    // 0x18057cb3a: or ecx, edx
    *(bytes<0>*)<sym> = t582;

    // 0x18057cb84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t583;
    *(uint8_t*)0x7fff001fedfe = t584;
    *(uint8_t*)0x7fff001fedfd = t585;
    *(uint8_t*)0x7fff001fedfc = t586;
    *(uint8_t*)0x7fff001fedfb = t587;
    *(uint8_t*)0x7fff001fedfa = t588;
    *(uint8_t*)0x7fff001fedf9 = t589;
    *(uint64_t*)0x7fff001fedf8 = v8967;

    // 0x18057cb8f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t583;
    *(uint8_t*)0x7fff001fee46 = t584;
    *(uint8_t*)0x7fff001fee45 = t585;
    *(uint8_t*)0x7fff001fee44 = t586;
    *(uint8_t*)0x7fff001fee43 = t587;
    *(uint8_t*)0x7fff001fee42 = t588;
    *(uint8_t*)0x7fff001fee41 = t589;
    *(uint64_t*)0x7fff001fee40 = v8967;

    // 0x18057cb93: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t590;
    *(uint8_t*)0x7fff001fee7e = t591;
    *(uint8_t*)0x7fff001fee7d = t592;
    *(uint8_t*)0x7fff001fee7c = t593;
    *(uint8_t*)0x7fff001fee7b = t594;
    *(uint8_t*)0x7fff001fee7a = t595;
    *(uint8_t*)0x7fff001fee79 = t596;
    *(uint64_t*)0x7fff001fee78 = v8947;

    // 0x18057cbea: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v9071;

    // 0x18057cc1f: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t604;
    *(uint8_t*)0x7fff001feebe = t605;
    *(uint8_t*)0x7fff001feebd = t606;
    *(uint8_t*)0x7fff001feebc = t607;
    *(uint8_t*)0x7fff001feebb = t608;
    *(uint8_t*)0x7fff001feeba = t609;
    *(uint8_t*)0x7fff001feeb9 = t610;
    *(uint64_t*)0x7fff001feeb8 = v9166;

    // 0x18057cc36: cmp r13d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057cc50: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18057cd1e: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t611;
    *(uint8_t*)0x7fff001feec6 = t612;
    *(uint8_t*)0x7fff001feec5 = t613;
    *(uint8_t*)0x7fff001feec4 = t614;
    *(uint8_t*)0x7fff001feec3 = t615;
    *(uint8_t*)0x7fff001feec2 = t616;
    *(uint8_t*)0x7fff001feec1 = t617;
    *(uint64_t*)0x7fff001feec0 = v9499;

    // 0x18057cd78: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9605;

    // 0x18057ce28: mov qword ptr [r15 + 0x88], rbx
    *(uint64_t*)0x7fff001feec8 = v9800;

    // 0x18057ce4f: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t618;
    *(uint8_t*)0x7fff001fef0e = t619;
    *(uint8_t*)0x7fff001fef0d = t620;
    *(uint8_t*)0x7fff001fef0c = t621;
    *(uint8_t*)0x7fff001fef0b = t622;
    *(uint8_t*)0x7fff001fef0a = t623;
    *(uint8_t*)0x7fff001fef09 = t624;
    *(uint64_t*)0x7fff001fef08 = v9875;

    // 0x18057ce72: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t625;
    *(uint8_t*)0x7fff001fef36 = t626;
    *(uint8_t*)0x7fff001fef35 = t627;
    *(uint8_t*)0x7fff001fef34 = t628;
    *(uint8_t*)0x7fff001fef33 = t629;
    *(uint8_t*)0x7fff001fef32 = t630;
    *(uint8_t*)0x7fff001fef31 = t631;
    *(uint64_t*)0x7fff001fef30 = v9908;

    // 0x18057ce9f: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t632;
    *(uint8_t*)0x7fff001fef66 = t633;
    *(uint8_t*)0x7fff001fef65 = t634;
    *(uint8_t*)0x7fff001fef64 = t635;
    *(uint8_t*)0x7fff001fef63 = t636;
    *(uint8_t*)0x7fff001fef62 = t637;
    *(uint8_t*)0x7fff001fef61 = t638;
    *(uint64_t*)0x7fff001fef60 = v9961;

    // 0x18057cebd: mov qword ptr [r15 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v10024;

    // 0x18057cee0: mov qword ptr [r15 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v10055;

    // 0x18057cf33: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10122;

    // 0x1811226bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t639;
    *(uint8_t*)0x7fff001fee36 = t640;
    *(uint8_t*)0x7fff001fee35 = t641;
    *(uint8_t*)0x7fff001fee34 = t642;
    *(uint8_t*)0x7fff001fee33 = t643;
    *(uint8_t*)0x7fff001fee32 = t644;
    *(uint8_t*)0x7fff001fee31 = t645;
    *(uint64_t*)0x7fff001fee30 = v10313;

    // 0x1811226ca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t646;
    *(uint8_t*)0x7fff001fed86 = t647;
    *(uint8_t*)0x7fff001fed85 = t648;
    *(uint8_t*)0x7fff001fed84 = t649;
    *(uint8_t*)0x7fff001fed83 = t650;
    *(uint8_t*)0x7fff001fed82 = t651;
    *(uint8_t*)0x7fff001fed81 = t652;
    *(uint64_t*)0x7fff001fed80 = v10340;

    // 0x1811226db: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t653;
    *(uint8_t*)0x7fff001fedde = t654;
    *(uint8_t*)0x7fff001feddd = t655;
    *(uint8_t*)0x7fff001feddc = t656;
    *(uint8_t*)0x7fff001feddb = t657;
    *(uint8_t*)0x7fff001fedda = t658;
    *(uint8_t*)0x7fff001fedd9 = t659;
    *(uint64_t*)0x7fff001fedd8 = v10355;

    // 0x181122706: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x21f0cd43c2b71d6d;

    // 0x181122709: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181122719: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x21f0cd43c2b71d6e;

    // 0x181122723: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10412;

    // 0x18112272e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10368;

    // 0x18112273b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v10440;

    // 0x181122754: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v10481;

    // 0x18112276a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t660;
    *(uint8_t*)0x7fff001fedd6 = t661;
    *(uint8_t*)0x7fff001fedd5 = t662;
    *(uint8_t*)0x7fff001fedd4 = t663;
    *(uint8_t*)0x7fff001fedd3 = t664;
    *(uint8_t*)0x7fff001fedd2 = t665;
    *(uint8_t*)0x7fff001fedd1 = t666;
    *(uint64_t*)0x7fff001fedd0 = v10514;

    // 0x181122776: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v10527;

    // 0x181122782: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10540;

    // 0x181122791: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t674;
    *(uint8_t*)0x7fff001fedc6 = t675;
    *(uint8_t*)0x7fff001fedc5 = t676;
    *(uint8_t*)0x7fff001fedc4 = t677;
    *(uint8_t*)0x7fff001fedc3 = t678;
    *(uint8_t*)0x7fff001fedc2 = t679;
    *(uint8_t*)0x7fff001fedc1 = t680;
    *(uint64_t*)0x7fff001fedc0 = v10553;

    // 0x18112279d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t681;
    *(uint8_t*)0x7fff001fed26 = t682;
    *(uint8_t*)0x7fff001fed25 = t683;
    *(uint8_t*)0x7fff001fed24 = t684;
    *(uint8_t*)0x7fff001fed23 = t685;
    *(uint8_t*)0x7fff001fed22 = t686;
    *(uint8_t*)0x7fff001fed21 = t687;
    *(uint64_t*)0x7fff001fed20 = v10566;

    // 0x1811227ac: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t688;
    *(uint8_t*)0x7fff001fedbe = t689;
    *(uint8_t*)0x7fff001fedbd = t690;
    *(uint8_t*)0x7fff001fedbc = t691;
    *(uint8_t*)0x7fff001fedbb = t692;
    *(uint8_t*)0x7fff001fedba = t693;
    *(uint8_t*)0x7fff001fedb9 = t694;
    *(uint64_t*)0x7fff001fedb8 = v10579;

    // 0x1811227b8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t695;
    *(uint8_t*)0x7fff001fecfe = t696;
    *(uint8_t*)0x7fff001fecfd = t697;
    *(uint8_t*)0x7fff001fecfc = t698;
    *(uint8_t*)0x7fff001fecfb = t699;
    *(uint8_t*)0x7fff001fecfa = t700;
    *(uint8_t*)0x7fff001fecf9 = t701;
    *(uint64_t*)0x7fff001fecf8 = v10592;

    // 0x1811227c7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v10605;

    // 0x1811227d6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t702;
    *(uint8_t*)0x7fff001fed46 = t703;
    *(uint8_t*)0x7fff001fed45 = t704;
    *(uint8_t*)0x7fff001fed44 = t705;
    *(uint8_t*)0x7fff001fed43 = t706;
    *(uint8_t*)0x7fff001fed42 = t707;
    *(uint8_t*)0x7fff001fed41 = t708;
    *(uint64_t*)0x7fff001fed40 = v10618;

    // 0x1811227e5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10631;

    // 0x1811227f1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t709;
    *(uint8_t*)0x7fff001feda6 = t710;
    *(uint8_t*)0x7fff001feda5 = t711;
    *(uint8_t*)0x7fff001feda4 = t712;
    *(uint8_t*)0x7fff001feda3 = t713;
    *(uint8_t*)0x7fff001feda2 = t714;
    *(uint8_t*)0x7fff001feda1 = t715;
    *(uint64_t*)0x7fff001feda0 = v10644;

    // 0x181122800: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10657;

    // 0x181122908: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xb7;
    *(uint8_t*)0x7fff001fedb6 = 0xc1;
    *(uint8_t*)0x7fff001fedb5 = 0xd0;
    *(uint8_t*)0x7fff001fedb4 = 0xae;
    *(uint8_t*)0x7fff001fedb3 = 0xf2;
    *(uint8_t*)0x7fff001fedb2 = 0x53;
    *(uint8_t*)0x7fff001fedb1 = 0xb2;
    *(uint64_t*)0x7fff001fedb0 = v10370;

    // 0x181122954: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffe011bf;

    // 0x18112295c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10;

    // 0x181122989: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11136;

    // 0x181122ab1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181122ac2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v11499;

    // 0x181122ad4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11516;

    // 0x181122b1d: cmp rax, rcx
    *(bytes<0>*)<sym> = t716;

    // 0x181122b20: adc ebx, 0
    *(bytes<0>*)<sym> = t717;

    // 0x181122bce: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x3c;
    *(uint8_t*)0x7fff001fed56 = 0xfd;
    *(uint8_t*)0x7fff001fed55 = 0x3c;
    *(uint8_t*)0x7fff001fed54 = 0xb1;
    *(uint8_t*)0x7fff001fed53 = 0xf9;
    *(uint8_t*)0x7fff001fed52 = 0xe8;
    *(uint8_t*)0x7fff001fed51 = 0xe8;
    *(uint64_t*)0x7fff001fed50 = v11819;

    // 0x181122be2: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v11750;

    // 0x181122c18: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe9;
    *(uint8_t*)0x7fff001fed4e = 0x7c;
    *(uint8_t*)0x7fff001fed4d = 0x4b;
    *(uint8_t*)0x7fff001fed4c = 0xd3;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0xc2;
    *(uint8_t*)0x7fff001fed49 = 0x28;
    *(uint64_t*)0x7fff001fed48 = v11910;

    // 0x181122c26: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x5e;
    *(uint8_t*)0x7fff001fecf6 = 0xb7;
    *(uint8_t*)0x7fff001fecf5 = 0x30;
    *(uint8_t*)0x7fff001fecf4 = 0x91;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x15;
    *(uint8_t*)0x7fff001fecf1 = 0x92;
    *(uint64_t*)0x7fff001fecf0 = v11932;

    // 0x181122c83: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0x3d;
    *(uint8_t*)0x7fff001fed5d = 0xb8;
    *(uint8_t*)0x7fff001fed5c = 0x34;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0xf7;
    *(uint8_t*)0x7fff001fed59 = 0x78;
    *(uint64_t*)0x7fff001fed58 = v12043;

    // 0x181122cf0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12105;

    // 0x181122d0d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12214;

    // 0x181122d59: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12303;

    // 0x181122daa: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd71476e04aa55531;

    // 0x181122dbc: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12420;

    // 0x181122df1: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12477;

    // 0x181122dff: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x9d;
    *(uint8_t*)0x7fff001fed16 = 0xe9;
    *(uint8_t*)0x7fff001fed15 = 0x35;
    *(uint8_t*)0x7fff001fed14 = 0x74;
    *(uint8_t*)0x7fff001fed13 = 0xd8;
    *(uint8_t*)0x7fff001fed12 = 0x39;
    *(uint8_t*)0x7fff001fed11 = 0x33;
    *(uint64_t*)0x7fff001fed10 = v12506;

    // 0x181122e89: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12684;

    // 0x181122e99: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12722;

    // 0x181122ea8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12752;

    // 0x181122f6f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12987;

    // 0x181122f8d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12783;

    // 0x181122fc2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2fa38beac040487c;

    // 0x181123004: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0xd8;
    *(uint8_t*)0x7fff001fed3e = 0xc1;
    *(uint8_t*)0x7fff001fed3d = 0x6b;
    *(uint8_t*)0x7fff001fed3c = 0x5b;
    *(uint8_t*)0x7fff001fed3b = 0xe4;
    *(uint8_t*)0x7fff001fed3a = 0xb5;
    *(uint8_t*)0x7fff001fed39 = 0xf9;
    *(uint64_t*)0x7fff001fed38 = v13163;

    // 0x18112304f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13112;

    // 0x181123059: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t718;
    *(uint8_t*)0x7fff001fedfe = t719;
    *(uint8_t*)0x7fff001fedfd = t720;
    *(uint8_t*)0x7fff001fedfc = t721;
    *(uint8_t*)0x7fff001fedfb = t722;
    *(uint8_t*)0x7fff001fedfa = t723;
    *(uint8_t*)0x7fff001fedf9 = t724;
    *(uint64_t*)0x7fff001fedf8 = v13292;

    // 0x1811230b5: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v9883;

    // 0x181123105: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13490;

    // 0x181123113: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13510;

    // 0x18112314a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t725;
    *(uint8_t*)0x7fff001fedde = t726;
    *(uint8_t*)0x7fff001feddd = t727;
    *(uint8_t*)0x7fff001feddc = t728;
    *(uint8_t*)0x7fff001feddb = t729;
    *(uint8_t*)0x7fff001fedda = t730;
    *(uint8_t*)0x7fff001fedd9 = t731;
    *(uint64_t*)0x7fff001fedd8 = v13576;

    // 0x1811231c9: and r9d, edi
    *(bytes<0>*)<sym> = t732;

    // 0x18112322a: cmp r10, r15
    *(bytes<0>*)<sym> = t733;

    // 0x18112322d: adc ecx, edx
    *(bytes<0>*)<sym> = t734;

    // 0x181123235: cmp r10, rsi
    *(bytes<0>*)<sym> = t735;

    // 0x181123238: sbb ecx, r9d
    *(bytes<0>*)<sym> = t736;

    // 0x1811232c6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t737;
    *(uint8_t*)0x7fff001fedd6 = t738;
    *(uint8_t*)0x7fff001fedd5 = t739;
    *(uint8_t*)0x7fff001fedd4 = t740;
    *(uint8_t*)0x7fff001fedd3 = t741;
    *(uint8_t*)0x7fff001fedd2 = t742;
    *(uint8_t*)0x7fff001fedd1 = t743;
    *(uint64_t*)0x7fff001fedd0 = v14076;

    // 0x181123339: cmp rax, r10
    *(bytes<0>*)<sym> = 0x3226c7;

    // 0x1811233d3: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x31;
    *(uint8_t*)0x7fff001fedc9 = 0xdd;
    *(uint64_t*)0x7fff001fedc8 = v14440;

    // 0x1811234dc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t744;
    *(uint8_t*)0x7fff001fedc6 = t745;
    *(uint8_t*)0x7fff001fedc5 = t746;
    *(uint8_t*)0x7fff001fedc4 = t747;
    *(uint8_t*)0x7fff001fedc3 = t748;
    *(uint8_t*)0x7fff001fedc2 = t749;
    *(uint8_t*)0x7fff001fedc1 = t750;
    *(uint64_t*)0x7fff001fedc0 = v14743;

    // 0x181123615: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t751;
    *(uint8_t*)0x7fff001fedbe = t752;
    *(uint8_t*)0x7fff001fedbd = t753;
    *(uint8_t*)0x7fff001fedbc = t754;
    *(uint8_t*)0x7fff001fedbb = t755;
    *(uint8_t*)0x7fff001fedba = t756;
    *(uint8_t*)0x7fff001fedb9 = t757;
    *(uint64_t*)0x7fff001fedb8 = v15135;

    // 0x1811237af: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t758;
    *(uint8_t*)0x7fff001fee46 = t759;
    *(uint8_t*)0x7fff001fee45 = t760;
    *(uint8_t*)0x7fff001fee44 = t761;
    *(uint8_t*)0x7fff001fee43 = t762;
    *(uint8_t*)0x7fff001fee42 = t763;
    *(uint8_t*)0x7fff001fee41 = t764;
    *(uint64_t*)0x7fff001fee40 = v15636;

    // 0x1811237b6: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t765;
    *(uint8_t*)0x7fff001fee7e = t766;
    *(uint8_t*)0x7fff001fee7d = t767;
    *(uint8_t*)0x7fff001fee7c = t768;
    *(uint8_t*)0x7fff001fee7b = t769;
    *(uint8_t*)0x7fff001fee7a = t770;
    *(uint8_t*)0x7fff001fee79 = t771;
    *(uint64_t*)0x7fff001fee78 = v15651;

    // 0x1811237be: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t772;
    *(uint8_t*)0x7fff001feebe = t773;
    *(uint8_t*)0x7fff001feebd = t774;
    *(uint8_t*)0x7fff001feebc = t775;
    *(uint8_t*)0x7fff001feebb = t776;
    *(uint8_t*)0x7fff001feeba = t777;
    *(uint8_t*)0x7fff001feeb9 = t778;
    *(uint64_t*)0x7fff001feeb8 = v15664;

    // 0x1811237c6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0xdd;
    *(uint64_t*)0x7fff001feec0 = v15677;

    // 0x1811237cd: mov qword ptr [r11 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14633;

    // 0x1811237d8: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t779;
    *(uint8_t*)0x7fff001feee6 = t780;
    *(uint8_t*)0x7fff001feee5 = t781;
    *(uint8_t*)0x7fff001feee4 = t782;
    *(uint8_t*)0x7fff001feee3 = t783;
    *(uint8_t*)0x7fff001feee2 = t784;
    *(uint8_t*)0x7fff001feee1 = t785;
    *(uint64_t*)0x7fff001feee0 = v15701;

    // 0x1811237df: mov qword ptr [r11 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t786;
    *(uint8_t*)0x7fff001feefe = t787;
    *(uint8_t*)0x7fff001feefd = t788;
    *(uint8_t*)0x7fff001feefc = t789;
    *(uint8_t*)0x7fff001feefb = t790;
    *(uint8_t*)0x7fff001feefa = t791;
    *(uint8_t*)0x7fff001feef9 = t792;
    *(uint64_t*)0x7fff001feef8 = v14892;

    // 0x1811237ea: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t793;
    *(uint8_t*)0x7fff001fef0e = t794;
    *(uint8_t*)0x7fff001fef0d = t795;
    *(uint8_t*)0x7fff001fef0c = t796;
    *(uint8_t*)0x7fff001fef0b = t797;
    *(uint8_t*)0x7fff001fef0a = t798;
    *(uint8_t*)0x7fff001fef09 = t799;
    *(uint64_t*)0x7fff001fef08 = v15725;

    // 0x1811237f1: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t800;
    *(uint8_t*)0x7fff001fef36 = t801;
    *(uint8_t*)0x7fff001fef35 = t802;
    *(uint8_t*)0x7fff001fef34 = t803;
    *(uint8_t*)0x7fff001fef33 = t804;
    *(uint8_t*)0x7fff001fef32 = t805;
    *(uint8_t*)0x7fff001fef31 = t806;
    *(uint64_t*)0x7fff001fef30 = v15331;

    // 0x18112380a: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181123817: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181123855: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15872;

    // 0x18112389b: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v15994;

    // 0x181123978: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16173;

    // 0x181123986: mov qword ptr [r13 + 0x178], r11
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16190;

    // 0x1811239e5: mov qword ptr [r13 + 0x190], rdi
    *(uint64_t*)0x7fff001fefd0 = v16317;

    // 0x181123a83: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v16498;

    // 0x1803e44ad: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1803e44b2;

    // 0x1803e44ba: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1803e44bf;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t814;
    *(uint8_t*)0x7fff001feff6 = t815;
    *(uint8_t*)0x7fff001feff5 = t816;
    *(uint8_t*)0x7fff001feff4 = t817;
    *(uint8_t*)0x7fff001feff3 = t818;
    *(uint8_t*)0x7fff001feff2 = t819;
    *(uint8_t*)0x7fff001feff1 = t820;
    *(uint64_t*)0x7fff001feff0 = v16755;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t821;
    *(uint8_t*)0x7fff001fefee = t822;
    *(uint8_t*)0x7fff001fefed = t823;
    *(uint8_t*)0x7fff001fefec = t824;
    *(uint8_t*)0x7fff001fefeb = t825;
    *(uint8_t*)0x7fff001fefea = t826;
    *(uint8_t*)0x7fff001fefe9 = t827;
    *(uint64_t*)0x7fff001fefe8 = v16759;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t828;
    *(uint8_t*)0x7fff001fefe6 = t829;
    *(uint8_t*)0x7fff001fefe5 = t830;
    *(uint8_t*)0x7fff001fefe4 = t831;
    *(uint8_t*)0x7fff001fefe3 = t832;
    *(uint8_t*)0x7fff001fefe2 = t833;
    *(uint8_t*)0x7fff001fefe1 = t834;
    *(uint64_t*)0x7fff001fefe0 = v16775;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t835;
    *(uint8_t*)0x7fff001fefde = t836;
    *(uint8_t*)0x7fff001fefdd = t837;
    *(uint8_t*)0x7fff001fefdc = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint64_t*)0x7fff001fefd8 = v16733;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t842;
    *(uint8_t*)0x7fff001fefd6 = t843;
    *(uint8_t*)0x7fff001fefd5 = t844;
    *(uint8_t*)0x7fff001fefd4 = t845;
    *(uint8_t*)0x7fff001fefd3 = t846;
    *(uint8_t*)0x7fff001fefd2 = t847;
    *(uint8_t*)0x7fff001fefd1 = t848;
    *(uint64_t*)0x7fff001fefd0 = v16767;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x5fdc9dea330bb5d3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t849;
    *(uint8_t*)0x2d53916f071f6efe = t849;

    // 0x5fdc9dea330bb5d5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t850;
    *(uint8_t*)0x2d53916f071f6efe = t850;

    // 0x5fdc9dea330bb5d7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t851;
    *(uint8_t*)0x2d53916f071f6efe = t851;

    // 0x5fdc9dea330bb5d9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t852;
    *(uint8_t*)0x2d53916f071f6efe = t852;

    // 0x5fdc9dea330bb5db: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t853;
    *(uint8_t*)0x2d53916f071f6efe = t853;

    // 0x5fdc9dea330bb5dd: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t854;
    *(uint8_t*)0x2d53916f071f6efe = t854;

    // 0x5fdc9dea330bb5df: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t855;
    *(uint8_t*)0x2d53916f071f6efe = t855;

    // 0x5fdc9dea330bb5e1: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t856;
    *(uint8_t*)0x2d53916f071f6efe = t856;

    // 0x5fdc9dea330bb5e3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t857;
    *(uint8_t*)0x2d53916f071f6efe = t857;

    // 0x5fdc9dea330bb5e5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t858;
    *(uint8_t*)0x2d53916f071f6efe = t858;

    // 0x5fdc9dea330bb5e7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t859;
    *(uint8_t*)0x2d53916f071f6efe = t859;

    // 0x5fdc9dea330bb5e9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t860;
    *(uint8_t*)0x2d53916f071f6efe = t860;

    // 0x5fdc9dea330bb5eb: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t861;
    *(uint8_t*)0x2d53916f071f6efe = t861;

    // 0x5fdc9dea330bb5ed: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t862;
    *(uint8_t*)0x2d53916f071f6efe = t862;

    // 0x5fdc9dea330bb5ef: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t863;
    *(uint8_t*)0x2d53916f071f6efe = t863;

    // 0x5fdc9dea330bb5f1: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t864;
    *(uint8_t*)0x2d53916f071f6efe = t864;

    // 0x5fdc9dea330bb5f3: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t865;
    *(uint8_t*)0x2d53916f071f6efe = t865;

    // 0x5fdc9dea330bb5f5: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t866;
    *(uint8_t*)0x2d53916f071f6efe = t866;

    // 0x5fdc9dea330bb5f7: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t867;
    *(uint8_t*)0x2d53916f071f6efe = t867;

    // 0x5fdc9dea330bb5f9: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t868;
    *(uint8_t*)0x2d53916f071f6efe = t868;

    // 0x5fdc9dea330bb5fb: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t869;
    *(uint8_t*)0x2d53916f071f6efe = t869;

    // 0x5fdc9dea330bb5fd: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t870;
    *(uint8_t*)0x2d53916f071f6efe = t870;

    // 0x5fdc9dea330bb5ff: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t871;
    *(uint8_t*)0x2d53916f071f6efe = t871;

    // 0x5fdc9dea330bb601: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t872;
    *(uint8_t*)0x2d53916f071f6efe = t872;

    // 0x5fdc9dea330bb603: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t873;
    *(uint8_t*)0x2d53916f071f6efe = t873;

    // 0x5fdc9dea330bb605: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t874;
    *(uint8_t*)0x2d53916f071f6efe = t874;

    // 0x5fdc9dea330bb607: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t875;
    *(uint8_t*)0x2d53916f071f6efe = t875;

    // 0x5fdc9dea330bb609: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t876;
    *(uint8_t*)0x2d53916f071f6efe = t876;

    // 0x5fdc9dea330bb60b: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t877;
    *(uint8_t*)0x2d53916f071f6efe = t877;

    // 0x5fdc9dea330bb60d: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t878;
    *(uint8_t*)0x2d53916f071f6efe = t878;

    // 0x5fdc9dea330bb60f: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t879;
    *(uint8_t*)0x2d53916f071f6efe = t879;

    // 0x5fdc9dea330bb611: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t880;
    *(uint8_t*)0x2d53916f071f6efe = t880;

    // 0x5fdc9dea330bb613: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t881;
    *(uint8_t*)0x2d53916f071f6efe = t881;

    // 0x5fdc9dea330bb615: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t882;
    *(uint8_t*)0x2d53916f071f6efe = t882;

    // 0x5fdc9dea330bb617: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t883;
    *(uint8_t*)0x2d53916f071f6efe = t883;

    // 0x5fdc9dea330bb619: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t884;
    *(uint8_t*)0x2d53916f071f6efe = t884;

    // 0x5fdc9dea330bb61b: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t885;
    *(uint8_t*)0x2d53916f071f6efe = t885;

    // 0x5fdc9dea330bb61d: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t886;
    *(uint8_t*)0x2d53916f071f6efe = t886;

    // 0x5fdc9dea330bb61f: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t887;
    *(uint8_t*)0x2d53916f071f6efe = t887;

    // 0x5fdc9dea330bb621: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t888;
    *(uint8_t*)0x2d53916f071f6efe = t888;

    // 0x5fdc9dea330bb623: add byte ptr [rax], al
    *(uint8_t*)0x2d53916f071f6efe = t889;
    *(uint8_t*)0x2d53916f071f6efe = t889;
```
