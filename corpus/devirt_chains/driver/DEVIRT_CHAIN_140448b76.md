# Devirtualized pseudocode — chain driver_140448b76

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140448b76` |
| seed | `0x15f9126409186047` |
| insns_emulated | `3757` |
| expected_insns | `1105` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327413` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6452 |
| stmts after lifting | 2396 |
| constant-only writes before fold | 1175 |
| constant-only writes after fold  | 1175 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 595 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327415
```

## CSE common sub-expressions

```
    t1 = (v2843 ^ v2841)
    t2 = (v2847 * v2841)
    t3 = (v2858 >> 0x3c)
    t4 = (v2867 >> 0x20)
    t5 = (v2869 >> (zext<64>(extract<7:0>(v2860)) & 0x3f))
    t6 = (v2876 ^ v2854)
    t7 = (v2904 * v2841)
    t8 = (v2917 ^ v2915)
    t9 = (v2919 * v2915)
   t10 = (v2930 >> 0x3c)
   t11 = (v2939 >> 0x20)
   t12 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
   t13 = (v2948 ^ v2926)
   t14 = (v2955 * v2915)
   t15 = (v2911 ^ v2962)
   t16 = concat(0x0, ((v2990 == 1) ? 0x1 : 0x0))
   t17 = concat(extract<63:8>(v2054), ((v2990 == 0) ? 0x1 : 0x0))
   t18 = (v3013 ^ v3011)
   t19 = (v3026 * v3011)
   t20 = (v3037 >> 0x3c)
   t21 = (v3046 >> 0x20)
   t22 = (v3048 >> (zext<64>(extract<7:0>(v3039)) & 0x3f))
   t23 = (v3055 ^ v3033)
   t24 = (v3062 * v3011)
   t25 = (v3069 ^ v2973)
   t26 = (v3091 ^ v3073)
   t27 = concat(extract<63:8>(v3073), ((v3098 == 0) ? 0x1 : 0x0))
   t28 = (v3119 ^ v3117)
   t29 = (v3121 * v3117)
   t30 = (v3132 >> 0x3c)
   t31 = (v3141 >> 0x20)
   t32 = (v3143 >> (zext<64>(extract<7:0>(v3134)) & 0x3f))
   t33 = (v3150 ^ v3128)
   t34 = (v3157 * v3117)
   t35 = zext<?>(v3168)
   t36 = concat(extract<63:8>(v3169), (((v3098 == 0) ? 0x1 : 0x0) | ((v2990 == 0) ? 0x1 : 0x0)))
   t37 = (v3164 ^ v2973)
   t38 = (v3185 ^ v3178)
   t39 = concat(extract<63:8>(v3187), ((v3192 == 0) ? 0x1 : 0x0))
   t40 = concat(extract<63:8>(v3169), ((((v3098 == 0) ? 0x1 : 0x0) | ((v2990 == 0) ? 0x1 : 0x0)) | ((v3192 == 0) ? 0x1 : 0x0)))
   t41 = zext<?>(v3576)
   t42 = (v3577 | v3557)
   t43 = (v3601 * v3579)
   t44 = (v3640 - v3603)
   t45 = (v3707 + v3726)
   t46 = (v3728 - v3603)
   t47 = (v3747 - v3652)
   t48 = (v3603 + v3699)
   t49 = (v3763 + v3652)
   t50 = (v4006 - v3630)
   t51 = (v4008 + v3999)
   t52 = (v4043 * v4045)
   t53 = (v4051 - v4047)
   t54 = (v4016 - v4026)
   t55 = (v4073 - v4047)
   t56 = (v4081 - v4069)
   t57 = (v4097 + v4089)
   t58 = (v4107 + v4047)
   t59 = (v4115 + v4069)
   t60 = (v4162 * v4045)
   t61 = (v4170 - v4166)
   t62 = (v4186 + v4166)
   t63 = (v4194 + v4202)
   t64 = (v4297 * v4164)
   t65 = (v4318 - v4305)
   t66 = (v4334 + v4326)
   t67 = (v4344 - v4360)
   t68 = (v4366 - v4305)
   t69 = (v4352 + v4305)
   t70 = (v4382 + v4360)
   t71 = (v4432 + v2048)
   t72 = (v4822 ^ v4820)
   t73 = (v4824 * v4820)
   t74 = (v4835 >> 0x3c)
   t75 = (v4844 >> 0x20)
   t76 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t77 = (v4853 ^ v4831)
   t78 = (v4860 * v4820)
   t79 = (v4867 ^ v2973)
   t80 = (v4889 + v4871)
   t81 = (v4906 | v3093)
   t82 = concat(0x0, ((v4913 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4919)
   t84 = (v4891 * v4920)
   t85 = (v5011 - v5007)
   t86 = (v5021 + v5013)
   t87 = (v5035 ^ v5031)
   t88 = (v5037 * v5031)
   t89 = (v5048 >> 0x3c)
   t90 = (v5057 >> 0x20)
   t91 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
   t92 = (v5075 ^ v5073)
   t93 = (v5077 * v5073)
   t94 = (v5088 >> 0x3c)
   t95 = (v5097 >> 0x20)
   t96 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t97 = (v5066 ^ v5044)
   t98 = (v5113 * v5031)
   t99 = (v5106 ^ v5084)
  t100 = (v5124 * v5073)
  t101 = (v5120 ^ v5131)
  t102 = (v5142 ^ v5135)
  t103 = (v5153 ^ v5151)
  t104 = (v5155 * v5151)
  t105 = (v5166 >> 0x3c)
  t106 = (v5175 >> 0x20)
  t107 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
  t108 = (v5184 ^ v5162)
  t109 = (v5191 * v5151)
  t110 = (v5198 ^ v5131)
  t111 = (v5209 ^ v5202)
  t112 = (v5211 | v5144)
  t113 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
  t114 = (v5251 ^ v5249)
  t115 = (v5253 * v5249)
  t116 = (v5264 >> 0x3c)
  t117 = (v5273 >> 0x20)
  t118 = (v5275 >> (zext<64>(extract<7:0>(v5266)) & 0x3f))
  t119 = (v5282 ^ v5260)
  t120 = (v5289 * v5249)
  t121 = (v5296 ^ v5131)
  t122 = (v5307 ^ v5300)
  t123 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5331)
  t125 = (v5354 ^ v5352)
  t126 = (v5356 * v5352)
  t127 = (v5367 >> 0x3c)
  t128 = (v5376 >> 0x20)
  t129 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
  t130 = (v5385 ^ v5363)
  t131 = (v5392 * v5352)
  t132 = (v5399 ^ v5131)
  t133 = (v5218 + v5007)
  t134 = (v5429 - v5421)
  t135 = (v5439 + v5431)
  t136 = (v5451 ^ v5449)
  t137 = (v5453 * v5449)
  t138 = (v5464 >> 0x3c)
  t139 = (v5473 >> 0x20)
  t140 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
  t141 = (v5441 * v5339)
  t142 = (v5489 + v5421)
  t143 = (v5482 ^ v5460)
  t144 = (v5501 * v5449)
  t145 = (v5514 ^ v5512)
  t146 = (v5516 * v5512)
  t147 = (v5527 >> 0x3c)
  t148 = (v5536 >> 0x20)
  t149 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
  t150 = (v5545 ^ v5523)
  t151 = (v5552 * v5512)
  t152 = (v5598 - v5493)
  t153 = (v5559 ^ v5508)
  t154 = concat(0x0, ((v5645 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5649)
  t156 = (v5661 ^ v5659)
  t157 = (v5663 * v5659)
  t158 = (v5674 >> 0x3c)
  t159 = (v5683 >> 0x20)
  t160 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
  t161 = (v5692 ^ v5670)
  t162 = (v5699 * v5659)
  t163 = (v5706 ^ v5508)
  t164 = concat(0x0, ((v5732 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5736)
  t166 = (v5748 ^ v5746)
  t167 = (v5750 * v5746)
  t168 = (v5761 >> 0x3c)
  t169 = (v5770 >> 0x20)
  t170 = (v5772 >> (zext<64>(extract<7:0>(v5763)) & 0x3f))
  t171 = (v5779 ^ v5757)
  t172 = (v5786 * v5746)
  t173 = concat(extract<63:8>(v5797), (((v5645 == 1) ? 0x1 : 0x0) & ((v5732 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, (0x1 & (((v5645 == 1) ? 0x1 : 0x0) & ((v5732 == 1) ? 0x1 : 0x0))))
  t175 = (v5793 ^ v5508)
  t176 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v5847)
  t178 = (v5859 ^ v5857)
  t179 = (v5861 * v5857)
  t180 = (v5872 >> 0x3c)
  t181 = (v5881 >> 0x20)
  t182 = (v5885 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
  t183 = (v5892 ^ v5883)
  t184 = (v5965 * v5857)
  t185 = (v5972 ^ v5508)
  t186 = (v5994 - v5493)
  t187 = (v5996 - v6004)
  t188 = (v6016 ^ v6014)
  t189 = (v6018 * v6014)
  t190 = (v6029 >> 0x3c)
  t191 = (v6038 >> 0x20)
  t192 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
  t193 = (v6054 + v6006)
  t194 = (v6047 ^ v6025)
  t195 = (v6064 * v6014)
  t196 = (v6077 ^ v6075)
  t197 = (v6079 * v6075)
  t198 = (v6090 >> 0x3c)
  t199 = (v6099 >> 0x20)
  t200 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t201 = (v6108 ^ v6086)
  t202 = (v6115 * v6075)
  t203 = zext<?>(v6127)
  t204 = zext<?>(v6130)
  t205 = (v6056 * v6131)
  t206 = (v6004 + v6149)
  t207 = (v5493 + v6164)
  t208 = -(v6177)
  t209 = (v6122 ^ v6071)
  t210 = (v6211 ^ v6204)
  t211 = concat(0x0, ((v6225 == 1) ? 0x1 : 0x0))
  t212 = (v6255 ^ v6253)
  t213 = (v6257 * v6253)
  t214 = (v6268 >> 0x3c)
  t215 = (v6277 >> 0x20)
  t216 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
  t217 = (v6286 ^ v6264)
  t218 = (v6313 * v6253)
  t219 = (v6320 ^ v6071)
  t220 = (v6331 ^ v6324)
  t221 = concat(0x0, ((v6345 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6360)
  t223 = (v6372 ^ v6370)
  t224 = (v6374 * v6370)
  t225 = (v6385 >> 0x3c)
  t226 = (v6394 >> 0x20)
  t227 = (v6396 >> (zext<64>(extract<7:0>(v6387)) & 0x3f))
  t228 = (v6403 ^ v6381)
  t229 = (v6419 * v6370)
  t230 = zext<?>(v6430)
  t231 = concat(extract<63:8>(v6431), (((v6225 == 1) ? 0x1 : 0x0) & ((v6345 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v6431), 0x0)
  t233 = (v6426 ^ v6071)
  t234 = (v6454 ^ v6447)
  t235 = concat(0x0, ((v6468 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v6483)
  t237 = (v5914 ^ v6493)
  t238 = (v6495 * v6493)
  t239 = (v6506 >> 0x3c)
  t240 = (v6515 >> 0x20)
  t241 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
  t242 = (v6524 ^ v6502)
  t243 = (v6548 * v6493)
  t244 = (v6555 ^ v6071)
  t245 = (v6577 - v5493)
  t246 = (v6579 - v5608)
  t247 = (v6587 - v6149)
  t248 = (v6611 + v6603)
  t249 = (v7027 - v5493)
  t250 = (v7029 - v5608)
  t251 = (v7037 - v6149)
  t252 = (v7069 + v7061)
  t253 = (v5493 + v5901)
  t254 = (v7079 + v6164)
  t255 = (v7111 + v7103)
  t256 = (v7144 | v7146)
  t257 = (v7148 * v7155)
  t258 = (v7165 - v7157)
  t259 = (v7180 + v7172)
  t260 = (v7192 | v7194)
  t261 = (v7182 * v7196)
  t262 = (v7207 - v7157)
  t263 = (v7209 - v7203)
  t264 = (v7203 + v7157)
  t265 = (v7235 + v7227)
  t266 = (v7304 * v7296)
  t267 = -(v7306)
  t268 = (v7326 + v7306)
  t269 = (v7296 - v7330)
  t270 = (v7338 * v7146)
  t271 = (v7346 + v7330)
  t272 = -(v7350)
  t273 = (v7385 + v7370)
  t274 = (v7387 + v7370)
  t275 = (v7358 + v7407)
  t276 = (v7399 - v7407)
  t277 = (v7360 - v7407)
  t278 = (v7421 * v7190)
  t279 = (v7413 + v7437)
  t280 = (v7429 - v7437)
  t281 = (v7469 | v6340)
  t282 = -(v7478)
  t283 = (v7471 | v6220)
  t284 = concat(extract<63:8>(v7488), ((v7493 == 0) ? 0x1 : 0x0))
  t285 = concat(extract<63:8>(v7488), (((v7493 == 0) ? 0x1 : 0x0) | 0x1))
  t286 = zext<?>(v7505)
  t287 = zext<?>(v7574)
  t288 = zext<?>(v7577)
  t289 = zext<?>(v7585)
  t290 = zext<?>(v7588)
  t291 = zext<?>(v7596)
  t292 = zext<?>(v7604)
  t293 = (v7621 | v5229)
  t294 = concat(0x0, ((v7628 == 0) ? 0x1 : 0x0))
  t295 = concat(extract<63:8>(v7267), ((v3192 == 0) ? 0x1 : 0x0))
  t296 = concat(extract<63:8>(v7267), (((v3192 == 0) ? 0x1 : 0x0) | ((v3098 == 0) ? 0x1 : 0x0)))
  t297 = concat(extract<63:8>(v7267), ((((v3192 == 0) ? 0x1 : 0x0) | ((v3098 == 0) ? 0x1 : 0x0)) | ((v2990 == 0) ? 0x1 : 0x0)))
  t298 = concat(0x0, (0x1 | ((((v3192 == 0) ? 0x1 : 0x0) | ((v3098 == 0) ? 0x1 : 0x0)) | ((v2990 == 0) ? 0x1 : 0x0))))
  t299 = zext<?>(v7691)
  t300 = zext<?>(v7694)
  t301 = zext<?>(v7702)
  t302 = (v7710 * v7566)
  t303 = (v7703 * v7558)
  t304 = extract<127:64>((zext<?>(v7703) * 0xf6525f7647346f10))
  t305 = (v7717 | v7712)
  t306 = (v7741 - v7721)
  t307 = (v7751 - (v7723 + zext<?>(v7745)))
  t308 = zext<?>(v7769)
  t309 = zext<?>(v7781)
  t310 = (v7558 - v7721)
  t311 = (v7566 - (v7723 + zext<?>(v7805)))
  t312 = (v7811 - zext<?>(v7821))
  t313 = (v7843 + v7721)
  t314 = (v7723 + zext<?>(v7847))
  t315 = (v7853 + zext<?>(v7874))
  t316 = (v7880 + zext<?>(v7901))
  t317 = (v7937 + v4871)
  t318 = (v7939 * v7947)
  t319 = (v7953 - v7949)
  t320 = (v7963 + v7955)
  t321 = (v7975 + v7949)
  t322 = (v7987 - v7979)
  t323 = (v7997 + v7989)
  t324 = (v7999 * v8007)
  t325 = (v8009 + v7979)
  t326 = (v8021 - v8013)
  t327 = (v8031 + v8023)
  t328 = (v8033 * v8041)
  t329 = (v8043 + v8013)
  t330 = -(v8055)
  t331 = (v8071 - v8047)
  t332 = (v8091 + v8089)
  t333 = (v7020 - v8047)
  t334 = (v8131 + v8123)
  t335 = (v8047 + v5901)
  t336 = (v8165 + v8157)
  t337 = (v8198 * v7947)
  t338 = (v8202 + v8206)
  t339 = (v8200 * v8214)
  t340 = (v8202 - v8210)
  t341 = (v8214 + v8220)
  t342 = (v8228 * v8007)
  t343 = (v8220 - v8236)
  t344 = (v8248 + v8240)
  t345 = (v8240 - v8258)
  t346 = (v8206 + v8262)
  t347 = (v8270 * v8041)
  t348 = (v8262 - v8278)
  t349 = (v8304 + v8296)
  t350 = (v8216 + v4236)
  t351 = (v8330 + v8210)
  t352 = (v8338 + v8236)
  t353 = (v8346 + v8258)
  t354 = (v8354 + v8278)
  t355 = (v8394 + v8386)
  t356 = (v8396 + v7125)
  t357 = zext<?>(v8494)
  t358 = extract<63:56>(v2048)
  t359 = extract<55:48>(v2048)
  t360 = extract<47:40>(v2048)
  t361 = extract<39:32>(v2048)
  t362 = extract<31:24>(v2048)
  t363 = extract<23:16>(v2048)
  t364 = extract<15:8>(v2048)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2054)
  t373 = extract<55:48>(v2054)
  t374 = extract<47:40>(v2054)
  t375 = extract<39:32>(v2054)
  t376 = extract<31:24>(v2054)
  t377 = extract<23:16>(v2054)
  t378 = extract<15:8>(v2054)
  t379 = extract<63:56>(v2058)
  t380 = extract<55:48>(v2058)
  t381 = extract<47:40>(v2058)
  t382 = extract<39:32>(v2058)
  t383 = extract<31:24>(v2058)
  t384 = extract<23:16>(v2058)
  t385 = extract<15:8>(v2058)
  t386 = extract<63:56>(v2056)
  t387 = extract<55:48>(v2056)
  t388 = extract<47:40>(v2056)
  t389 = extract<39:32>(v2056)
  t390 = extract<31:24>(v2056)
  t391 = extract<23:16>(v2056)
  t392 = extract<15:8>(v2056)
  t393 = extract<63:56>(v2051)
  t394 = extract<55:48>(v2051)
  t395 = extract<47:40>(v2051)
  t396 = extract<39:32>(v2051)
  t397 = extract<31:24>(v2051)
  t398 = extract<23:16>(v2051)
  t399 = extract<15:8>(v2051)
  t400 = extract<63:56>(v2053)
  t401 = extract<55:48>(v2053)
  t402 = extract<47:40>(v2053)
  t403 = extract<39:32>(v2053)
  t404 = extract<31:24>(v2053)
  t405 = extract<23:16>(v2053)
  t406 = extract<15:8>(v2053)
  t407 = extract<63:56>(v2055)
  t408 = extract<55:48>(v2055)
  t409 = extract<47:40>(v2055)
  t410 = extract<39:32>(v2055)
  t411 = extract<31:24>(v2055)
  t412 = extract<23:16>(v2055)
  t413 = extract<15:8>(v2055)
  t414 = extract<63:56>(v2057)
  t415 = extract<55:48>(v2057)
  t416 = extract<47:40>(v2057)
  t417 = extract<39:32>(v2057)
  t418 = extract<31:24>(v2057)
  t419 = extract<23:16>(v2057)
  t420 = extract<15:8>(v2057)
  t421 = extract<63:56>(v2403)
  t422 = extract<55:48>(v2403)
  t423 = extract<47:40>(v2403)
  t424 = extract<39:32>(v2403)
  t425 = extract<31:24>(v2403)
  t426 = extract<23:16>(v2403)
  t427 = extract<15:8>(v2403)
  t428 = extract<63:56>(v2059)
  t429 = extract<55:48>(v2059)
  t430 = extract<47:40>(v2059)
  t431 = extract<39:32>(v2059)
  t432 = extract<31:24>(v2059)
  t433 = extract<23:16>(v2059)
  t434 = extract<15:8>(v2059)
  t435 = extract<63:56>(v2049)
  t436 = extract<55:48>(v2049)
  t437 = extract<47:40>(v2049)
  t438 = extract<39:32>(v2049)
  t439 = extract<31:24>(v2049)
  t440 = extract<23:16>(v2049)
  t441 = extract<15:8>(v2049)
  t442 = (v2966 - v2975)
  t443 = ((v2990 == 0) ? 0x1 : 0x0)
  t444 = extract<63:56>(v2845)
  t445 = extract<55:48>(v2845)
  t446 = extract<47:40>(v2845)
  t447 = extract<39:32>(v2845)
  t448 = extract<31:24>(v2845)
  t449 = extract<23:16>(v2845)
  t450 = extract<15:8>(v2845)
  t451 = extract<63:56>(v2973)
  t452 = extract<55:48>(v2973)
  t453 = extract<47:40>(v2973)
  t454 = extract<39:32>(v2973)
  t455 = extract<31:24>(v2973)
  t456 = extract<23:16>(v2973)
  t457 = extract<15:8>(v2973)
  t458 = extract<63:56>(v3093)
  t459 = extract<55:48>(v3093)
  t460 = extract<47:40>(v3093)
  t461 = extract<39:32>(v3093)
  t462 = extract<31:24>(v3093)
  t463 = extract<23:16>(v3093)
  t464 = extract<15:8>(v3093)
  t465 = ((v3098 == 0) ? 0x1 : 0x0)
  t466 = extract<31:0>(v3111)
  t467 = extract<63:56>(v3187)
  t468 = extract<55:48>(v3187)
  t469 = extract<47:40>(v3187)
  t470 = extract<39:32>(v3187)
  t471 = extract<31:24>(v3187)
  t472 = extract<23:16>(v3187)
  t473 = extract<15:8>(v3187)
  t474 = ((v3192 == 0) ? 0x1 : 0x0)
  t475 = ((((v3098 == 0) ? 0x1 : 0x0) | ((v2990 == 0) ? 0x1 : 0x0)) | ((v3192 == 0) ? 0x1 : 0x0))
  t476 = zext<?>(v3575)
  t477 = extract<63:56>(v3579)
  t478 = extract<55:48>(v3579)
  t479 = extract<47:40>(v3579)
  t480 = extract<39:32>(v3579)
  t481 = extract<31:24>(v3579)
  t482 = extract<23:16>(v3579)
  t483 = extract<15:8>(v3579)
  t484 = extract<63:56>(v3726)
  t485 = extract<55:48>(v3726)
  t486 = extract<47:40>(v3726)
  t487 = extract<39:32>(v3726)
  t488 = extract<31:24>(v3726)
  t489 = extract<23:16>(v3726)
  t490 = extract<15:8>(v3726)
  t491 = extract<63:56>(v3771)
  t492 = extract<55:48>(v3771)
  t493 = extract<47:40>(v3771)
  t494 = extract<39:32>(v3771)
  t495 = extract<31:24>(v3771)
  t496 = extract<23:16>(v3771)
  t497 = extract<15:8>(v3771)
  t498 = extract<63:56>(v4206)
  t499 = extract<55:48>(v4206)
  t500 = extract<47:40>(v4206)
  t501 = extract<39:32>(v4206)
  t502 = extract<31:24>(v4206)
  t503 = extract<23:16>(v4206)
  t504 = extract<15:8>(v4206)
  t505 = extract<63:56>(v4413)
  t506 = extract<55:48>(v4413)
  t507 = extract<47:40>(v4413)
  t508 = extract<39:32>(v4413)
  t509 = extract<31:24>(v4413)
  t510 = extract<23:16>(v4413)
  t511 = extract<15:8>(v4413)
  t512 = extract<63:56>(v4434)
  t513 = extract<55:48>(v4434)
  t514 = extract<47:40>(v4434)
  t515 = extract<39:32>(v4434)
  t516 = extract<31:24>(v4434)
  t517 = extract<23:16>(v4434)
  t518 = extract<15:8>(v4434)
  t519 = extract<63:56>(v4871)
  t520 = extract<55:48>(v4871)
  t521 = extract<47:40>(v4871)
  t522 = extract<39:32>(v4871)
  t523 = extract<31:24>(v4871)
  t524 = extract<23:16>(v4871)
  t525 = extract<15:8>(v4871)
  t526 = (extract<31:0>(v4917) & extract<31:0>(v4915))
  t527 = extract<63:56>(v4920)
  t528 = extract<55:48>(v4920)
  t529 = extract<47:40>(v4920)
  t530 = extract<39:32>(v4920)
  t531 = extract<31:24>(v4919)
  t532 = extract<23:16>(v4919)
  t533 = extract<15:8>(v4919)
  t534 = extract<63:56>(v5229)
  t535 = extract<55:48>(v5229)
  t536 = extract<47:40>(v5229)
  t537 = extract<39:32>(v5229)
  t538 = extract<31:24>(v5229)
  t539 = extract<23:16>(v5229)
  t540 = extract<15:8>(v5229)
  t541 = extract<63:56>(v5309)
  t542 = extract<55:48>(v5309)
  t543 = extract<47:40>(v5309)
  t544 = extract<39:32>(v5309)
  t545 = extract<31:24>(v5309)
  t546 = extract<23:16>(v5309)
  t547 = extract<15:8>(v5309)
  t548 = (extract<31:0>(v5329) & extract<31:0>(v5247))
  t549 = extract<63:56>(v5332)
  t550 = extract<55:48>(v5332)
  t551 = extract<47:40>(v5332)
  t552 = extract<39:32>(v5332)
  t553 = extract<31:24>(v5331)
  t554 = extract<23:16>(v5331)
  t555 = extract<15:8>(v5331)
  t556 = extract<63:56>(v5403)
  t557 = extract<55:48>(v5403)
  t558 = extract<47:40>(v5403)
  t559 = extract<39:32>(v5403)
  t560 = extract<31:24>(v5403)
  t561 = extract<23:16>(v5403)
  t562 = extract<15:8>(v5403)
  t563 = extract<63:56>(v5608)
  t564 = extract<55:48>(v5608)
  t565 = extract<47:40>(v5608)
  t566 = extract<39:32>(v5608)
  t567 = extract<31:24>(v5608)
  t568 = extract<23:16>(v5608)
  t569 = extract<15:8>(v5608)
  t570 = (v5623 - v5630)
  t571 = extract<31:0>(v5647)
  t572 = ((v5645 == 1) ? 0x1 : 0x0)
  t573 = (v5710 - v5717)
  t574 = extract<31:0>(v5734)
  t575 = ((v5732 == 1) ? 0x1 : 0x0)
  t576 = (v5815 - v5822)
  t577 = extract<31:0>(v5845)
  t578 = ((v5837 == 1) ? 0x1 : 0x0)
  t579 = extract<63:56>(v5976)
  t580 = extract<55:48>(v5976)
  t581 = extract<47:40>(v5976)
  t582 = extract<39:32>(v5976)
  t583 = extract<31:24>(v5976)
  t584 = extract<23:16>(v5976)
  t585 = extract<15:8>(v5976)
  t586 = (0x1 & (((v5645 == 1) ? 0x1 : 0x0) & ((v5732 == 1) ? 0x1 : 0x0)))
  t587 = zext<?>(v6126)
  t588 = (v6127 & v5847)
  t589 = extract<63:56>(v6131)
  t590 = extract<55:48>(v6131)
  t591 = extract<47:40>(v6131)
  t592 = extract<39:32>(v6131)
  t593 = extract<31:24>(v6130)
  t594 = extract<23:16>(v6130)
  t595 = extract<15:8>(v6130)
  t596 = extract<63:56>(v6164)
  t597 = extract<55:48>(v6164)
  t598 = extract<47:40>(v6164)
  t599 = extract<39:32>(v6164)
  t600 = extract<31:24>(v6164)
  t601 = extract<23:16>(v6164)
  t602 = extract<15:8>(v6164)
  t603 = extract<63:56>(v6220)
  t604 = extract<55:48>(v6220)
  t605 = extract<47:40>(v6220)
  t606 = extract<39:32>(v6220)
  t607 = extract<31:24>(v6220)
  t608 = extract<23:16>(v6220)
  t609 = extract<15:8>(v6220)
  t610 = extract<63:56>(v6340)
  t611 = extract<55:48>(v6340)
  t612 = extract<47:40>(v6340)
  t613 = extract<39:32>(v6340)
  t614 = extract<31:24>(v6340)
  t615 = extract<23:16>(v6340)
  t616 = extract<15:8>(v6340)
  t617 = extract<31:0>(v6358)
  t618 = extract<31:0>(v6240)
  t619 = extract<63:56>(v6463)
  t620 = extract<55:48>(v6463)
  t621 = extract<47:40>(v6463)
  t622 = extract<39:32>(v6463)
  t623 = extract<31:24>(v6463)
  t624 = extract<23:16>(v6463)
  t625 = extract<15:8>(v6463)
  t626 = extract<31:0>(v6481)
  t627 = ((v6468 == 1) ? 0x1 : 0x0)
  t628 = extract<63:56>(v6559)
  t629 = extract<55:48>(v6559)
  t630 = extract<47:40>(v6559)
  t631 = extract<39:32>(v6559)
  t632 = extract<31:24>(v6559)
  t633 = extract<23:16>(v6559)
  t634 = extract<15:8>(v6559)
  t635 = extract<63:56>(v7125)
  t636 = extract<55:48>(v7125)
  t637 = extract<47:40>(v7125)
  t638 = extract<39:32>(v7125)
  t639 = extract<31:24>(v7125)
  t640 = extract<23:16>(v7125)
  t641 = extract<15:8>(v7125)
  t642 = (((v7493 == 0) ? 0x1 : 0x0) | 0x1)
  t643 = zext<?>(v7504)
  t644 = (v7574 & 0x1)
  t645 = (v7585 & extract<31:0>(v5845))
  t646 = (v7588 & v7577)
  t647 = (v7596 | 0x1)
  t648 = extract<63:56>(v7632)
  t649 = extract<55:48>(v7632)
  t650 = extract<47:40>(v7632)
  t651 = extract<39:32>(v7632)
  t652 = extract<31:24>(v7632)
  t653 = extract<23:16>(v7632)
  t654 = extract<15:8>(v7632)
  t655 = extract<63:56>(v7267)
  t656 = extract<55:48>(v7267)
  t657 = extract<47:40>(v7267)
  t658 = extract<39:32>(v7267)
  t659 = extract<31:24>(v7267)
  t660 = extract<23:16>(v7267)
  t661 = extract<15:8>(v7267)
  t662 = (0x1 | ((((v3192 == 0) ? 0x1 : 0x0) | ((v3098 == 0) ? 0x1 : 0x0)) | ((v2990 == 0) ? 0x1 : 0x0)))
  t663 = zext<?>(v7690)
  t664 = (extract<31:0>(v7656) & v7691)
  t665 = (v7694 | v7604)
  t666 = (extract<31:0>(v7779) & extract<31:0>(v6358))
  t667 = extract<63:56>(v7461)
  t668 = extract<55:48>(v7461)
  t669 = extract<47:40>(v7461)
  t670 = extract<39:32>(v7461)
  t671 = extract<31:24>(v7461)
  t672 = extract<23:16>(v7461)
  t673 = extract<15:8>(v7461)
  t674 = extract<63:56>(v7526)
  t675 = extract<55:48>(v7526)
  t676 = extract<47:40>(v7526)
  t677 = extract<39:32>(v7526)
  t678 = extract<31:24>(v7526)
  t679 = extract<23:16>(v7526)
  t680 = extract<15:8>(v7526)
  t681 = extract<63:56>(v7907)
  t682 = extract<55:48>(v7907)
  t683 = extract<47:40>(v7907)
  t684 = extract<39:32>(v7907)
  t685 = extract<31:24>(v7907)
  t686 = extract<23:16>(v7907)
  t687 = extract<15:8>(v7907)
  t688 = extract<63:56>(v7899)
  t689 = extract<55:48>(v7899)
  t690 = extract<47:40>(v7899)
  t691 = extract<39:32>(v7899)
  t692 = extract<31:24>(v7899)
  t693 = extract<23:16>(v7899)
  t694 = extract<15:8>(v7899)
  t695 = extract<63:56>(v8179)
  t696 = extract<55:48>(v8179)
  t697 = extract<47:40>(v8179)
  t698 = extract<39:32>(v8179)
  t699 = extract<31:24>(v8179)
  t700 = extract<23:16>(v8179)
  t701 = extract<15:8>(v8179)
  t702 = concat(v7916, v7917, v7918, v7919, v7920, v7921, v7922, v7923, v7927, v7928, v7929, v7930, v7931, v7932, v7933, v7934)
  t703 = extract<7:0>(v8472)
  t704 = (0x2 * extract<7:0>(v8472))
  t705 = (0x3 * extract<7:0>(v8472))
  t706 = (0x4 * extract<7:0>(v8472))
  t707 = (0x5 * extract<7:0>(v8472))
  t708 = (0x6 * extract<7:0>(v8472))
  t709 = (0x7 * extract<7:0>(v8472))
  t710 = (0x8 * extract<7:0>(v8472))
  t711 = (0x9 * extract<7:0>(v8472))
  t712 = (0xa * extract<7:0>(v8472))
  t713 = (0xb * extract<7:0>(v8472))
  t714 = (0xc * extract<7:0>(v8472))
  t715 = (0xd * extract<7:0>(v8472))
  t716 = (0xe * extract<7:0>(v8472))
  t717 = (0xf * extract<7:0>(v8472))
  t718 = (0x10 * extract<7:0>(v8472))
  t719 = (0x11 * extract<7:0>(v8472))
  t720 = (0x12 * extract<7:0>(v8472))
  t721 = (0x13 * extract<7:0>(v8472))
  t722 = (0x14 * extract<7:0>(v8472))
  t723 = (0x15 * extract<7:0>(v8472))
  t724 = (0x16 * extract<7:0>(v8472))
  t725 = (0x17 * extract<7:0>(v8472))
  t726 = (0x18 * extract<7:0>(v8472))
  t727 = (0x19 * extract<7:0>(v8472))
  t728 = (0x1a * extract<7:0>(v8472))
  t729 = (0x1b * extract<7:0>(v8472))
  t730 = (0x1c * extract<7:0>(v8472))
  t731 = (0x1d * extract<7:0>(v8472))
  t732 = (0x1e * extract<7:0>(v8472))
  t733 = (0x1f * extract<7:0>(v8472))
  t734 = (0x20 * extract<7:0>(v8472))
  t735 = (0x21 * extract<7:0>(v8472))
  t736 = (0x22 * extract<7:0>(v8472))
  t737 = (0x23 * extract<7:0>(v8472))
  t738 = (0x24 * extract<7:0>(v8472))
  t739 = (0x25 * extract<7:0>(v8472))
  t740 = (0x26 * extract<7:0>(v8472))
  t741 = (0x27 * extract<7:0>(v8472))
  t742 = (0x28 * extract<7:0>(v8472))
  t743 = (0x29 * extract<7:0>(v8472))
  t744 = (0x2a * extract<7:0>(v8472))
  t745 = (0x2b * extract<7:0>(v8472))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415cfc39: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428e2ac1: mov rbp, rsp
    rbp = v2770;

    // 0x1428e2acb: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1428e2ada: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428e2ae2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1428e2b05: mov rbx, rdx
    rbx = v2831;

    // 0x1428e2b12: mov r9, rcx
    r9 = v2805;

    // 0x1428e2b15: mov r11, rcx
    r11 = v2805;

    // 0x1428e2b18: xor r9, rdi
    r9 = t1;

    // 0x1428e2b1b: imul r9, rdi
    r9 = t2;

    // 0x1428e2b1f: mov rcx, r9
    rcx = v2854;

    // 0x1428e2b22: shr rcx, 0x3c
    rcx = t3;

    // 0x1428e2b26: mov r8, r9
    r8 = v2854;

    // 0x1428e2b29: shr r8, 0x20
    r8 = t4;

    // 0x1428e2b2d: shr r8, cl
    r8 = t5;

    // 0x1428e2b41: xor r8, r9
    r8 = t6;

    // 0x1428e2b44: imul r8, rdi
    r8 = t7;

    // 0x1428e2b52: mov r10, r11
    r10 = v2845;

    // 0x1428e2b55: xor r10, r9
    r10 = t8;

    // 0x1428e2b58: imul r10, r9
    r10 = t9;

    // 0x1428e2b5c: mov rcx, r10
    rcx = v2926;

    // 0x1428e2b5f: shr rcx, 0x3c
    rcx = t10;

    // 0x1428e2b63: mov rax, r10
    rax = v2926;

    // 0x1428e2b66: shr rax, 0x20
    rax = t11;

    // 0x1428e2b6a: shr rax, cl
    rax = t12;

    // 0x1428e2b6d: xor rax, r10
    rax = t13;

    // 0x1428e2b70: imul rax, r9
    rax = t14;

    // 0x1428e2b74: xor r8, rax
    r8 = t15;

    // 0x1428e2b77: mov rdx, rax
    rdx = v2962;

    // 0x1428e2b89: sete al
    rax = t16;

    // 0x1428e2b90: setne r14b
    r14 = t17;

    // 0x1428e2ba2: mov r9, r11
    r9 = v2845;

    // 0x1428e2bac: xor r9, r8
    r9 = t18;

    // 0x1428e2baf: imul r9, r8
    r9 = t19;

    // 0x1428e2bb3: mov rcx, r9
    rcx = v3033;

    // 0x1428e2bb6: shr rcx, 0x3c
    rcx = t20;

    // 0x1428e2bba: mov r10, r9
    r10 = v3033;

    // 0x1428e2bbd: shr r10, 0x20
    r10 = t21;

    // 0x1428e2bc1: shr r10, cl
    r10 = t22;

    // 0x1428e2bc4: xor r10, r9
    r10 = t23;

    // 0x1428e2bc7: imul r10, r8
    r10 = t24;

    // 0x1428e2bcb: xor r10, rdx
    r10 = t25;

    // 0x1428e2bdc: xor rax, r10
    rax = t26;

    // 0x1428e2be3: setne r10b
    r10 = t27;

    // 0x1428e2bf5: mov r9, r11
    r9 = v2845;

    // 0x1428e2bf8: xor r9, r8
    r9 = t28;

    // 0x1428e2bfb: imul r9, r8
    r9 = t29;

    // 0x1428e2bff: mov rcx, r9
    rcx = v3128;

    // 0x1428e2c02: shr rcx, 0x3c
    rcx = t30;

    // 0x1428e2c06: mov r11, r9
    r11 = v3128;

    // 0x1428e2c09: shr r11, 0x20
    r11 = t31;

    // 0x1428e2c0d: shr r11, cl
    r11 = t32;

    // 0x1428e2c10: xor r11, r9
    r11 = t33;

    // 0x1428e2c13: imul r11, r8
    r11 = t34;

    // 0x1428e2c17: mov r9d, r10d
    r9 = t35;

    // 0x1428e2c1a: or r9b, r14b
    r9 = t36;

    // 0x1428e2c1d: xor r11, rdx
    r11 = t37;

    // 0x1428e2c2a: xor rax, r11
    rax = t38;

    // 0x1428e2c31: setne al
    rax = t39;

    // 0x1428e2c37: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1428e2c53: mov r15, rcx
    r15 = v3224;

    // 0x1428e2c56: mov rdx, rcx
    rdx = v3224;

    // 0x1428e2c59: xor r15, r14
    r15 = v3226;

    // 0x1428e2c60: mov rcx, r15
    rcx = v3239;

    // 0x1428e2c67: mov r11, r15
    r11 = v3239;

    // 0x1428e2c71: mov rdi, r12
    rdi = v2673;

    // 0x1428e2c85: mov r13, rdx
    r13 = v3230;

    // 0x1428e2c88: xor r13, r12
    r13 = v3281;

    // 0x1428e2c8f: mov rcx, r13
    rcx = v3292;

    // 0x1428e2c96: mov r8, r13
    r8 = v3292;

    // 0x1428e2ccf: mov r15, rdx
    r15 = v3230;

    // 0x1428e2cd2: xor r15, r11
    r15 = v3359;

    // 0x1428e2cd9: mov rcx, r15
    rcx = v3381;

    // 0x1428e2ce0: mov r12, r15
    r12 = v3381;

    // 0x1428e2d08: or r9b, al
    r9 = t40;

    // 0x1428e2d0d: or rcx, r14
    rcx = v3352;

    // 0x1428e2d23: mov r14, rdx
    r14 = v3230;

    // 0x1428e2d26: xor r14, r11
    r14 = v3478;

    // 0x1428e2d2d: mov rcx, r14
    rcx = v3489;

    // 0x1428e2d34: mov r15, r14
    r15 = v3489;

    // 0x1428e2d70: movzx ecx, r9b
    rcx = t41;

    // 0x1428e2d74: or rcx, rax
    rcx = t42;

    // 0x1428e2d7e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2885;

    // 0x1428e2d82: mov r8, rbx
    r8 = v2839;

    // 0x1428e2d89: imul r14, rcx
    r14 = t43;

    // 0x1428e2d9a: mov r15, qword ptr [rbp - 0x50]
    r15 = v2807;

    // 0x1428e2dac: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x1428e2dba: mov rcx, r9
    rcx = v3597;

    // 0x1428e2dbd: sub r11, r14
    r11 = t44;

    // 0x1428e2dc0: imul r11, r13
    r11 = v3644;

    // 0x1428e2dfe: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x1428e2e05: add rcx, rdx
    rcx = t45;

    // 0x1428e2e0c: sub rcx, r14
    rcx = t46;

    // 0x1428e2e0f: sub rcx, r11
    rcx = t47;

    // 0x1428e2e12: add r14, r12
    r14 = t48;

    // 0x1428e2e15: add r14, r11
    r14 = t49;

    // 0x1428e2e2e: mov rdi, r15
    rdi = v3616;

    // 0x1428e2e44: mov r15, r11
    r15 = v3809;

    // 0x1428e2e8d: mov r9, rax
    r9 = v3687;

    // 0x1428e2e94: mov rcx, rsi
    rcx = v3902;

    // 0x1428e2ebc: add r14, rsi
    r14 = v3921;

    // 0x1428e2ed7: mov r14, rdx
    r14 = v3726;

    // 0x1428e2eda: sub r14, r10
    r14 = t50;

    // 0x1428e2edd: add r14, rsi
    r14 = t51;

    // 0x1428e2efe: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3579;

    // 0x1428e2f05: imul r15, rcx
    r15 = t52;

    // 0x1428e2f0c: sub rsi, r15
    rsi = t53;

    // 0x1428e2f0f: mov rdx, r13
    rdx = v3626;

    // 0x1428e2f12: imul rsi, r13
    rsi = v4059;

    // 0x1428e2f16: sub r14, r11
    r14 = t54;

    // 0x1428e2f19: sub r14, r15
    r14 = t55;

    // 0x1428e2f1c: sub r14, rsi
    r14 = t56;

    // 0x1428e2f29: add r13, r14
    r13 = t57;

    // 0x1428e2f2f: add r11, r15
    r11 = t58;

    // 0x1428e2f32: add r11, rsi
    r11 = t59;

    // 0x1428e2f39: add r11, r13
    r11 = v4123;

    // 0x1428e2f5a: mov r15, rcx
    r15 = v4045;

    // 0x1428e2f5d: imul r14, rcx
    r14 = t60;

    // 0x1428e2f64: sub rsi, r14
    rsi = t61;

    // 0x1428e2f6a: add rax, r14
    rax = t62;

    // 0x1428e2f6d: imul rsi, rdx
    rsi = v4178;

    // 0x1428e2f71: add rax, rsi
    rax = t63;

    // 0x1428e2f85: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1428e2f8c: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1428e2fcb: imul r8, r15
    r8 = t64;

    // 0x1428e2fdf: sub r14, r8
    r14 = t65;

    // 0x1428e2fec: add r15, r14
    r15 = t66;

    // 0x1428e2ff5: imul r15, rdx
    r15 = v4336;

    // 0x1428e2ff9: mov r10, rdx
    r10 = v4067;

    // 0x1428e2ffc: sub rsi, r15
    rsi = t67;

    // 0x1428e2fff: sub rsi, r8
    rsi = t68;

    // 0x1428e3002: add rax, r8
    rax = t69;

    // 0x1428e3005: add rax, r15
    rax = t70;

    // 0x1428e3013: add rax, rsi
    rax = v4390;

    // 0x1428e3027: add rax, qword ptr [rcx + 8]
    rax = t71;

    // 0x1428e3032: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3211;

    // 0x1428e3039: mov rsi, rbx
    rsi = v4453;

    // 0x1428e304a: mov rax, rsi
    rax = v4457;

    // 0x1428e3050: mov rcx, rax
    rcx = v4468;

    // 0x1428e3067: mov rdx, rbx
    rdx = v4453;

    // 0x1428e30a7: add rax, rcx
    rax = v4473;

    // 0x1428e30b0: mov rbx, rax
    rbx = v4590;

    // 0x1428e30c1: add rcx, rcx
    rcx = v4631;

    // 0x1428e30c9: lea r15, [rax + rdx]
    r15 = v4646;

    // 0x1428e30dd: add rcx, rax
    rcx = v4590;

    // 0x1428e311d: mov rax, qword ptr [rbp - 0x10]
    rax = v3707;

    // 0x1428e3124: imul rax, r10
    rax = v4787;

    // 0x1428e3128: mov rsi, r10
    rsi = v4364;

    // 0x1428e313c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2845;

    // 0x1428e3143: xor rdx, rax
    rdx = t72;

    // 0x1428e3146: imul rdx, rax
    rdx = t73;

    // 0x1428e314a: mov rcx, rdx
    rcx = v4831;

    // 0x1428e314d: shr rcx, 0x3c
    rcx = t74;

    // 0x1428e3151: mov rbx, rdx
    rbx = v4831;

    // 0x1428e3154: shr rbx, 0x20
    rbx = t75;

    // 0x1428e3158: shr rbx, cl
    rbx = t76;

    // 0x1428e315b: xor rbx, rdx
    rbx = t77;

    // 0x1428e315e: imul rbx, rax
    rbx = t78;

    // 0x1428e3162: xor rbx, qword ptr [rbp - 0x38]
    rbx = t79;

    // 0x1428e3177: add rax, rbx
    rax = t80;

    // 0x1428e317c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3187;

    // 0x1428e3180: or rdx, qword ptr [rbp - 0x18]
    rdx = t81;

    // 0x1428e3184: sete cl
    rcx = t82;

    // 0x1428e3187: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2992;

    // 0x1428e318b: and edi, ecx
    rdi = t83;

    // 0x1428e319b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3230;

    // 0x1428e31a2: xor r10, rdx
    r10 = v4938;

    // 0x1428e31a9: mov rcx, r10
    rcx = v4949;

    // 0x1428e31b0: mov rbx, r10
    rbx = v4949;

    // 0x1428e31cf: imul rax, rdi
    rax = t84;

    // 0x1428e31d3: mov rcx, rbx
    rcx = v4989;

    // 0x1428e31d6: sub rcx, rax
    rcx = t85;

    // 0x1428e31e3: add rdx, rcx
    rdx = t86;

    // 0x1428e31f0: mov r9, qword ptr [rbp - 0x68]
    r9 = v3726;

    // 0x1428e31f4: mov rbx, r9
    rbx = v5033;

    // 0x1428e31f7: xor rbx, r10
    rbx = t87;

    // 0x1428e31fa: imul rbx, r10
    rbx = t88;

    // 0x1428e31fe: mov rcx, rbx
    rcx = v5044;

    // 0x1428e3201: shr rcx, 0x3c
    rcx = t89;

    // 0x1428e3205: mov r8, rbx
    r8 = v5044;

    // 0x1428e3208: shr r8, 0x20
    r8 = t90;

    // 0x1428e320c: shr r8, cl
    r8 = t91;

    // 0x1428e3219: mov r12, r9
    r12 = v5033;

    // 0x1428e321c: xor r12, r15
    r12 = t92;

    // 0x1428e321f: imul r12, r15
    r12 = t93;

    // 0x1428e3223: mov rcx, r12
    rcx = v5084;

    // 0x1428e3226: shr rcx, 0x3c
    rcx = t94;

    // 0x1428e322a: mov rdi, r12
    rdi = v5084;

    // 0x1428e322d: shr rdi, 0x20
    rdi = t95;

    // 0x1428e3231: shr rdi, cl
    rdi = t96;

    // 0x1428e3234: xor r8, rbx
    r8 = t97;

    // 0x1428e3237: imul r8, r10
    r8 = t98;

    // 0x1428e323b: xor rdi, r12
    rdi = t99;

    // 0x1428e323e: imul rdi, r15
    rdi = t100;

    // 0x1428e3242: xor r8, rdi
    r8 = t101;

    // 0x1428e324f: xor r10, r8
    r10 = t102;

    // 0x1428e325c: mov rbx, r9
    rbx = v5033;

    // 0x1428e325f: xor rbx, r8
    rbx = t103;

    // 0x1428e3262: imul rbx, r8
    rbx = t104;

    // 0x1428e3266: mov rcx, rbx
    rcx = v5162;

    // 0x1428e3269: shr rcx, 0x3c
    rcx = t105;

    // 0x1428e326d: mov r15, rbx
    r15 = v5162;

    // 0x1428e3270: shr r15, 0x20
    r15 = t106;

    // 0x1428e3274: shr r15, cl
    r15 = t107;

    // 0x1428e3277: xor r15, rbx
    r15 = t108;

    // 0x1428e327a: imul r15, r8
    r15 = t109;

    // 0x1428e327e: xor r15, rdi
    r15 = t110;

    // 0x1428e328b: xor rcx, r15
    rcx = t111;

    // 0x1428e328e: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v5023;

    // 0x1428e3298: or rcx, r10
    rcx = t112;

    // 0x1428e32a2: sete bl
    rbx = t113;

    // 0x1428e32af: mov r10, r9
    r10 = v5033;

    // 0x1428e32b2: xor r10, r8
    r10 = t114;

    // 0x1428e32b5: imul r10, r8
    r10 = t115;

    // 0x1428e32b9: mov rcx, r10
    rcx = v5260;

    // 0x1428e32bc: shr rcx, 0x3c
    rcx = t116;

    // 0x1428e32c0: mov r15, r10
    r15 = v5260;

    // 0x1428e32c3: shr r15, 0x20
    r15 = t117;

    // 0x1428e32c7: shr r15, cl
    r15 = t118;

    // 0x1428e32ca: xor r15, r10
    r15 = t119;

    // 0x1428e32cd: imul r15, r8
    r15 = t120;

    // 0x1428e32d1: xor r15, rdi
    r15 = t121;

    // 0x1428e32de: xor rcx, r15
    rcx = t122;

    // 0x1428e32ed: sete cl
    rcx = t123;

    // 0x1428e32f0: and ecx, ebx
    rcx = t124;

    // 0x1428e32f2: mov r14, rcx
    r14 = v5332;

    // 0x1428e3303: mov r10, r9
    r10 = v5033;

    // 0x1428e3306: xor r10, r8
    r10 = t125;

    // 0x1428e3309: imul r10, r8
    r10 = t126;

    // 0x1428e330d: mov rcx, r10
    rcx = v5363;

    // 0x1428e3310: shr rcx, 0x3c
    rcx = t127;

    // 0x1428e3314: mov rbx, r10
    rbx = v5363;

    // 0x1428e3317: shr rbx, 0x20
    rbx = t128;

    // 0x1428e331b: shr rbx, cl
    rbx = t129;

    // 0x1428e331e: xor rbx, r10
    rbx = t130;

    // 0x1428e3321: imul rbx, r8
    rbx = t131;

    // 0x1428e3325: xor rbx, rdi
    rbx = t132;

    // 0x1428e332f: add rdx, rax
    rdx = t133;

    // 0x1428e3332: mov rax, rbx
    rax = v5403;

    // 0x1428e3335: sub rax, rdx
    rax = t134;

    // 0x1428e3342: add rbx, rax
    rbx = t135;

    // 0x1428e334f: mov r10, r9
    r10 = v5033;

    // 0x1428e3352: xor r10, rdi
    r10 = t136;

    // 0x1428e3355: imul r10, rdi
    r10 = t137;

    // 0x1428e3359: mov rcx, r10
    rcx = v5460;

    // 0x1428e335c: shr rcx, 0x3c
    rcx = t138;

    // 0x1428e3360: mov rax, r10
    rax = v5460;

    // 0x1428e3363: shr rax, 0x20
    rax = t139;

    // 0x1428e3367: shr rax, cl
    rax = t140;

    // 0x1428e336a: imul rbx, r14
    rbx = t141;

    // 0x1428e336e: add rbx, rdx
    rbx = t142;

    // 0x1428e3371: xor rax, r10
    rax = t143;

    // 0x1428e3374: imul rax, rdi
    rax = t144;

    // 0x1428e3382: mov rdi, r9
    rdi = v5033;

    // 0x1428e3385: xor rdi, rdx
    rdi = t145;

    // 0x1428e3388: imul rdi, rdx
    rdi = t146;

    // 0x1428e338c: mov rcx, rdi
    rcx = v5523;

    // 0x1428e338f: shr rcx, 0x3c
    rcx = t147;

    // 0x1428e3393: mov r10, rdi
    r10 = v5523;

    // 0x1428e3396: shr r10, 0x20
    r10 = t148;

    // 0x1428e339a: shr r10, cl
    r10 = t149;

    // 0x1428e339d: xor r10, rdi
    r10 = t150;

    // 0x1428e33a0: imul r10, rdx
    r10 = t151;

    // 0x1428e33a4: mov r15, qword ptr [rbp - 0x50]
    r15 = v2807;

    // 0x1428e33ab: mov r8, rsi
    r8 = v4799;

    // 0x1428e33c6: sub rdx, rbx
    rdx = t152;

    // 0x1428e33c9: imul rdx, rcx
    rdx = v5600;

    // 0x1428e33d1: xor r10, rax
    r10 = t153;

    // 0x1428e33e3: sete dl
    rdx = t154;

    // 0x1428e33e6: mov r14d, edx
    r14 = t155;

    // 0x1428e33f9: mov rdi, r9
    rdi = v5033;

    // 0x1428e33fc: xor rdi, rdx
    rdi = t156;

    // 0x1428e33ff: imul rdi, rdx
    rdi = t157;

    // 0x1428e3403: mov rcx, rdi
    rcx = v5670;

    // 0x1428e3406: shr rcx, 0x3c
    rcx = t158;

    // 0x1428e340a: mov r10, rdi
    r10 = v5670;

    // 0x1428e340d: shr r10, 0x20
    r10 = t159;

    // 0x1428e3411: shr r10, cl
    r10 = t160;

    // 0x1428e3414: xor r10, rdi
    r10 = t161;

    // 0x1428e3417: imul r10, rdx
    r10 = t162;

    // 0x1428e341b: xor r10, rax
    r10 = t163;

    // 0x1428e342d: sete dl
    rdx = t164;

    // 0x1428e3430: mov r12d, edx
    r12 = t165;

    // 0x1428e3443: mov rdi, r9
    rdi = v5033;

    // 0x1428e3446: xor rdi, rdx
    rdi = t166;

    // 0x1428e3449: imul rdi, rdx
    rdi = t167;

    // 0x1428e344d: mov rcx, rdi
    rcx = v5757;

    // 0x1428e3450: shr rcx, 0x3c
    rcx = t168;

    // 0x1428e3454: mov r10, rdi
    r10 = v5757;

    // 0x1428e3457: shr r10, 0x20
    r10 = t169;

    // 0x1428e345b: shr r10, cl
    r10 = t170;

    // 0x1428e345e: xor r10, rdi
    r10 = t171;

    // 0x1428e3461: imul r10, rdx
    r10 = t172;

    // 0x1428e3465: mov ecx, r14d
    rcx = t155;

    // 0x1428e3468: and cl, r12b
    rcx = t173;

    // 0x1428e346e: and r12b, cl
    r12 = t174;

    // 0x1428e3471: xor r10, rax
    r10 = t175;

    // 0x1428e3490: sete dl
    rdx = t176;

    // 0x1428e3493: mov r13d, edx
    r13 = t177;

    // 0x1428e34a6: mov rdx, r9
    rdx = v5033;

    // 0x1428e34a9: xor rdx, rdi
    rdx = t178;

    // 0x1428e34ac: imul rdx, rdi
    rdx = t179;

    // 0x1428e34b0: mov rcx, rdx
    rcx = v5868;

    // 0x1428e34b3: shr rcx, 0x3c
    rcx = t180;

    // 0x1428e34b7: mov r10, rdx
    r10 = v5868;

    // 0x1428e34ba: mov rsi, rdx
    rsi = v5868;

    // 0x1428e34bd: shr r10, 0x20
    r10 = t181;

    // 0x1428e34c1: shr r10, cl
    r10 = t182;

    // 0x1428e34c4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1428e34cb: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1428e34d2: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1428e34f2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3771;

    // 0x1428e34f6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3790;

    // 0x1428e34ff: xor r10, rsi
    r10 = t183;

    // 0x1428e3502: imul r10, rdi
    r10 = t184;

    // 0x1428e3506: xor r10, rax
    r10 = t185;

    // 0x1428e350d: mov rdi, r10
    rdi = v5976;

    // 0x1428e3510: sub rdi, rbx
    rdi = t186;

    // 0x1428e3513: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5608;

    // 0x1428e3517: sub rdi, rsi
    rdi = t187;

    // 0x1428e3524: mov r10, rdx
    r10 = v5914;

    // 0x1428e3527: xor r10, r9
    r10 = t188;

    // 0x1428e352a: imul r10, r9
    r10 = t189;

    // 0x1428e352e: mov rcx, r10
    rcx = v6025;

    // 0x1428e3531: shr rcx, 0x3c
    rcx = t190;

    // 0x1428e3535: mov rax, r10
    rax = v6025;

    // 0x1428e3538: shr rax, 0x20
    rax = t191;

    // 0x1428e353c: shr rax, cl
    rax = t192;

    // 0x1428e3549: add r14, rdi
    r14 = t193;

    // 0x1428e354c: xor rax, r10
    rax = t194;

    // 0x1428e354f: imul rax, r9
    rax = t195;

    // 0x1428e355d: mov r10, rdx
    r10 = v5914;

    // 0x1428e3560: xor r10, rdi
    r10 = t196;

    // 0x1428e3563: imul r10, rdi
    r10 = t197;

    // 0x1428e3567: mov rcx, r10
    rcx = v6086;

    // 0x1428e356a: shr rcx, 0x3c
    rcx = t198;

    // 0x1428e356e: mov r9, r10
    r9 = v6086;

    // 0x1428e3571: shr r9, 0x20
    r9 = t199;

    // 0x1428e3575: shr r9, cl
    r9 = t200;

    // 0x1428e3578: xor r9, r10
    r9 = t201;

    // 0x1428e357b: imul r9, rdi
    r9 = t202;

    // 0x1428e357f: movzx ecx, r12b
    rcx = t203;

    // 0x1428e3583: and ecx, r13d
    rcx = t204;

    // 0x1428e358a: imul r14, rcx
    r14 = t205;

    // 0x1428e3591: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3900;

    // 0x1428e359b: lea rdi, [rsi + r14]
    rdi = t206;

    // 0x1428e35a6: lea r10, [rbx + rdi]
    r10 = t207;

    // 0x1428e35aa: neg r10
    r10 = t208;

    // 0x1428e35b8: xor r9, rax
    r9 = t209;

    // 0x1428e35c7: xor rsi, r9
    rsi = t210;

    // 0x1428e35d1: sete cl
    rcx = t211;

    // 0x1428e35d4: mov r15, rcx
    r15 = v6238;

    // 0x1428e35e8: mov r13, rdx
    r13 = v5914;

    // 0x1428e35eb: xor r13, rdi
    r13 = t212;

    // 0x1428e35ee: imul r13, rdi
    r13 = t213;

    // 0x1428e35f2: mov rcx, r13
    rcx = v6264;

    // 0x1428e35f5: shr rcx, 0x3c
    rcx = t214;

    // 0x1428e35f9: mov r9, r13
    r9 = v6264;

    // 0x1428e35fc: shr r9, 0x20
    r9 = t215;

    // 0x1428e3600: shr r9, cl
    r9 = t216;

    // 0x1428e3603: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4532;

    // 0x1428e3607: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4575;

    // 0x1428e3613: xor r9, r13
    r9 = t217;

    // 0x1428e3616: imul r9, rdi
    r9 = t218;

    // 0x1428e361a: xor r9, rax
    r9 = t219;

    // 0x1428e3629: xor rdi, r9
    rdi = t220;

    // 0x1428e3630: sete cl
    rcx = t221;

    // 0x1428e3633: mov r12d, ecx
    r12 = t222;

    // 0x1428e3643: mov r9, rdx
    r9 = v5914;

    // 0x1428e3646: xor r9, rdi
    r9 = t223;

    // 0x1428e3649: imul r9, rdi
    r9 = t224;

    // 0x1428e364d: mov rcx, r9
    rcx = v6381;

    // 0x1428e3650: shr rcx, 0x3c
    rcx = t225;

    // 0x1428e3654: mov r13, r9
    r13 = v6381;

    // 0x1428e3657: shr r13, 0x20
    r13 = t226;

    // 0x1428e365b: shr r13, cl
    r13 = t227;

    // 0x1428e366c: xor r13, r9
    r13 = t228;

    // 0x1428e366f: imul r13, rdi
    r13 = t229;

    // 0x1428e3673: mov esi, r15d
    rsi = t230;

    // 0x1428e3676: and sil, r12b
    rsi = t231;

    // 0x1428e3679: and sil, r8b
    rsi = t232;

    // 0x1428e367c: xor r13, rax
    r13 = t233;

    // 0x1428e368b: xor rdi, r13
    rdi = t234;

    // 0x1428e3695: sete cl
    rcx = t235;

    // 0x1428e3698: mov r15d, ecx
    r15 = t236;

    // 0x1428e36ab: xor rdx, rdi
    rdx = t237;

    // 0x1428e36ae: imul rdx, rdi
    rdx = t238;

    // 0x1428e36b2: mov rcx, rdx
    rcx = v6502;

    // 0x1428e36b5: shr rcx, 0x3c
    rcx = t239;

    // 0x1428e36b9: mov r11, rdx
    r11 = v6502;

    // 0x1428e36bc: shr r11, 0x20
    r11 = t240;

    // 0x1428e36c0: shr r11, cl
    r11 = t241;

    // 0x1428e36cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v4206;

    // 0x1428e36d1: mov r9, qword ptr [rbp - 0x80]
    r9 = v4259;

    // 0x1428e36d9: xor r11, rdx
    r11 = t242;

    // 0x1428e36dc: imul r11, rdi
    r11 = t243;

    // 0x1428e36e0: xor r11, rax
    r11 = t244;

    // 0x1428e36e7: mov rax, r11
    rax = v6559;

    // 0x1428e36ea: sub rax, rbx
    rax = t245;

    // 0x1428e36ed: sub rax, qword ptr [rbp - 0x18]
    rax = t246;

    // 0x1428e36f1: sub rax, r14
    rax = t247;

    // 0x1428e36f4: sub rax, r10
    rax = v6595;

    // 0x1428e3701: add r13, rax
    r13 = t248;

    // 0x1428e370e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3211;

    // 0x1428e3715: mov rdi, r12
    rdi = v6623;

    // 0x1428e3718: xor rdi, r9
    rdi = v6621;

    // 0x1428e371f: mov rcx, rdi
    rcx = v6634;

    // 0x1428e3726: mov rdx, rdi
    rdx = v6634;

    // 0x1428e373d: mov rax, r12
    rax = v6623;

    // 0x1428e3740: xor rax, rdi
    rax = v6670;

    // 0x1428e3747: mov rcx, rax
    rcx = v6681;

    // 0x1428e374e: mov r11, rax
    r11 = v6681;

    // 0x1428e3791: mov rdi, r12
    rdi = v6623;

    // 0x1428e3794: xor rdi, rsi
    rdi = v6775;

    // 0x1428e379b: mov rcx, rdi
    rcx = v6786;

    // 0x1428e37a2: mov r9, rdi
    r9 = v6786;

    // 0x1428e37d9: mov r11, r12
    r11 = v6623;

    // 0x1428e37dc: mov r15, r12
    r15 = v6623;

    // 0x1428e37df: xor r11, rsi
    r11 = v6859;

    // 0x1428e37e6: mov rcx, r11
    rcx = v6872;

    // 0x1428e37ed: mov r9, r11
    r9 = v6872;

    // 0x1428e3801: mov r8, qword ptr [rbp - 0x128]
    r8 = v4413;

    // 0x1428e3808: mov r12, qword ptr [rbp - 0x10]
    r12 = v4801;

    // 0x1428e3838: mov rsi, r15
    rsi = v6863;

    // 0x1428e383b: xor rsi, r8
    rsi = v6955;

    // 0x1428e3842: mov rcx, rsi
    rcx = v6966;

    // 0x1428e3849: mov r15, rsi
    r15 = v6966;

    // 0x1428e3863: mov rax, r15
    rax = v7020;

    // 0x1428e3866: sub rax, rbx
    rax = t249;

    // 0x1428e3869: sub rax, qword ptr [rbp - 0x18]
    rax = t250;

    // 0x1428e386d: sub rax, r14
    rax = t251;

    // 0x1428e3870: sub rax, r10
    rax = v7045;

    // 0x1428e3873: sub rax, r13
    rax = v7053;

    // 0x1428e3880: add rdx, rax
    rdx = t252;

    // 0x1428e3883: add rbx, qword ptr [rbp - 0x48]
    rbx = t253;

    // 0x1428e3887: add rbx, qword ptr [rbp - 0xe8]
    rbx = t254;

    // 0x1428e388e: add rbx, r10
    rbx = v7087;

    // 0x1428e3891: add rbx, r13
    rbx = v7095;

    // 0x1428e389e: add rax, rbx
    rax = t255;

    // 0x1428e38a5: add rax, rdx
    rax = v7113;

    // 0x1428e38ac: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3579;

    // 0x1428e38b3: mov r9, qword ptr [rbp - 0x40]
    r9 = v5332;

    // 0x1428e38b7: or rdx, r9
    rdx = t256;

    // 0x1428e38ba: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4434;

    // 0x1428e38c1: imul rdx, rdi
    rdx = t257;

    // 0x1428e38cf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x1428e38d6: sub rax, rdx
    rax = t258;

    // 0x1428e38e3: add rsi, rax
    rsi = t259;

    // 0x1428e38e6: mov r11, qword ptr [rbp - 0x20]
    r11 = v6131;

    // 0x1428e38ea: mov rax, r11
    rax = v7190;

    // 0x1428e38ed: mov r14, qword ptr [rbp - 0x38]
    r14 = v5580;

    // 0x1428e38f1: or rax, r14
    rax = t260;

    // 0x1428e38f4: imul rsi, rax
    rsi = t261;

    // 0x1428e38f8: mov rax, rdi
    rax = v7155;

    // 0x1428e38fb: sub rax, rdx
    rax = t262;

    // 0x1428e38fe: sub rax, rsi
    rax = t263;

    // 0x1428e3901: mov rdi, rax
    rdi = v7217;

    // 0x1428e3904: add rsi, rdx
    rsi = t264;

    // 0x1428e3911: add rdx, rsi
    rdx = t265;

    // 0x1428e3914: mov r13, qword ptr [rbp - 0x28]
    r13 = v6187;

    // 0x1428e3918: mov rax, r13
    rax = v7245;

    // 0x1428e391b: or rax, r12
    rax = v7002;

    // 0x1428e391e: or rax, qword ptr [rbp - 0x30]
    rax = v6727;

    // 0x1428e3926: add rdx, rdi
    rdx = v7237;

    // 0x1428e3936: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3211;

    // 0x1428e393d: sub rsi, rcx
    rsi = v7277;

    // 0x1428e394d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4920;

    // 0x1428e3951: imul rsi, rdi
    rsi = t266;

    // 0x1428e395f: mov r10, rcx
    r10 = v7284;

    // 0x1428e3966: sub r10, rsi
    r10 = t267;

    // 0x1428e3969: imul r10, qword ptr [rbp - 0xb8]
    r10 = v7318;

    // 0x1428e3971: add r10, rsi
    r10 = t268;

    // 0x1428e3974: sub rdi, r10
    rdi = t269;

    // 0x1428e3977: imul rdi, r9
    rdi = t270;

    // 0x1428e397b: add rdi, r10
    rdi = t271;

    // 0x1428e397e: lea r10, [rdi + rcx]
    r10 = v7350;

    // 0x1428e3982: neg rdi
    rdi = t272;

    // 0x1428e3985: mov rsi, rdi
    rsi = v7360;

    // 0x1428e3988: sub rsi, rcx
    rsi = v7368;

    // 0x1428e398e: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4767;

    // 0x1428e3999: add rbx, rsi
    rbx = t273;

    // 0x1428e399c: add r8, rsi
    r8 = t274;

    // 0x1428e399f: imul rbx, r14
    rbx = v7391;

    // 0x1428e39a3: mov r9, r14
    r9 = v7194;

    // 0x1428e39a6: add r10, rbx
    r10 = t275;

    // 0x1428e39a9: sub r8, rbx
    r8 = t276;

    // 0x1428e39ac: sub rdi, rbx
    rdi = t277;

    // 0x1428e39af: imul r8, r11
    r8 = t278;

    // 0x1428e39b3: add r10, r8
    r10 = t279;

    // 0x1428e39b6: sub rdi, r8
    rdi = t280;

    // 0x1428e39bd: add rdi, r10
    rdi = v7441;

    // 0x1428e39c0: mov rax, qword ptr [rbp - 0xf0]
    rax = v6463;

    // 0x1428e39c7: or rax, qword ptr [rbp - 0x60]
    rax = t281;

    // 0x1428e39cb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2845;

    // 0x1428e39d2: sub rcx, rsi
    rcx = t282;

    // 0x1428e39d5: or rax, qword ptr [rbp - 0xf8]
    rax = t283;

    // 0x1428e39dc: setne al
    rax = t284;

    // 0x1428e39df: or al, byte ptr [rbp - 1]
    rax = t285;

    // 0x1428e39e2: movzx ebx, al
    rbx = t286;

    // 0x1428e39ef: add rbx, rsi
    rbx = v7478;

    // 0x1428e39f2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5929;

    // 0x1428e3a0a: mov r11, qword ptr [rbp - 0x68]
    r11 = v5916;

    // 0x1428e3a21: mov ecx, dword ptr [rbp - 0xc4]
    rcx = t287;

    // 0x1428e3a27: and ecx, dword ptr [rbp - 0x110]
    rcx = t288;

    // 0x1428e3a2d: mov eax, dword ptr [rbp - 0xc8]
    rax = t289;

    // 0x1428e3a33: and eax, dword ptr [rbp - 0xc0]
    rax = t290;

    // 0x1428e3a39: and eax, ecx
    rax = t291;

    // 0x1428e3a3b: or eax, r9d
    rax = t292;

    // 0x1428e3a3e: mov r8d, eax
    r8 = t292;

    // 0x1428e3a43: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5309;

    // 0x1428e3a4a: or rcx, qword ptr [rbp - 0x120]
    rcx = t293;

    // 0x1428e3a51: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x1428e3a58: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7125;

    // 0x1428e3a64: setne al
    rax = t294;

    // 0x1428e3a74: mov dl, byte ptr [rbp - 2]
    rdx = t295;

    // 0x1428e3a77: or dl, byte ptr [rbp - 3]
    rdx = t296;

    // 0x1428e3a7a: or dl, byte ptr [rbp - 4]
    rdx = t297;

    // 0x1428e3a7d: or sil, dl
    rsi = t298;

    // 0x1428e3a80: movzx edx, sil
    rdx = t299;

    // 0x1428e3a84: and eax, edx
    rax = t300;

    // 0x1428e3a86: or eax, r8d
    rax = t301;

    // 0x1428e3a89: mov rsi, rax
    rsi = v7703;

    // 0x1428e3a8c: imul rsi, r11
    rsi = t302;

    // 0x1428e3a90: mul r14
    rax = t303;
    rdx = t304;

    // 0x1428e3a93: mov r9, rax
    r9 = v7716;

    // 0x1428e3a96: or rdx, rsi
    rdx = t305;

    // 0x1428e3a99: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3900;

    // 0x1428e3aa0: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x1428e3aa7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3860;

    // 0x1428e3aae: sub rsi, r9
    rsi = t306;

    // 0x1428e3ab1: mov r10, qword ptr [rbp - 0x150]
    r10 = v3881;

    // 0x1428e3ab8: sbb r10, rdx
    r10 = t307;

    // 0x1428e3ac3: mov ecx, dword ptr [rbp - 0xbc]
    rcx = t308;

    // 0x1428e3acc: mov rax, qword ptr [rbp - 0x100]
    rax = v6238;

    // 0x1428e3ad3: and eax, dword ptr [rbp - 0x70]
    rax = t309;

    // 0x1428e3adb: sub r14, r9
    r14 = t310;

    // 0x1428e3ade: sbb r11, rdx
    r11 = t311;

    // 0x1428e3ae1: sub r14, rsi
    r14 = v7803;

    // 0x1428e3ae4: sbb r11, r10
    r11 = t312;

    // 0x1428e3aef: mov r8, qword ptr [rbp - 0x158]
    r8 = v3921;

    // 0x1428e3af6: add r8, r9
    r8 = t313;

    // 0x1428e3af9: adc rdx, qword ptr [rbp - 0x160]
    rdx = t314;

    // 0x1428e3b07: add r8, rsi
    r8 = v7845;

    // 0x1428e3b0a: adc rdx, r10
    rdx = t315;

    // 0x1428e3b14: add r8, r14
    r8 = v7872;

    // 0x1428e3b17: adc rdx, r11
    rdx = t316;

    // 0x1428e3b32: add rax, qword ptr [rbp - 0x98]
    rax = t317;

    // 0x1428e3b39: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4920;

    // 0x1428e3b3d: imul rax, rcx
    rax = t318;

    // 0x1428e3b41: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4989;

    // 0x1428e3b48: sub rsi, rax
    rsi = t319;

    // 0x1428e3b55: add rdx, rsi
    rdx = t320;

    // 0x1428e3b58: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3557;

    // 0x1428e3b5f: imul rdx, r8
    rdx = v7965;

    // 0x1428e3b63: add rdx, rax
    rdx = t321;

    // 0x1428e3b66: mov rax, qword ptr [rbp - 0x88]
    rax = v5403;

    // 0x1428e3b6d: sub rax, rdx
    rax = t322;

    // 0x1428e3b7a: add rsi, rax
    rsi = t323;

    // 0x1428e3b7d: mov r9, qword ptr [rbp - 0x40]
    r9 = v5332;

    // 0x1428e3b81: imul rsi, r9
    rsi = t324;

    // 0x1428e3b85: add rsi, rdx
    rsi = t325;

    // 0x1428e3b88: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5976;

    // 0x1428e3b8c: sub rdx, rsi
    rdx = t326;

    // 0x1428e3b99: add rax, rdx
    rax = t327;

    // 0x1428e3b9c: mov r10, qword ptr [rbp - 0x20]
    r10 = v6131;

    // 0x1428e3ba0: imul rax, r10
    rax = t328;

    // 0x1428e3ba4: add rax, rsi
    rax = t329;

    // 0x1428e3ba7: mov rdx, rax
    rdx = v8047;

    // 0x1428e3baa: neg rdx
    rdx = t330;

    // 0x1428e3bad: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6187;

    // 0x1428e3bb5: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6559;

    // 0x1428e3bb9: sub rsi, rax
    rsi = t331;

    // 0x1428e3bbc: sub rsi, rdx
    rsi = v8073;

    // 0x1428e3bbf: mov rdi, rsi
    rdi = v8081;

    // 0x1428e3bcc: add rsi, rdi
    rsi = t332;

    // 0x1428e3bcf: mov r11, qword ptr [rbp - 0x30]
    r11 = v6727;

    // 0x1428e3bd7: sub r15, rax
    r15 = t333;

    // 0x1428e3bda: sub r15, rdx
    r15 = v8107;

    // 0x1428e3bdd: sub r15, rsi
    r15 = v8115;

    // 0x1428e3bea: add rdi, r15
    rdi = t334;

    // 0x1428e3bed: add rax, qword ptr [rbp - 0x48]
    rax = t335;

    // 0x1428e3bf1: add rax, rdx
    rax = v8141;

    // 0x1428e3bf4: add rax, rsi
    rax = v8149;

    // 0x1428e3c01: add rdx, rax
    rdx = t336;

    // 0x1428e3c08: add rdx, rdi
    rdx = v8167;

    // 0x1428e3c1c: mov rdx, rcx
    rdx = v7947;

    // 0x1428e3c1f: imul rax, rcx
    rax = t337;

    // 0x1428e3c2d: lea rdi, [rax + rsi]
    rdi = t338;

    // 0x1428e3c31: imul rdi, r8
    rdi = v8208;

    // 0x1428e3c3f: imul rdx, r8
    rdx = t339;

    // 0x1428e3c43: sub rax, rdi
    rax = t340;

    // 0x1428e3c46: add r8, rax
    r8 = t341;

    // 0x1428e3c49: imul r8, r9
    r8 = t342;

    // 0x1428e3c4d: sub rax, r8
    rax = t343;

    // 0x1428e3c5a: add r9, rax
    r9 = t344;

    // 0x1428e3c5d: imul r9, qword ptr [rbp - 0x38]
    r9 = v8250;

    // 0x1428e3c62: sub rax, r9
    rax = t345;

    // 0x1428e3c65: add rsi, rax
    rsi = t346;

    // 0x1428e3c68: imul rsi, r10
    rsi = t347;

    // 0x1428e3c6c: sub rax, rsi
    rax = t348;

    // 0x1428e3c6f: mov r10, rax
    r10 = v8282;

    // 0x1428e3c76: sub rax, r10
    rax = v8282;

    // 0x1428e3c83: add rbx, rax
    rbx = t349;

    // 0x1428e3c8a: sub rax, rbx
    rax = v8296;

    // 0x1428e3c91: add rdx, qword ptr [rbp - 0x168]
    rdx = t350;

    // 0x1428e3c98: add rdx, rdi
    rdx = t351;

    // 0x1428e3c9b: add rdx, r8
    rdx = t352;

    // 0x1428e3c9e: add rdx, r9
    rdx = t353;

    // 0x1428e3ca1: add rdx, rsi
    rdx = t354;

    // 0x1428e3ca4: add rdx, r10
    rdx = v8362;

    // 0x1428e3ca7: add rdx, rbx
    rdx = v8370;

    // 0x1428e3caa: add rdx, rax
    rdx = v8378;

    // 0x1428e3cb7: add rax, rdx
    rax = t355;

    // 0x1428e3cba: add rax, qword ptr [rbp - 0x10]
    rax = t356;

    // 0x1428e3cbe: mov r12, r13
    r12 = v7630;

    // 0x1428e3cc8: pop rbp
    rbp = v2057;

    // 0x14042dea5: mov rsp, r12
    rsp = v8412;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7267;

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
    rax = v7461;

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
    rbx = v7526;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t357;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042deb5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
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
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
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
    *(uint8_t*)0x7fff001fee97 = t372;
    *(uint8_t*)0x7fff001fee96 = t373;
    *(uint8_t*)0x7fff001fee95 = t374;
    *(uint8_t*)0x7fff001fee94 = t375;
    *(uint8_t*)0x7fff001fee93 = t376;
    *(uint8_t*)0x7fff001fee92 = t377;
    *(uint8_t*)0x7fff001fee91 = t378;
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
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t386;
    *(uint8_t*)0x7fff001fee26 = t387;
    *(uint8_t*)0x7fff001fee25 = t388;
    *(uint8_t*)0x7fff001fee24 = t389;
    *(uint8_t*)0x7fff001fee23 = t390;
    *(uint8_t*)0x7fff001fee22 = t391;
    *(uint8_t*)0x7fff001fee21 = t392;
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
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t400;
    *(uint8_t*)0x7fff001fef3e = t401;
    *(uint8_t*)0x7fff001fef3d = t402;
    *(uint8_t*)0x7fff001fef3c = t403;
    *(uint8_t*)0x7fff001fef3b = t404;
    *(uint8_t*)0x7fff001fef3a = t405;
    *(uint8_t*)0x7fff001fef39 = t406;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t407;
    *(uint8_t*)0x7fff001fef46 = t408;
    *(uint8_t*)0x7fff001fef45 = t409;
    *(uint8_t*)0x7fff001fef44 = t410;
    *(uint8_t*)0x7fff001fef43 = t411;
    *(uint8_t*)0x7fff001fef42 = t412;
    *(uint8_t*)0x7fff001fef41 = t413;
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
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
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
    *(uint8_t*)0x7fff001fef97 = t421;
    *(uint8_t*)0x7fff001fef96 = t422;
    *(uint8_t*)0x7fff001fef95 = t423;
    *(uint8_t*)0x7fff001fef94 = t424;
    *(uint8_t*)0x7fff001fef93 = t425;
    *(uint8_t*)0x7fff001fef92 = t426;
    *(uint8_t*)0x7fff001fef91 = t427;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t428;
    *(uint8_t*)0x7fff001fef9e = t429;
    *(uint8_t*)0x7fff001fef9d = t430;
    *(uint8_t*)0x7fff001fef9c = t431;
    *(uint8_t*)0x7fff001fef9b = t432;
    *(uint8_t*)0x7fff001fef9a = t433;
    *(uint8_t*)0x7fff001fef99 = t434;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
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

    // 0x140448b8d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415cfc4a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415cfc5b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428e2ac0: push rbp
    *(uint8_t*)0x7fff001fee37 = t414;
    *(uint8_t*)0x7fff001fee36 = t415;
    *(uint8_t*)0x7fff001fee35 = t416;
    *(uint8_t*)0x7fff001fee34 = t417;
    *(uint8_t*)0x7fff001fee33 = t418;
    *(uint8_t*)0x7fff001fee32 = t419;
    *(uint8_t*)0x7fff001fee31 = t420;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428e2ad3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1428e2aea: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x7b;
    *(uint8_t*)0x7fff001fede6 = 0xe9;
    *(uint8_t*)0x7fff001fede5 = 0xd9;
    *(uint8_t*)0x7fff001fede4 = 0x5b;
    *(uint8_t*)0x7fff001fede3 = 0x65;
    *(uint8_t*)0x7fff001fede2 = 0xf3;
    *(uint8_t*)0x7fff001fede1 = 0x7;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1428e2b3d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x1428e2b86: cmp r8, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x1428e2b8c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x1428e2b94: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t443;
    *(uint8_t*)0x7fff001fee2c = t443;

    // 0x1428e2ba5: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t444;
    *(uint8_t*)0x7fff001fed56 = t445;
    *(uint8_t*)0x7fff001fed55 = t446;
    *(uint8_t*)0x7fff001fed54 = t447;
    *(uint8_t*)0x7fff001fed53 = t448;
    *(uint8_t*)0x7fff001fed52 = t449;
    *(uint8_t*)0x7fff001fed51 = t450;
    *(uint64_t*)0x7fff001fed50 = v2845;

    // 0x1428e2bce: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t451;
    *(uint8_t*)0x7fff001fedfe = t452;
    *(uint8_t*)0x7fff001fedfd = t453;
    *(uint8_t*)0x7fff001fedfc = t454;
    *(uint8_t*)0x7fff001fedfb = t455;
    *(uint8_t*)0x7fff001fedfa = t456;
    *(uint8_t*)0x7fff001fedf9 = t457;
    *(uint64_t*)0x7fff001fedf8 = v2973;

    // 0x1428e2bdf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t458;
    *(uint8_t*)0x7fff001fee1e = t459;
    *(uint8_t*)0x7fff001fee1d = t460;
    *(uint8_t*)0x7fff001fee1c = t461;
    *(uint8_t*)0x7fff001fee1b = t462;
    *(uint8_t*)0x7fff001fee1a = t463;
    *(uint8_t*)0x7fff001fee19 = t464;
    *(uint64_t*)0x7fff001fee18 = v3093;

    // 0x1428e2be7: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t465;
    *(uint8_t*)0x7fff001fee2d = t465;

    // 0x1428e2c17: mov r9d, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x1428e2c2d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t467;
    *(uint8_t*)0x7fff001fedf6 = t468;
    *(uint8_t*)0x7fff001fedf5 = t469;
    *(uint8_t*)0x7fff001fedf4 = t470;
    *(uint8_t*)0x7fff001fedf3 = t471;
    *(uint8_t*)0x7fff001fedf2 = t472;
    *(uint8_t*)0x7fff001fedf1 = t473;
    *(uint64_t*)0x7fff001fedf0 = v3187;

    // 0x1428e2c34: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t474;
    *(uint8_t*)0x7fff001fee2e = t474;

    // 0x1428e2c3f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3211;

    // 0x1428e2c74: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1428e2cc8: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3230;

    // 0x1428e2cf4: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3339;

    // 0x1428e2d13: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x1428e2d52: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e2d5f: mov dword ptr [rbp - 0xcc], r11d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x1428e2d69: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3557;

    // 0x1428e2d70: movzx ecx, r9b
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x1428e2d77: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v3579;

    // 0x1428e2d9e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb696ea6ec25c0fc;

    // 0x1428e2dce: cmp r15, r9
    *(bytes<0>*)<sym> = 0xf7388d60c3c446c3;

    // 0x1428e2dd1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1428e2de1: cmp r15, r9
    *(bytes<0>*)<sym> = 0xf7388d60c3c446c4;

    // 0x1428e2dfa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3707;

    // 0x1428e2e08: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v3726;

    // 0x1428e2e18: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t491;
    *(uint8_t*)0x7fff001fee0e = t492;
    *(uint8_t*)0x7fff001fee0d = t493;
    *(uint8_t*)0x7fff001fee0c = t494;
    *(uint8_t*)0x7fff001fee0b = t495;
    *(uint8_t*)0x7fff001fee0a = t496;
    *(uint8_t*)0x7fff001fee09 = t497;
    *(uint64_t*)0x7fff001fee08 = v3771;

    // 0x1428e2e20: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3790;

    // 0x1428e2e47: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x97;
    *(uint8_t*)0x7fff001fecf6 = 0xa4;
    *(uint8_t*)0x7fff001fecf5 = 0xe7;
    *(uint8_t*)0x7fff001fecf4 = 0x6a;
    *(uint8_t*)0x7fff001fecf3 = 0xa8;
    *(uint8_t*)0x7fff001fecf2 = 0x68;
    *(uint8_t*)0x7fff001fecf1 = 0xe9;
    *(uint64_t*)0x7fff001fecf0 = v3809;

    // 0x1428e2e72: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x40;
    *(uint8_t*)0x7fff001fecee = 0xc0;
    *(uint8_t*)0x7fff001feced = 0xe2;
    *(uint8_t*)0x7fff001fecec = 0xa8;
    *(uint8_t*)0x7fff001feceb = 0xfd;
    *(uint8_t*)0x7fff001fecea = 0x5b;
    *(uint8_t*)0x7fff001fece9 = 0x85;
    *(uint64_t*)0x7fff001fece8 = v3860;

    // 0x1428e2e86: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v3881;

    // 0x1428e2eaa: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x9;
    *(uint8_t*)0x7fff001fecde = 0xad;
    *(uint8_t*)0x7fff001fecdd = 0xa0;
    *(uint8_t*)0x7fff001fecdc = 0x89;
    *(uint8_t*)0x7fff001fecdb = 0xb8;
    *(uint8_t*)0x7fff001fecda = 0xcb;
    *(uint8_t*)0x7fff001fecd9 = 0x90;
    *(uint64_t*)0x7fff001fecd8 = v3921;

    // 0x1428e2eb5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3940;

    // 0x1428e2ebf: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3959;

    // 0x1428e2ec6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3978;

    // 0x1428e2f74: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t498;
    *(uint8_t*)0x7fff001fee06 = t499;
    *(uint8_t*)0x7fff001fee05 = t500;
    *(uint8_t*)0x7fff001fee04 = t501;
    *(uint8_t*)0x7fff001fee03 = t502;
    *(uint8_t*)0x7fff001fee02 = t503;
    *(uint8_t*)0x7fff001fee01 = t504;
    *(uint64_t*)0x7fff001fee00 = v4206;

    // 0x1428e2f93: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v4236;

    // 0x1428e2faa: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v4259;

    // 0x1428e3008: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3900;

    // 0x1428e3016: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t505;
    *(uint8_t*)0x7fff001fed0e = t506;
    *(uint8_t*)0x7fff001fed0d = t507;
    *(uint8_t*)0x7fff001fed0c = t508;
    *(uint8_t*)0x7fff001fed0b = t509;
    *(uint8_t*)0x7fff001fed0a = t510;
    *(uint8_t*)0x7fff001fed09 = t511;
    *(uint64_t*)0x7fff001fed08 = v4413;

    // 0x1428e302b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t512;
    *(uint8_t*)0x7fff001fecfe = t513;
    *(uint8_t*)0x7fff001fecfd = t514;
    *(uint8_t*)0x7fff001fecfc = t515;
    *(uint8_t*)0x7fff001fecfb = t516;
    *(uint8_t*)0x7fff001fecfa = t517;
    *(uint8_t*)0x7fff001fecf9 = t518;
    *(uint64_t*)0x7fff001fecf8 = v4434;

    // 0x1428e308b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4532;

    // 0x1428e30a3: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4575;

    // 0x1428e30f6: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e3100: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e3116: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0xeb;
    *(uint8_t*)0x7fff001fed06 = 0x4b;
    *(uint8_t*)0x7fff001fed05 = 0x40;
    *(uint8_t*)0x7fff001fed04 = 0x64;
    *(uint8_t*)0x7fff001fed03 = 0x2f;
    *(uint8_t*)0x7fff001fed02 = 0x32;
    *(uint8_t*)0x7fff001fed01 = 0x5f;
    *(uint64_t*)0x7fff001fed00 = v4767;

    // 0x1428e312e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4801;

    // 0x1428e3166: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t519;
    *(uint8_t*)0x7fff001fed9e = t520;
    *(uint8_t*)0x7fff001fed9d = t521;
    *(uint8_t*)0x7fff001fed9c = t522;
    *(uint8_t*)0x7fff001fed9b = t523;
    *(uint8_t*)0x7fff001fed9a = t524;
    *(uint8_t*)0x7fff001fed99 = t525;
    *(uint64_t*)0x7fff001fed98 = v4871;

    // 0x1428e318b: and edi, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x1428e318d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v4920;

    // 0x1428e31c8: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x3c;
    *(uint8_t*)0x7fff001feda6 = 0xfa;
    *(uint8_t*)0x7fff001feda5 = 0xc;
    *(uint8_t*)0x7fff001feda4 = 0x55;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0x5b;
    *(uint8_t*)0x7fff001feda1 = 0x28;
    *(uint64_t*)0x7fff001feda0 = v4989;

    // 0x1428e329b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t534;
    *(uint8_t*)0x7fff001fed16 = t535;
    *(uint8_t*)0x7fff001fed15 = t536;
    *(uint8_t*)0x7fff001fed14 = t537;
    *(uint8_t*)0x7fff001fed13 = t538;
    *(uint8_t*)0x7fff001fed12 = t539;
    *(uint8_t*)0x7fff001fed11 = t540;
    *(uint64_t*)0x7fff001fed10 = v5229;

    // 0x1428e32e1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t541;
    *(uint8_t*)0x7fff001fed1e = t542;
    *(uint8_t*)0x7fff001fed1d = t543;
    *(uint8_t*)0x7fff001fed1c = t544;
    *(uint8_t*)0x7fff001fed1b = t545;
    *(uint8_t*)0x7fff001fed1a = t546;
    *(uint8_t*)0x7fff001fed19 = t547;
    *(uint64_t*)0x7fff001fed18 = v5309;

    // 0x1428e32f0: and ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1428e32f5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v5332;

    // 0x1428e3328: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t556;
    *(uint8_t*)0x7fff001fedae = t557;
    *(uint8_t*)0x7fff001fedad = t558;
    *(uint8_t*)0x7fff001fedac = t559;
    *(uint8_t*)0x7fff001fedab = t560;
    *(uint8_t*)0x7fff001fedaa = t561;
    *(uint8_t*)0x7fff001feda9 = t562;
    *(uint64_t*)0x7fff001feda8 = v5403;

    // 0x1428e33ae: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4799;

    // 0x1428e33b8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5580;

    // 0x1428e33cd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v5608;

    // 0x1428e33e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x1428e33e6: mov r14d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1428e33e9: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t572;
    *(uint32_t*)0x7fff001fed6c = t571;

    // 0x1428e342a: cmp r10, rcx
    *(bytes<0>*)<sym> = t573;

    // 0x1428e3430: mov r12d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1428e3433: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t575;
    *(uint32_t*)0x7fff001fed68 = t574;

    // 0x1428e3480: cmp r10, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x1428e3493: mov r13d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1428e3496: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = t578;
    *(uint32_t*)0x7fff001fed70 = t577;

    // 0x1428e34ce: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc0;
    *(uint8_t*)0x7fff001fedee = 0x87;
    *(uint8_t*)0x7fff001feded = 0xa3;
    *(uint8_t*)0x7fff001fedec = 0x8b;
    *(uint8_t*)0x7fff001fedeb = 0xeb;
    *(uint8_t*)0x7fff001fedea = 0x3c;
    *(uint8_t*)0x7fff001fede9 = 0x57;
    *(uint64_t*)0x7fff001fede8 = v5901;

    // 0x1428e34e0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5916;

    // 0x1428e34eb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5929;

    // 0x1428e34fa: movups xmmword ptr [r8 + rcx], xmm1
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x9ada089b8cb90f0;

    // 0x1428e3509: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t579;
    *(uint8_t*)0x7fff001fedbe = t580;
    *(uint8_t*)0x7fff001fedbd = t581;
    *(uint8_t*)0x7fff001fedbc = t582;
    *(uint8_t*)0x7fff001fedbb = t583;
    *(uint8_t*)0x7fff001fedba = t584;
    *(uint8_t*)0x7fff001fedb9 = t585;
    *(uint64_t*)0x7fff001fedb8 = v5976;

    // 0x1428e357f: movzx ecx, r12b
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x1428e3583: and ecx, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x1428e3586: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t589;
    *(uint8_t*)0x7fff001fee16 = t590;
    *(uint8_t*)0x7fff001fee15 = t591;
    *(uint8_t*)0x7fff001fee14 = t592;
    *(uint8_t*)0x7fff001fee13 = t593;
    *(uint8_t*)0x7fff001fee12 = t594;
    *(uint8_t*)0x7fff001fee11 = t595;
    *(uint64_t*)0x7fff001fee10 = v6131;

    // 0x1428e359f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t596;
    *(uint8_t*)0x7fff001fed4e = t597;
    *(uint8_t*)0x7fff001fed4d = t598;
    *(uint8_t*)0x7fff001fed4c = t599;
    *(uint8_t*)0x7fff001fed4b = t600;
    *(uint8_t*)0x7fff001fed4a = t601;
    *(uint8_t*)0x7fff001fed49 = t602;
    *(uint64_t*)0x7fff001fed48 = v6164;

    // 0x1428e35b0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6187;

    // 0x1428e35ca: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t603;
    *(uint8_t*)0x7fff001fed3e = t604;
    *(uint8_t*)0x7fff001fed3d = t605;
    *(uint8_t*)0x7fff001fed3c = t606;
    *(uint8_t*)0x7fff001fed3b = t607;
    *(uint8_t*)0x7fff001fed3a = t608;
    *(uint8_t*)0x7fff001fed39 = t609;
    *(uint64_t*)0x7fff001fed38 = v6220;

    // 0x1428e35d7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6238;

    // 0x1428e362c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v6340;

    // 0x1428e3633: mov r12d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x1428e3636: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t617;

    // 0x1428e3668: mov dword ptr [rcx + r11], esi
    *(uint32_t*)0x7fff001feca0 = 0x44f4aef0;

    // 0x1428e3673: mov esi, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x1428e368e: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t619;
    *(uint8_t*)0x7fff001fed46 = t620;
    *(uint8_t*)0x7fff001fed45 = t621;
    *(uint8_t*)0x7fff001fed44 = t622;
    *(uint8_t*)0x7fff001fed43 = t623;
    *(uint8_t*)0x7fff001fed42 = t624;
    *(uint8_t*)0x7fff001fed41 = t625;
    *(uint64_t*)0x7fff001fed40 = v6463;

    // 0x1428e3698: mov r15d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1428e369b: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t627;
    *(uint32_t*)0x7fff001fed74 = t626;

    // 0x1428e36d5: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001feca7 = 0xea;
    *(uint8_t*)0x7fff001feca6 = 0x31;
    *(uint8_t*)0x7fff001feca5 = 0x9f;
    *(uint8_t*)0x7fff001feca4 = 0x77;
    *(uint8_t*)0x7fff001feca3 = 0x83;
    *(uint8_t*)0x7fff001feca2 = 0x39;
    *(uint8_t*)0x7fff001feca1 = 0x65;
    *(uint64_t*)0x7fff001feca0 = v6535;

    // 0x1428e36e3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t628;
    *(uint8_t*)0x7fff001fedb6 = t629;
    *(uint8_t*)0x7fff001fedb5 = t630;
    *(uint8_t*)0x7fff001fedb4 = t631;
    *(uint8_t*)0x7fff001fedb3 = t632;
    *(uint8_t*)0x7fff001fedb2 = t633;
    *(uint8_t*)0x7fff001fedb1 = t634;
    *(uint64_t*)0x7fff001fedb0 = v6559;

    // 0x1428e376a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6727;

    // 0x1428e3781: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e37c8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e380c: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6905;

    // 0x1428e3827: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428e38a8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v7125;

    // 0x1428e39e2: movzx ebx, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1428e3a21: mov ecx, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t571;

    // 0x1428e3a27: and ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t644;

    // 0x1428e3a2d: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t574;

    // 0x1428e3a33: and eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t645;

    // 0x1428e3a39: and eax, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1428e3a3b: or eax, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1428e3a5c: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v7632;

    // 0x1428e3a60: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t655;
    *(uint8_t*)0x7fff001fee4e = t656;
    *(uint8_t*)0x7fff001fee4d = t657;
    *(uint8_t*)0x7fff001fee4c = t658;
    *(uint8_t*)0x7fff001fee4b = t659;
    *(uint8_t*)0x7fff001fee4a = t660;
    *(uint8_t*)0x7fff001fee49 = t661;
    *(uint64_t*)0x7fff001fee48 = v7267;

    // 0x1428e3a80: movzx edx, sil
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1428e3a84: and eax, edx
    *(bytes<0>*)<sym> = t664;

    // 0x1428e3a86: or eax, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x1428e3ac3: mov ecx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t626;

    // 0x1428e3ad3: and eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t666;

    // 0x1428e3b00: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t667;
    *(uint8_t*)0x7fff001fef36 = t668;
    *(uint8_t*)0x7fff001fef35 = t669;
    *(uint8_t*)0x7fff001fef34 = t670;
    *(uint8_t*)0x7fff001fef33 = t671;
    *(uint8_t*)0x7fff001fef32 = t672;
    *(uint8_t*)0x7fff001fef31 = t673;
    *(uint64_t*)0x7fff001fef30 = v7461;

    // 0x1428e3b0d: mov qword ptr [r13 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t674;
    *(uint8_t*)0x7fff001fef96 = t675;
    *(uint8_t*)0x7fff001fef95 = t676;
    *(uint8_t*)0x7fff001fef94 = t677;
    *(uint8_t*)0x7fff001fef93 = t678;
    *(uint8_t*)0x7fff001fef92 = t679;
    *(uint8_t*)0x7fff001fef91 = t680;
    *(uint64_t*)0x7fff001fef90 = v7526;

    // 0x1428e3b1a: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t681;
    *(uint8_t*)0x7fff001fefae = t682;
    *(uint8_t*)0x7fff001fefad = t683;
    *(uint8_t*)0x7fff001fefac = t684;
    *(uint8_t*)0x7fff001fefab = t685;
    *(uint8_t*)0x7fff001fefaa = t686;
    *(uint8_t*)0x7fff001fefa9 = t687;
    *(uint64_t*)0x7fff001fefa8 = v7907;

    // 0x1428e3b21: mov qword ptr [r13 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = t688;
    *(uint8_t*)0x7fff001fefa6 = t689;
    *(uint8_t*)0x7fff001fefa5 = t690;
    *(uint8_t*)0x7fff001fefa4 = t691;
    *(uint8_t*)0x7fff001fefa3 = t692;
    *(uint8_t*)0x7fff001fefa2 = t693;
    *(uint8_t*)0x7fff001fefa1 = t694;
    *(uint64_t*)0x7fff001fefa0 = v7899;

    // 0x1428e3c0b: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v8179;

    // 0x14042dea8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14042dead;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t702;

    // 0x14042deb5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14042deb9;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t703;
    *(uint8_t*)0xeb4b40642f325fd7 = t703;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t704;
    *(uint8_t*)0xeb4b40642f325fd7 = t704;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t705;
    *(uint8_t*)0xeb4b40642f325fd7 = t705;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t706;
    *(uint8_t*)0xeb4b40642f325fd7 = t706;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t707;
    *(uint8_t*)0xeb4b40642f325fd7 = t707;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t708;
    *(uint8_t*)0xeb4b40642f325fd7 = t708;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t709;
    *(uint8_t*)0xeb4b40642f325fd7 = t709;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t710;
    *(uint8_t*)0xeb4b40642f325fd7 = t710;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t711;
    *(uint8_t*)0xeb4b40642f325fd7 = t711;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t712;
    *(uint8_t*)0xeb4b40642f325fd7 = t712;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t713;
    *(uint8_t*)0xeb4b40642f325fd7 = t713;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t714;
    *(uint8_t*)0xeb4b40642f325fd7 = t714;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t715;
    *(uint8_t*)0xeb4b40642f325fd7 = t715;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t716;
    *(uint8_t*)0xeb4b40642f325fd7 = t716;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t717;
    *(uint8_t*)0xeb4b40642f325fd7 = t717;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t718;
    *(uint8_t*)0xeb4b40642f325fd7 = t718;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t719;
    *(uint8_t*)0xeb4b40642f325fd7 = t719;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t720;
    *(uint8_t*)0xeb4b40642f325fd7 = t720;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t721;
    *(uint8_t*)0xeb4b40642f325fd7 = t721;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t722;
    *(uint8_t*)0xeb4b40642f325fd7 = t722;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t723;
    *(uint8_t*)0xeb4b40642f325fd7 = t723;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t724;
    *(uint8_t*)0xeb4b40642f325fd7 = t724;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t725;
    *(uint8_t*)0xeb4b40642f325fd7 = t725;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t726;
    *(uint8_t*)0xeb4b40642f325fd7 = t726;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t727;
    *(uint8_t*)0xeb4b40642f325fd7 = t727;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t728;
    *(uint8_t*)0xeb4b40642f325fd7 = t728;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t729;
    *(uint8_t*)0xeb4b40642f325fd7 = t729;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t730;
    *(uint8_t*)0xeb4b40642f325fd7 = t730;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t731;
    *(uint8_t*)0xeb4b40642f325fd7 = t731;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t732;
    *(uint8_t*)0xeb4b40642f325fd7 = t732;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t733;
    *(uint8_t*)0xeb4b40642f325fd7 = t733;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t734;
    *(uint8_t*)0xeb4b40642f325fd7 = t734;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t735;
    *(uint8_t*)0xeb4b40642f325fd7 = t735;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t736;
    *(uint8_t*)0xeb4b40642f325fd7 = t736;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t737;
    *(uint8_t*)0xeb4b40642f325fd7 = t737;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t738;
    *(uint8_t*)0xeb4b40642f325fd7 = t738;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t739;
    *(uint8_t*)0xeb4b40642f325fd7 = t739;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t740;
    *(uint8_t*)0xeb4b40642f325fd7 = t740;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t741;
    *(uint8_t*)0xeb4b40642f325fd7 = t741;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t742;
    *(uint8_t*)0xeb4b40642f325fd7 = t742;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t743;
    *(uint8_t*)0xeb4b40642f325fd7 = t743;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t744;
    *(uint8_t*)0xeb4b40642f325fd7 = t744;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t745;
    *(uint8_t*)0xeb4b40642f325fd7 = t745;
```
