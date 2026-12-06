# Devirtualized pseudocode — chain driver_140490505

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490505` |
| seed | `0x6f6b3830abbbe9d5` |
| insns_emulated | `4000` |
| expected_insns | `1217` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd790e0ea105ba60a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6864 |
| stmts after lifting | 2721 |
| constant-only writes before fold | 1268 |
| constant-only writes after fold  | 1268 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 606 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.78 |

## Final register state (meta.final_regs)

```
   rax = 0xb7df636e95b14a2a
   rcx = 0x48a9230e64a62d68
   rdx = 0x0
   r12 = 0x8bf326924cddcbe3
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd790e0ea105ba60c
```

## CSE common sub-expressions

```
    t1 = (v2976 >> 0x19)
    t2 = (v2998 >> 0x1a)
    t3 = (v3020 >> 0x34)
    t4 = (v3040 >> 0x33)
    t5 = zext<?>(v3060)
    t6 = zext<?>(v3074)
    t7 = zext<?>(v3082)
    t8 = zext<?>(v3093)
    t9 = zext<?>(v3098)
   t10 = zext<?>(v3106)
   t11 = zext<?>(v3115)
   t12 = zext<?>(v3118)
   t13 = zext<?>(v3127)
   t14 = zext<?>(v3135)
   t15 = zext<?>(v3138)
   t16 = concat(0x0, ((v3155 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((~(v3172) & ~(v3176)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3180)
   t19 = zext<?>(v3191)
   t20 = zext<?>(v3196)
   t21 = zext<?>(v3205)
   t22 = (v3206 << 0x1a)
   t23 = (v3128 | v3216)
   t24 = zext<?>(v3232)
   t25 = zext<?>(v3240)
   t26 = zext<?>(v3248)
   t27 = zext<?>(v3251)
   t28 = concat(0x0, ((v3271 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3275)
   t30 = concat(0x0, ((v3292 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3300)
   t32 = concat(0x0, (((~(v3317) & ~(v3321)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3325)
   t34 = zext<?>(v3334)
   t35 = concat(0x0, ((v3355 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3359)
   t37 = zext<?>(v3367)
   t38 = zext<?>(v3375)
   t39 = zext<?>(v3384)
   t40 = zext<?>(v3393)
   t41 = zext<?>(v3402)
   t42 = (v3403 << 0x34)
   t43 = (v3223 & v3418)
   t44 = (v3420 | v3411)
   t45 = (v3427 * v3451)
   t46 = (v3453 + v2053)
   t47 = zext<?>(v3921)
   t48 = zext<?>(v3924)
   t49 = (v3952 * v3925)
   t50 = (v3958 - v3954)
   t51 = (v3974 + v3954)
   t52 = (v4045 * v3925)
   t53 = (v4051 - v4047)
   t54 = (v4067 + v4047)
   t55 = (v4127 * v3925)
   t56 = (v4133 - v4129)
   t57 = (v4149 + v4129)
   t58 = (v4196 * v3925)
   t59 = (v4179 + v4204)
   t60 = (v4210 - v4217)
   t61 = (v4233 + v4225)
   t62 = (v4293 - v4204)
   t63 = (v4217 + v3733)
   t64 = (v4466 ^ v4462)
   t65 = (v4468 * v4462)
   t66 = (v4479 >> 0x3c)
   t67 = (v4488 >> 0x20)
   t68 = (v4490 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
   t69 = (v4497 ^ v4475)
   t70 = (v4514 * v4462)
   t71 = (v4527 ^ v4525)
   t72 = (v4529 * v4525)
   t73 = (v4540 >> 0x3c)
   t74 = (v4549 >> 0x20)
   t75 = (v4551 >> (zext<64>(extract<7:0>(v4542)) & 0x3f))
   t76 = (v3910 ^ v4565)
   t77 = (v4567 * v4565)
   t78 = (v4578 >> 0x3c)
   t79 = (v4587 >> 0x20)
   t80 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
   t81 = (v4558 ^ v4536)
   t82 = (v4603 * v4525)
   t83 = (v4596 ^ v4574)
   t84 = (v4614 * v4565)
   t85 = (v4621 ^ v4521)
   t86 = (v4632 ^ v4625)
   t87 = (v4643 ^ v4641)
   t88 = (v4658 * v4641)
   t89 = (v4669 >> 0x3c)
   t90 = (v4678 >> 0x20)
   t91 = (v4680 >> (zext<64>(extract<7:0>(v4671)) & 0x3f))
   t92 = (v4687 ^ v4665)
   t93 = (v4694 * v4641)
   t94 = (v4701 ^ v4521)
   t95 = (v4712 ^ v4705)
   t96 = (v4738 * v4725)
   t97 = (v4770 * v3925)
   t98 = (v4610 ^ v4521)
   t99 = (v4794 + v4772)
  t100 = (v4796 + v4776)
  t101 = (v4714 | v4634)
  t102 = concat(0x0, ((v4826 == 1) ? 0x1 : 0x0))
  t103 = (v4645 ^ v4830)
  t104 = (v4832 * v4830)
  t105 = (v4843 >> 0x3c)
  t106 = (v4852 >> 0x20)
  t107 = (v4854 >> (zext<64>(extract<7:0>(v4845)) & 0x3f))
  t108 = (v4861 ^ v4839)
  t109 = (v4868 * v4830)
  t110 = (v4875 ^ v4521)
  t111 = concat(0x0, ((v4894 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4900)
  t113 = (v4925 ^ v4921)
  t114 = (v4927 * v4921)
  t115 = (v4938 >> 0x3c)
  t116 = (v4947 >> 0x20)
  t117 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
  t118 = (v4956 ^ v4934)
  t119 = (v4972 ^ v4970)
  t120 = (v4974 * v4970)
  t121 = (v4985 >> 0x3c)
  t122 = (v4994 >> 0x20)
  t123 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
  t124 = (v4963 * v4921)
  t125 = (v5003 ^ v4981)
  t126 = (v5014 * v4970)
  t127 = (v5025 * v4908)
  t128 = (v4772 - v5027)
  t129 = (v5072 + v5064)
  t130 = (v5021 ^ v5010)
  t131 = concat(0x2, ((v5103 == 1) ? 0x1 : 0x0))
  t132 = (v5128 ^ v5126)
  t133 = (v5130 * v5126)
  t134 = (v5141 >> 0x3c)
  t135 = (v5150 >> 0x20)
  t136 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t137 = (v5159 ^ v5137)
  t138 = (v5181 * v5126)
  t139 = (v5188 ^ v5010)
  t140 = concat(extract<63:8>(v5192), ((v5207 == 1) ? 0x1 : 0x0))
  t141 = (v5217 ^ v5215)
  t142 = (v5219 * v5215)
  t143 = (v5230 >> 0x3c)
  t144 = (v5239 >> 0x20)
  t145 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
  t146 = (v5248 ^ v5226)
  t147 = (v5255 * v5215)
  t148 = (v5262 ^ v5010)
  t149 = concat(extract<63:8>(v5266), ((v5281 == 1) ? 0x1 : 0x0))
  t150 = (v5295 ^ v5293)
  t151 = (v5297 * v5293)
  t152 = (v5308 >> 0x3c)
  t153 = (v5317 >> 0x20)
  t154 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t155 = (v5326 ^ v5304)
  t156 = (v5333 * v5293)
  t157 = (v5340 ^ v5010)
  t158 = (v5344 + v5064)
  t159 = (v5378 + v5370)
  t160 = (v5401 * v3593)
  t161 = zext<?>(v5413)
  t162 = concat(extract<63:8>(v5414), (((v5207 == 1) ? 0x1 : 0x0) & ((v5103 == 1) ? 0x1 : 0x0)))
  t163 = concat(extract<63:8>(v5414), ((((v5207 == 1) ? 0x1 : 0x0) & ((v5103 == 1) ? 0x1 : 0x0)) & ((v5281 == 1) ? 0x1 : 0x0)))
  t164 = zext<?>(v5431)
  t165 = (v5501 + v5493)
  t166 = zext<?>(v5528)
  t167 = zext<?>(v5533)
  t168 = zext<?>(v5543)
  t169 = zext<?>(v5552)
  t170 = (v5582 >> 0x1a)
  t171 = zext<?>(v5591)
  t172 = zext<?>(v5594)
  t173 = zext<?>(v5627)
  t174 = (v5628 << 0x1a)
  t175 = (v5553 | v5638)
  t176 = (v5409 >> 0x34)
  t177 = zext<?>(v5668)
  t178 = zext<?>(v5677)
  t179 = (v5732 << 0x34)
  t180 = (v5645 & v5747)
  t181 = (v5749 | v5740)
  t182 = (v5765 ^ v5763)
  t183 = (v5767 * v5763)
  t184 = (v5778 >> 0x3c)
  t185 = (v5787 >> 0x20)
  t186 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
  t187 = (v5796 ^ v5774)
  t188 = (v5812 ^ v5810)
  t189 = (v5814 * v5810)
  t190 = (v5825 >> 0x3c)
  t191 = (v5834 >> 0x20)
  t192 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
  t193 = (v5803 * v5763)
  t194 = (v5843 ^ v5821)
  t195 = (v5854 * v5810)
  t196 = (v5850 ^ v5861)
  t197 = concat(0x0, ((v5880 == 1) ? 0x1 : 0x0))
  t198 = (v5894 ^ v5892)
  t199 = (v5896 * v5892)
  t200 = (v5907 >> 0x3c)
  t201 = (v5916 >> 0x20)
  t202 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t203 = (v5925 ^ v5903)
  t204 = (v5932 * v5892)
  t205 = (v5939 ^ v5861)
  t206 = concat(0x0, ((v5965 == 1) ? 0x1 : 0x0))
  t207 = (v5988 ^ v5986)
  t208 = (v5990 * v5986)
  t209 = (v6001 >> 0x3c)
  t210 = (v6010 >> 0x20)
  t211 = (v6012 >> (zext<64>(extract<7:0>(v6003)) & 0x3f))
  t212 = (v6019 ^ v5997)
  t213 = (v6026 * v5986)
  t214 = zext<?>(v6037)
  t215 = concat(extract<63:8>(v6038), (((v5880 == 1) ? 0x1 : 0x0) & ((v5965 == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v6038), 0x0)
  t217 = (v6033 ^ v5861)
  t218 = concat(0x0, ((v6076 == 1) ? 0x1 : 0x0))
  t219 = (v5756 ^ v6091)
  t220 = (v6093 * v6091)
  t221 = (v6104 >> 0x3c)
  t222 = (v6113 >> 0x20)
  t223 = (v6115 >> (zext<64>(extract<7:0>(v6106)) & 0x3f))
  t224 = (v6122 ^ v6100)
  t225 = (v6129 * v6091)
  t226 = (v6136 ^ v5861)
  t227 = (v6168 + v6160)
  t228 = (v6170 + v6147)
  t229 = (v5064 + v6525)
  t230 = (v6583 + v6575)
  t231 = (v6593 + v3476)
  t232 = (v6595 + v5027)
  t233 = (v6635 + v6627)
  t234 = zext<?>(v6708)
  t235 = zext<?>(v6711)
  t236 = zext<?>(v6719)
  t237 = zext<?>(v6728)
  t238 = zext<?>(v6733)
  t239 = zext<?>(v6741)
  t240 = zext<?>(v6750)
  t241 = zext<?>(v6753)
  t242 = zext<?>(v6762)
  t243 = (v6770 >> 0x18)
  t244 = zext<?>(v6779)
  t245 = concat(0x0, ((v6796 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((~(v6813) & ~(v6817)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v6823)
  t248 = zext<?>(v6828)
  t249 = zext<?>(v6833)
  t250 = zext<?>(v6841)
  t251 = zext<?>(v6850)
  t252 = zext<?>(v6859)
  t253 = (v6851 << 0x19)
  t254 = (v6763 | v6867)
  t255 = (v6881 >> 0x32)
  t256 = (v6890 >> 0x31)
  t257 = zext<?>(v6899)
  t258 = concat(0x0, ((v6919 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v6923)
  t260 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v6948)
  t262 = zext<?>(v6956)
  t263 = zext<?>(v6964)
  t264 = concat(0x0, ((v6985 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v6989)
  t266 = concat(0x0, (((~(v7006) & ~(v7010)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v7014)
  t268 = zext<?>(v7022)
  t269 = zext<?>(v7031)
  t270 = zext<?>(v7040)
  t271 = (v7049 & v6874)
  t272 = zext<?>(v7058)
  t273 = (v7059 << 0x32)
  t274 = (v7051 | v7067)
  t275 = -(v7090)
  t276 = (v7100 * v7102)
  t277 = (v7108 * v7102)
  t278 = (v7114 * v7102)
  t279 = (v7102 - v7074)
  t280 = (v7128 * v7130)
  t281 = (v7136 - v7132)
  t282 = (v7104 + v7138)
  t283 = (v7110 + v7138)
  t284 = (v7116 + v7138)
  t285 = (v7146 * v7170)
  t286 = (v7132 + v7172)
  t287 = (v7154 - v7172)
  t288 = (v7162 - v7172)
  t289 = (v7120 - v7176)
  t290 = (v7176 + v7074)
  t291 = (v7357 * v7359)
  t292 = (v7130 | v7170)
  t293 = (v7402 - v7074)
  t294 = (v7412 * v7404)
  t295 = zext<?>(v7418)
  t296 = zext<?>(v7421)
  t297 = zext<?>(v7429)
  t298 = zext<?>(v7438)
  t299 = zext<?>(v7447)
  t300 = zext<?>(v7450)
  t301 = zext<?>(v7459)
  t302 = zext<?>(v7462)
  t303 = zext<?>(v7467)
  t304 = zext<?>(v7475)
  t305 = zext<?>(v7483)
  t306 = zext<?>(v7493)
  t307 = zext<?>(v7496)
  t308 = zext<?>(v7506)
  t309 = concat(0x0, (((~(v7523) & ~(v7527)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v7541)
  t311 = zext<?>(v7552)
  t312 = zext<?>(v7561)
  t313 = (v7562 << 0x1a)
  t314 = (v7484 | v7572)
  t315 = zext<?>(v7588)
  t316 = zext<?>(v7596)
  t317 = zext<?>(v7606)
  t318 = zext<?>(v7621)
  t319 = concat(0x0, ((v7628 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v7632)
  t321 = concat(0x0, (((~(v7649) & ~(v7653)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v7657)
  t323 = zext<?>(v7665)
  t324 = concat(extract<63:16>(v7718), (extract<15:0>(v7718) + zext<?>(v7675)))
  t325 = zext<?>(v7728)
  t326 = (v7579 & v7737)
  t327 = zext<?>(v7746)
  t328 = (v7747 << 0x34)
  t329 = (v7739 | v7755)
  t330 = (v7769 * v7762)
  t331 = (v7092 - v7414)
  t332 = (v7771 + v7775)
  t333 = (v7404 - v7414)
  t334 = (v7775 + v7762)
  t335 = (v7414 + v7074)
  t336 = concat(0x87221e0642f9a0, ((v6076 == 0) ? 0x1 : 0x0))
  t337 = concat(0x87221e0642f9a0, (((v6076 == 0) ? 0x1 : 0x0) | ((v5880 == 0) ? 0x1 : 0x0)))
  t338 = concat(extract<63:8>(v7074), 0x1)
  t339 = concat(0x7faeda2abc55d9, ((v5965 == 0) ? 0x1 : 0x0))
  t340 = concat(0x7faeda2abc55d9, (((v5965 == 0) ? 0x1 : 0x0) | 0x1))
  t341 = concat(0x87221e0642f9a0, ((((v6076 == 0) ? 0x1 : 0x0) | ((v5880 == 0) ? 0x1 : 0x0)) | (((v5965 == 0) ? 0x1 : 0x0) | 0x1)))
  t342 = zext<?>(v7973)
  t343 = zext<?>(v8013)
  t344 = (v8089 * v8091)
  t345 = (v8227 * v8229)
  t346 = (v8237 * v8229)
  t347 = (v8231 + v8223)
  t348 = (v8244 - v8223)
  t349 = -(v8287)
  t350 = (v8367 * v8359)
  t351 = (v8385 - v8373)
  t352 = (v8399 + v8389)
  t353 = (v8359 - v8413)
  t354 = (v8438 - v8397)
  t355 = (v8440 + v8431)
  t356 = (v8488 + v8480)
  t357 = (v8512 * v8514)
  t358 = concat(0x0, ((v5103 == 1) ? 0x1 : 0x0))
  t359 = concat(0x0, (((v5103 == 1) ? 0x1 : 0x0) & ((v5281 == 1) ? 0x1 : 0x0)))
  t360 = concat(0x0, ((((v5103 == 1) ? 0x1 : 0x0) & ((v5281 == 1) ? 0x1 : 0x0)) & ((v5207 == 1) ? 0x1 : 0x0)))
  t361 = zext<?>(v8625)
  t362 = zext<?>(v8642)
  t363 = concat(extract<63:8>(v8643), (((v6076 == 1) ? 0x1 : 0x0) & ((v5880 == 1) ? 0x1 : 0x0)))
  t364 = concat(extract<63:8>(v8643), 0x0)
  t365 = (v8754 + v8762)
  t366 = (v8764 * v7384)
  t367 = (v8770 * v8762)
  t368 = (v8772 + v8754)
  t369 = (v8776 - v8766)
  t370 = (v8766 + v8745)
  t371 = (v8804 + v8796)
  t372 = (v8833 + v4776)
  t373 = (v8835 * v8843)
  t374 = (v8849 - v8845)
  t375 = (v8873 - v8865)
  t376 = (v8883 + v8875)
  t377 = (v8897 - v8865)
  t378 = (v8917 + v8915)
  t379 = (v8865 + v3476)
  t380 = (v8943 + v8935)
  t381 = (v8976 * v8978)
  t382 = (v8988 * v8978)
  t383 = (v8996 + v9000)
  t384 = (v9002 * v8843)
  t385 = (v8996 - v9004)
  t386 = (v9016 + v9008)
  t387 = (v9038 + v9030)
  t388 = (v9000 + v9052)
  t389 = (v9082 + v9080)
  t390 = (v8980 + v3528)
  t391 = (v9096 + v9004)
  t392 = (v9138 + v6685)
  t393 = (v9154 + v9146)
  t394 = (v9318 * v9316)
  t395 = (v9324 >> 0x20)
  t396 = (v9333 >> 0x3c)
  t397 = (v9326 >> (zext<64>(extract<7:0>(v9335)) & 0x3f))
  t398 = (v9342 ^ v9320)
  t399 = (v9349 * v9316)
  t400 = (v9356 ^ v9314)
  t401 = (v9367 * v9360)
  t402 = (v9373 ^ v9314)
  t403 = (v9375 ^ v9369)
  t404 = (v9389 * v9360)
  t405 = (v9395 ^ v9391)
  t406 = (v9404 * v9360)
  t407 = (v9410 - v9406)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2978)
  t493 = extract<55:48>(v2978)
  t494 = extract<47:40>(v2978)
  t495 = extract<39:32>(v2978)
  t496 = extract<31:24>(v2978)
  t497 = extract<23:16>(v2978)
  t498 = extract<15:8>(v2978)
  t499 = extract<63:56>(v3000)
  t500 = extract<55:48>(v3000)
  t501 = extract<47:40>(v3000)
  t502 = extract<39:32>(v3000)
  t503 = extract<31:24>(v3000)
  t504 = extract<23:16>(v3000)
  t505 = extract<15:8>(v3000)
  t506 = extract<63:56>(v3022)
  t507 = extract<55:48>(v3022)
  t508 = extract<47:40>(v3022)
  t509 = extract<39:32>(v3022)
  t510 = extract<31:24>(v3022)
  t511 = extract<23:16>(v3022)
  t512 = extract<15:8>(v3022)
  t513 = extract<63:56>(v3042)
  t514 = extract<55:48>(v3042)
  t515 = extract<47:40>(v3042)
  t516 = extract<39:32>(v3042)
  t517 = extract<31:24>(v3042)
  t518 = extract<23:16>(v3042)
  t519 = extract<15:8>(v3042)
  t520 = extract<31:0>(v2792)
  t521 = extract<63:56>(v2792)
  t522 = extract<55:48>(v2792)
  t523 = extract<47:40>(v2792)
  t524 = extract<39:32>(v2792)
  t525 = extract<31:24>(v2792)
  t526 = extract<23:16>(v2792)
  t527 = extract<15:8>(v2792)
  t528 = (v3060 & 0x14b6351)
  t529 = (v3074 + v3074)
  t530 = extract<31:0>((v2792 + v3091))
  t531 = (v3093 & 0x3ffffff)
  t532 = -(v3082)
  t533 = extract<31:0>((v2792 + v3107))
  t534 = (v3115 + 0x34b6351)
  t535 = (v3118 & 0x3ffffff)
  t536 = extract<31:0>(v2985)
  t537 = (v3135 & 0x3e30327)
  t538 = (v3098 - 0x34b6351)
  t539 = (v3127 - v3098)
  t540 = (extract<31:0>(v3007) + extract<31:0>(v3161))
  t541 = extract<31:0>((v3181 + v3189))
  t542 = (v3191 - v3138)
  t543 = (v3196 - extract<31:0>(v3178))
  t544 = (v3191 & 0x3ffffff)
  t545 = (v3205 & 0x3ffffff)
  t546 = extract<31:0>(v3042)
  t547 = (v3248 & 0x147)
  t548 = (v3180 & 0x3ffffff)
  t549 = (extract<31:0>(v3273) & extract<31:0>(v3161))
  t550 = (v3232 - 0x3f18193)
  t551 = (extract<31:0>(v3298) | v3275)
  t552 = (v3240 - v3232)
  t553 = (v3138 + extract<31:0>(v3178))
  t554 = -(v3325)
  t555 = (v3334 & 0x3ffffff)
  t556 = (extract<31:0>(v3357) & extract<31:0>(v3178))
  t557 = (v3359 | extract<31:0>(v3323))
  t558 = (v3367 + v3251)
  t559 = (v3300 + extract<31:0>(v3022))
  t560 = (v3384 - v3375)
  t561 = (v3393 + 0x8a3)
  t562 = extract<63:56>(v3427)
  t563 = extract<55:48>(v3427)
  t564 = extract<47:40>(v3427)
  t565 = extract<39:32>(v3427)
  t566 = extract<31:24>(v3427)
  t567 = extract<23:16>(v3427)
  t568 = extract<15:8>(v3427)
  t569 = extract<63:56>(v3457)
  t570 = extract<55:48>(v3457)
  t571 = extract<47:40>(v3457)
  t572 = extract<39:32>(v3457)
  t573 = extract<31:24>(v3457)
  t574 = extract<23:16>(v3457)
  t575 = extract<15:8>(v3457)
  t576 = extract<63:56>(v3489)
  t577 = extract<55:48>(v3489)
  t578 = extract<47:40>(v3489)
  t579 = extract<39:32>(v3489)
  t580 = extract<31:24>(v3489)
  t581 = extract<23:16>(v3489)
  t582 = extract<15:8>(v3489)
  t583 = extract<63:56>(v3502)
  t584 = extract<55:48>(v3502)
  t585 = extract<47:40>(v3502)
  t586 = extract<39:32>(v3502)
  t587 = extract<31:24>(v3502)
  t588 = extract<23:16>(v3502)
  t589 = extract<15:8>(v3502)
  t590 = extract<63:56>(v3567)
  t591 = extract<55:48>(v3567)
  t592 = extract<47:40>(v3567)
  t593 = extract<39:32>(v3567)
  t594 = extract<31:24>(v3567)
  t595 = extract<23:16>(v3567)
  t596 = extract<15:8>(v3567)
  t597 = extract<63:56>(v3595)
  t598 = extract<55:48>(v3595)
  t599 = extract<47:40>(v3595)
  t600 = extract<39:32>(v3595)
  t601 = extract<31:24>(v3595)
  t602 = extract<23:16>(v3595)
  t603 = extract<15:8>(v3595)
  t604 = extract<63:56>(v3621)
  t605 = extract<55:48>(v3621)
  t606 = extract<47:40>(v3621)
  t607 = extract<39:32>(v3621)
  t608 = extract<31:24>(v3621)
  t609 = extract<23:16>(v3621)
  t610 = extract<15:8>(v3621)
  t611 = extract<63:56>(v3662)
  t612 = extract<55:48>(v3662)
  t613 = extract<47:40>(v3662)
  t614 = extract<39:32>(v3662)
  t615 = extract<31:24>(v3662)
  t616 = extract<23:16>(v3662)
  t617 = extract<15:8>(v3662)
  t618 = extract<63:56>(v3634)
  t619 = extract<55:48>(v3634)
  t620 = extract<47:40>(v3634)
  t621 = extract<39:32>(v3634)
  t622 = extract<31:24>(v3634)
  t623 = extract<23:16>(v3634)
  t624 = extract<15:8>(v3634)
  t625 = extract<31:0>(v3621)
  t626 = (v3921 >> 0x1f)
  t627 = extract<63:56>(v3593)
  t628 = extract<55:48>(v3593)
  t629 = extract<47:40>(v3593)
  t630 = extract<39:32>(v3593)
  t631 = extract<31:24>(v3593)
  t632 = extract<23:16>(v3593)
  t633 = extract<15:8>(v3593)
  t634 = extract<63:56>(v4464)
  t635 = extract<55:48>(v4464)
  t636 = extract<47:40>(v4464)
  t637 = extract<39:32>(v4464)
  t638 = extract<31:24>(v4464)
  t639 = extract<23:16>(v4464)
  t640 = extract<15:8>(v4464)
  t641 = extract<63:56>(v3925)
  t642 = extract<55:48>(v3925)
  t643 = extract<47:40>(v3925)
  t644 = extract<39:32>(v3925)
  t645 = extract<31:24>(v3924)
  t646 = extract<23:16>(v3924)
  t647 = extract<15:8>(v3924)
  t648 = extract<63:56>(v4740)
  t649 = extract<55:48>(v4740)
  t650 = extract<47:40>(v4740)
  t651 = extract<39:32>(v4740)
  t652 = extract<31:24>(v4740)
  t653 = extract<23:16>(v4740)
  t654 = extract<15:8>(v4740)
  t655 = extract<63:56>(v4776)
  t656 = extract<55:48>(v4776)
  t657 = extract<47:40>(v4776)
  t658 = extract<39:32>(v4776)
  t659 = extract<31:24>(v4776)
  t660 = extract<23:16>(v4776)
  t661 = extract<15:8>(v4776)
  t662 = (v4879 - v4886)
  t663 = (extract<31:0>(v4898) & extract<31:0>(v4828))
  t664 = extract<63:56>(v4901)
  t665 = extract<55:48>(v4901)
  t666 = extract<47:40>(v4901)
  t667 = extract<39:32>(v4901)
  t668 = extract<31:24>(v4900)
  t669 = extract<23:16>(v4900)
  t670 = extract<15:8>(v4900)
  t671 = extract<63:56>(v5027)
  t672 = extract<55:48>(v5027)
  t673 = extract<47:40>(v5027)
  t674 = extract<39:32>(v5027)
  t675 = extract<31:24>(v5027)
  t676 = extract<23:16>(v5027)
  t677 = extract<15:8>(v5027)
  t678 = (v5088 - v5095)
  t679 = ((v5103 == 1) ? 0x1 : 0x0)
  t680 = (v5192 - v5199)
  t681 = ((v5207 == 1) ? 0x1 : 0x0)
  t682 = (v5266 - v5273)
  t683 = extract<31:0>(v5209)
  t684 = ((((v5207 == 1) ? 0x1 : 0x0) & ((v5103 == 1) ? 0x1 : 0x0)) & ((v5281 == 1) ? 0x1 : 0x0))
  t685 = zext<?>(v5430)
  t686 = extract<31:0>(v5409)
  t687 = (v5528 & 0x3ffffff)
  t688 = (v5543 & 0x3ffffff)
  t689 = extract<31:0>(v5584)
  t690 = (v5591 & 0x3ffffff)
  t691 = extract<31:0>(v5661)
  t692 = (v5627 & 0x3ffffff)
  t693 = (v5865 - v5872)
  t694 = ((v5880 == 0) ? 0x1 : 0x0)
  t695 = ((v5880 == 1) ? 0x1 : 0x0)
  t696 = (v5943 - v5950)
  t697 = ((v5965 == 0) ? 0x1 : 0x0)
  t698 = extract<31:0>(v5886)
  t699 = (v6054 - v6061)
  t700 = ((v6076 == 1) ? 0x1 : 0x0)
  t701 = extract<31:0>(v6078)
  t702 = ((v6076 == 0) ? 0x1 : 0x0)
  t703 = extract<63:56>(v6140)
  t704 = extract<55:48>(v6140)
  t705 = extract<47:40>(v6140)
  t706 = extract<39:32>(v6140)
  t707 = extract<31:24>(v6140)
  t708 = extract<23:16>(v6140)
  t709 = extract<15:8>(v6140)
  t710 = extract<63:56>(v6685)
  t711 = extract<55:48>(v6685)
  t712 = extract<47:40>(v6685)
  t713 = extract<39:32>(v6685)
  t714 = extract<31:24>(v6685)
  t715 = extract<23:16>(v6685)
  t716 = extract<15:8>(v6685)
  t717 = extract<31:0>(v6706)
  t718 = (v6708 & 0xddcbe3)
  t719 = (v6711 + v6711)
  t720 = extract<31:0>((v6706 + v6704))
  t721 = (v6728 & 0x1ffffff)
  t722 = -(v6719)
  t723 = extract<31:0>((v6706 + v6742))
  t724 = (v6750 + 0xddcbe3)
  t725 = (v6753 & 0x1ffffff)
  t726 = (extract<31:0>(v6772) & 0x126924c)
  t727 = (v6733 - 0xddcbe3)
  t728 = (v6762 - v6733)
  t729 = extract<31:0>((v6802 + v6821))
  t730 = extract<31:0>((v6824 + v6826))
  t731 = (v6828 & 0x1ffffff)
  t732 = (v6828 - v6779)
  t733 = (v6841 - extract<31:0>(v6819))
  t734 = (0x1ffffff & v6850)
  t735 = (extract<31:0>(v6892) & 0x5f9)
  t736 = (v6823 & 0x1ffffff)
  t737 = (extract<31:0>(v6921) & extract<31:0>(v6802))
  t738 = (v6833 - 0x1934926)
  t739 = (extract<31:0>(v6946) | v6923)
  t740 = (v6779 | extract<31:0>(v6819))
  t741 = -(v6956)
  t742 = (v6964 & 0x1ffffff)
  t743 = (extract<31:0>(v6987) & extract<31:0>(v6819))
  t744 = (v6859 - v6833)
  t745 = (extract<31:0>(v7012) | v6989)
  t746 = (v7014 + v6899)
  t747 = (v6948 + extract<31:0>(v6883))
  t748 = (v7031 - v7022)
  t749 = (v7040 + 0x22fc)
  t750 = extract<63:56>(v7384)
  t751 = extract<55:48>(v7384)
  t752 = extract<47:40>(v7384)
  t753 = extract<39:32>(v7384)
  t754 = extract<31:24>(v7384)
  t755 = extract<23:16>(v7384)
  t756 = extract<15:8>(v7384)
  t757 = (v7418 & 0x1f368d5)
  t758 = (v7421 + v7421)
  t759 = -(v7429)
  t760 = extract<31:0>((v6706 + v7439))
  t761 = (v7447 + 0x3f368d5)
  t762 = extract<31:0>((0x3f368d5 + v6706))
  t763 = (v7462 & 0x3ffffff)
  t764 = (v7459 & 0x3ffffff)
  t765 = (v7450 & 0x3ffffff)
  t766 = extract<31:0>(v7491)
  t767 = (v7493 & 0x3ffffff)
  t768 = (extract<31:0>(v7504) & 0x4a1acf)
  t769 = (v7483 - v7475)
  t770 = (v7475 - v7467)
  t771 = ((extract<31:0>(v7539) + 0x250d67) + zext<?>(v7533))
  t772 = (v7541 - v7506)
  t773 = (v7552 - extract<31:0>(v7529))
  t774 = (v7561 & 0x3ffffff)
  t775 = (v7541 & 0x3ffffff)
  t776 = (extract<31:0>(v7604) & 0x4c4)
  t777 = (v7506 + extract<31:0>(v7529))
  t778 = (extract<31:0>(v7630) & extract<31:0>(v7529))
  t779 = (v7588 - v7596)
  t780 = (extract<31:0>(v7655) | v7632)
  t781 = (v7657 | v7606)
  t782 = (v7596 - v7496)
  t783 = extract<63:56>(v7683)
  t784 = extract<55:48>(v7683)
  t785 = extract<47:40>(v7683)
  t786 = extract<39:32>(v7683)
  t787 = extract<31:24>(v7683)
  t788 = extract<23:16>(v7683)
  t789 = extract<15:8>(v7683)
  t790 = extract<63:56>(v7324)
  t791 = extract<55:48>(v7324)
  t792 = extract<47:40>(v7324)
  t793 = extract<39:32>(v7324)
  t794 = extract<31:24>(v7324)
  t795 = extract<23:16>(v7324)
  t796 = extract<15:8>(v7324)
  t797 = extract<63:56>(v7369)
  t798 = extract<55:48>(v7369)
  t799 = extract<47:40>(v7369)
  t800 = extract<39:32>(v7369)
  t801 = extract<31:24>(v7369)
  t802 = extract<23:16>(v7369)
  t803 = extract<15:8>(v7369)
  t804 = (extract<31:0>(v7720) - v7665)
  t805 = (v7728 + 0xa62)
  t806 = extract<31:0>(v7966)
  t807 = ((((v6076 == 0) ? 0x1 : 0x0) | ((v5880 == 0) ? 0x1 : 0x0)) | (((v5965 == 0) ? 0x1 : 0x0) | 0x1))
  t808 = zext<?>(v8012)
  t809 = extract<63:56>(v7867)
  t810 = extract<55:48>(v7867)
  t811 = extract<47:40>(v7867)
  t812 = extract<39:32>(v7867)
  t813 = extract<31:24>(v7867)
  t814 = extract<23:16>(v7867)
  t815 = extract<15:8>(v7867)
  t816 = extract<63:56>(v8103)
  t817 = extract<55:48>(v8103)
  t818 = extract<47:40>(v8103)
  t819 = extract<39:32>(v8103)
  t820 = extract<31:24>(v8103)
  t821 = extract<23:16>(v8103)
  t822 = extract<15:8>(v8103)
  t823 = extract<63:56>(v8268)
  t824 = extract<55:48>(v8268)
  t825 = extract<47:40>(v8268)
  t826 = extract<39:32>(v8268)
  t827 = extract<31:24>(v8268)
  t828 = extract<23:16>(v8268)
  t829 = extract<15:8>(v8268)
  t830 = extract<63:56>(v8305)
  t831 = extract<55:48>(v8305)
  t832 = extract<47:40>(v8305)
  t833 = extract<39:32>(v8305)
  t834 = extract<31:24>(v8305)
  t835 = extract<23:16>(v8305)
  t836 = extract<15:8>(v8305)
  t837 = extract<63:56>(v8504)
  t838 = extract<55:48>(v8504)
  t839 = extract<47:40>(v8504)
  t840 = extract<39:32>(v8504)
  t841 = extract<31:24>(v8504)
  t842 = extract<23:16>(v8504)
  t843 = extract<15:8>(v8504)
  t844 = ((((v5103 == 1) ? 0x1 : 0x0) & ((v5281 == 1) ? 0x1 : 0x0)) & ((v5207 == 1) ? 0x1 : 0x0))
  t845 = zext<?>(v8624)
  t846 = extract<63:56>(v8524)
  t847 = extract<55:48>(v8524)
  t848 = extract<47:40>(v8524)
  t849 = extract<39:32>(v8524)
  t850 = extract<31:24>(v8524)
  t851 = extract<23:16>(v8524)
  t852 = extract<15:8>(v8524)
  t853 = extract<63:56>(v8814)
  t854 = extract<55:48>(v8814)
  t855 = extract<47:40>(v8814)
  t856 = extract<39:32>(v8814)
  t857 = extract<31:24>(v8814)
  t858 = extract<23:16>(v8814)
  t859 = extract<15:8>(v8814)
  t860 = extract<63:56>(v8957)
  t861 = extract<55:48>(v8957)
  t862 = extract<47:40>(v8957)
  t863 = extract<39:32>(v8957)
  t864 = extract<31:24>(v8957)
  t865 = extract<23:16>(v8957)
  t866 = extract<15:8>(v8957)
  t867 = extract<63:56>(v9210)
  t868 = extract<55:48>(v9210)
  t869 = extract<47:40>(v9210)
  t870 = extract<39:32>(v9210)
  t871 = extract<31:24>(v9210)
  t872 = extract<23:16>(v9210)
  t873 = extract<15:8>(v9210)
  t874 = extract<63:56>(v9242)
  t875 = extract<55:48>(v9242)
  t876 = extract<47:40>(v9242)
  t877 = extract<39:32>(v9242)
  t878 = extract<31:24>(v9242)
  t879 = extract<23:16>(v9242)
  t880 = extract<15:8>(v9242)
  t881 = extract<63:56>(v9240)
  t882 = extract<55:48>(v9240)
  t883 = extract<47:40>(v9240)
  t884 = extract<39:32>(v9240)
  t885 = extract<31:24>(v9240)
  t886 = extract<23:16>(v9240)
  t887 = extract<15:8>(v9240)
  t888 = extract<7:0>(v9406)
  t889 = (0x2 * extract<7:0>(v9406))
  t890 = (0x3 * extract<7:0>(v9406))
  t891 = (0x4 * extract<7:0>(v9406))
  t892 = (0x5 * extract<7:0>(v9406))
  t893 = (0x6 * extract<7:0>(v9406))
  t894 = (0x7 * extract<7:0>(v9406))
  t895 = (0x8 * extract<7:0>(v9406))
  t896 = (0x9 * extract<7:0>(v9406))
  t897 = (0xa * extract<7:0>(v9406))
  t898 = (0xb * extract<7:0>(v9406))
  t899 = (0xc * extract<7:0>(v9406))
  t900 = (0xd * extract<7:0>(v9406))
  t901 = (0xe * extract<7:0>(v9406))
  t902 = (0xf * extract<7:0>(v9406))
  t903 = (0x10 * extract<7:0>(v9406))
  t904 = (0x11 * extract<7:0>(v9406))
  t905 = (0x12 * extract<7:0>(v9406))
  t906 = (0x13 * extract<7:0>(v9406))
  t907 = (0x14 * extract<7:0>(v9406))
  t908 = (0x15 * extract<7:0>(v9406))
  t909 = (0x16 * extract<7:0>(v9406))
  t910 = (0x17 * extract<7:0>(v9406))
  t911 = (0x18 * extract<7:0>(v9406))
  t912 = (0x19 * extract<7:0>(v9406))
  t913 = (0x1a * extract<7:0>(v9406))
  t914 = (0x1b * extract<7:0>(v9406))
  t915 = (0x1c * extract<7:0>(v9406))
  t916 = (0x1d * extract<7:0>(v9406))
  t917 = (0x1e * extract<7:0>(v9406))
  t918 = (0x1f * extract<7:0>(v9406))
  t919 = (0x20 * extract<7:0>(v9406))
  t920 = (0x21 * extract<7:0>(v9406))
  t921 = (0x22 * extract<7:0>(v9406))
  t922 = (0x23 * extract<7:0>(v9406))
  t923 = (0x24 * extract<7:0>(v9406))
  t924 = (0x25 * extract<7:0>(v9406))
  t925 = (0x26 * extract<7:0>(v9406))
  t926 = (0x27 * extract<7:0>(v9406))
  t927 = (0x28 * extract<7:0>(v9406))
  t928 = (0x29 * extract<7:0>(v9406))
  t929 = (0x2a * extract<7:0>(v9406))
  t930 = (0x2b * extract<7:0>(v9406))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400fadef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dea4f4: mov rbp, rsp
    rbp = v2770;

    // 0x141dea4fe: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141dea506: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141dea515: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141dea53c: mov r9, rdx
    r9 = v2835;

    // 0x141dea568: add rcx, rsi
    rcx = v2893;

    // 0x141dea5a0: mov rax, r8
    rax = v2792;

    // 0x141dea5a3: shr rax, 0x19
    rax = t1;

    // 0x141dea5a7: mov rdi, rax
    rdi = v2978;

    // 0x141dea5b1: mov rax, r8
    rax = v2792;

    // 0x141dea5b4: shr rax, 0x1a
    rax = t2;

    // 0x141dea5b8: mov r10, rax
    r10 = v3000;

    // 0x141dea5c2: mov rax, r8
    rax = v2792;

    // 0x141dea5c5: shr rax, 0x34
    rax = t3;

    // 0x141dea5cd: mov r9, r8
    r9 = v2792;

    // 0x141dea5d0: shr r9, 0x33
    r9 = t4;

    // 0x141dea5db: mov edx, r8d
    rdx = t5;

    // 0x141dea5e5: and edx, 0x14b6351
    rdx = t6;

    // 0x141dea5eb: add edx, edx
    rdx = t7;

    // 0x141dea5f2: lea ebx, [r8 + rsi]
    rbx = t8;

    // 0x141dea5fc: and ebx, r11d
    rbx = t9;

    // 0x141dea5ff: neg edx
    rdx = t10;

    // 0x141dea601: lea eax, [r8 + rdx]
    rax = t11;

    // 0x141dea605: add eax, 0x34b6351
    rax = t12;

    // 0x141dea60a: and eax, r11d
    rax = t13;

    // 0x141dea60d: mov edx, edi
    rdx = t14;

    // 0x141dea60f: and edx, 0x3e30327
    rdx = t15;

    // 0x141dea619: setb dil
    rdi = t16;

    // 0x141dea621: seta sil
    rsi = t17;

    // 0x141dea625: add r10d, edi
    r10 = t18;

    // 0x141dea62e: lea r11d, [r10 + r13]
    r11 = t19;

    // 0x141dea632: mov r8d, r11d
    r8 = t19;

    // 0x141dea635: sub r11d, edx
    r11 = t20;

    // 0x141dea638: sub r11d, esi
    r11 = t21;

    // 0x141dea63b: mov r14d, r11d
    r14 = t21;

    // 0x141dea63e: shl r11, 0x1a
    r11 = t22;

    // 0x141dea642: or rax, r11
    rax = t23;

    // 0x141dea64a: and r8d, ebx
    r8 = t24;

    // 0x141dea64d: and r14d, ebx
    r14 = t25;

    // 0x141dea650: mov ebx, r9d
    rbx = t26;

    // 0x141dea653: and ebx, 0x147
    rbx = t27;

    // 0x141dea663: sete r11b
    r11 = t28;

    // 0x141dea667: and r11d, edi
    r11 = t29;

    // 0x141dea66f: setb dil
    rdi = t30;

    // 0x141dea673: or edi, r11d
    rdi = t31;

    // 0x141dea67c: seta r9b
    r9 = t32;

    // 0x141dea680: add edx, esi
    rdx = t33;

    // 0x141dea682: neg edx
    rdx = t34;

    // 0x141dea68d: sete r8b
    r8 = t35;

    // 0x141dea691: and r8d, esi
    r8 = t36;

    // 0x141dea694: or r8d, r9d
    r8 = t37;

    // 0x141dea697: add r8d, ebx
    r8 = t38;

    // 0x141dea69a: add edi, dword ptr [rbp - 0x48]
    rdi = t39;

    // 0x141dea69d: sub edi, r8d
    rdi = t40;

    // 0x141dea6a0: add edi, 0x8a3
    rdi = t41;

    // 0x141dea6a6: shl rdi, 0x34
    rdi = t42;

    // 0x141dea6b4: and rax, rdx
    rax = t43;

    // 0x141dea6b7: or rax, rdi
    rax = t44;

    // 0x141dea6de: imul rax, rdx
    rax = t45;

    // 0x141dea6e2: add rax, qword ptr [r12 + 0xf8]
    rax = t46;

    // 0x141dea6f1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141dea6fc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141dea705: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141dea71a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141dea747: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141dea756: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141dea765: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x141dea76d: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141dea78b: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141dea79a: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141dea7c0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141dea7ea: mov rax, qword ptr [rbp - 0x18]
    rax = v2852;

    // 0x141dea7ee: mov rsi, rax
    rsi = v3705;

    // 0x141dea801: mov r8, qword ptr [rbp - 0x60]
    r8 = v2835;

    // 0x141dea809: mov r13, qword ptr [rbp - 0x98]
    r13 = v2794;

    // 0x141dea813: add rcx, rdi
    rcx = v3735;

    // 0x141dea839: mov rsi, rax
    rsi = v3705;

    // 0x141dea853: add rcx, rdi
    rcx = v3807;

    // 0x141dea871: mov rsi, rax
    rsi = v3705;

    // 0x141dea874: mov r14, rax
    r14 = v3705;

    // 0x141dea88b: mov rax, r8
    rax = v3727;

    // 0x141dea891: add rcx, rdi
    rcx = v3881;

    // 0x141dea8a2: mov rbx, r9
    rbx = v3634;

    // 0x141dea8b2: mov edx, r10d
    rdx = t47;

    // 0x141dea8b5: shr edx, 0x1f
    rdx = t48;

    // 0x141dea8d3: imul r8, rdx
    r8 = t49;

    // 0x141dea8da: sub rdi, r8
    rdi = t50;

    // 0x141dea8e0: add rsi, r8
    rsi = t51;

    // 0x141dea8e7: add rsi, rdi
    rsi = v3982;

    // 0x141dea91a: imul r8, rdx
    r8 = t52;

    // 0x141dea921: sub rdi, r8
    rdi = t53;

    // 0x141dea927: add rsi, r8
    rsi = t54;

    // 0x141dea92e: add rsi, rdi
    rsi = v4075;

    // 0x141dea95d: imul rdi, rdx
    rdi = t55;

    // 0x141dea964: sub rsi, rdi
    rsi = t56;

    // 0x141dea96a: add r8, rdi
    r8 = t57;

    // 0x141dea971: add r8, rsi
    r8 = v4157;

    // 0x141dea991: imul rcx, rdx
    rcx = t58;

    // 0x141dea9a2: add r9, rcx
    r9 = t59;

    // 0x141dea9a5: sub rdi, r9
    rdi = t60;

    // 0x141dea9b2: add r10, rdi
    r10 = t61;

    // 0x141dea9b9: mov r11, rax
    r11 = v3879;

    // 0x141dea9e6: sub rsi, rcx
    rsi = t62;

    // 0x141dea9e9: sub rsi, r10
    rsi = v4301;

    // 0x141dea9ec: add r9, r13
    r9 = t63;

    // 0x141dea9ef: add r9, r10
    r9 = v4317;

    // 0x141dea9f6: add r9, rsi
    r9 = v4325;

    // 0x141deaa3f: add rcx, rsi
    rcx = v4402;

    // 0x141deaa53: mov rsi, r13
    rsi = v3733;

    // 0x141deaa6d: mov rax, rbx
    rax = v3910;

    // 0x141deaa70: mov r11, rbx
    r11 = v3910;

    // 0x141deaa73: xor r11, rdi
    r11 = t64;

    // 0x141deaa76: imul r11, rdi
    r11 = t65;

    // 0x141deaa7a: mov rcx, r11
    rcx = v4475;

    // 0x141deaa7d: shr rcx, 0x3c
    rcx = t66;

    // 0x141deaa81: mov r10, r11
    r10 = v4475;

    // 0x141deaa84: shr r10, 0x20
    r10 = t67;

    // 0x141deaa88: shr r10, cl
    r10 = t68;

    // 0x141deaa98: xor r10, r11
    r10 = t69;

    // 0x141deaa9b: imul r10, rdi
    r10 = t70;

    // 0x141deaaa9: mov rdi, rbx
    rdi = v3910;

    // 0x141deaaac: xor rdi, rsi
    rdi = t71;

    // 0x141deaaaf: imul rdi, rsi
    rdi = t72;

    // 0x141deaab3: mov rcx, rdi
    rcx = v4536;

    // 0x141deaab6: shr rcx, 0x3c
    rcx = t73;

    // 0x141deaaba: mov r13, rdi
    r13 = v4536;

    // 0x141deaabd: shr r13, 0x20
    r13 = t74;

    // 0x141deaac1: shr r13, cl
    r13 = t75;

    // 0x141deaace: xor rbx, r11
    rbx = t76;

    // 0x141deaad1: imul rbx, r11
    rbx = t77;

    // 0x141deaad5: mov rcx, rbx
    rcx = v4574;

    // 0x141deaad8: shr rcx, 0x3c
    rcx = t78;

    // 0x141deaadc: mov r15, rbx
    r15 = v4574;

    // 0x141deaadf: shr r15, 0x20
    r15 = t79;

    // 0x141deaae3: shr r15, cl
    r15 = t80;

    // 0x141deaae6: xor r13, rdi
    r13 = t81;

    // 0x141deaae9: imul r13, rsi
    r13 = t82;

    // 0x141deaaed: xor r15, rbx
    r15 = t83;

    // 0x141deaaf0: imul r15, r11
    r15 = t84;

    // 0x141deaaf4: xor r15, r10
    r15 = t85;

    // 0x141deab01: xor r11, r15
    r11 = t86;

    // 0x141deab0e: mov rdi, rax
    rdi = v4464;

    // 0x141deab11: mov r15, rax
    r15 = v4464;

    // 0x141deab1b: xor rdi, rsi
    rdi = t87;

    // 0x141deab1e: imul rdi, rsi
    rdi = t88;

    // 0x141deab22: mov rcx, rdi
    rcx = v4665;

    // 0x141deab25: shr rcx, 0x3c
    rcx = t89;

    // 0x141deab29: mov rbx, rdi
    rbx = v4665;

    // 0x141deab2c: shr rbx, 0x20
    rbx = t90;

    // 0x141deab30: shr rbx, cl
    rbx = t91;

    // 0x141deab33: xor rbx, rdi
    rbx = t92;

    // 0x141deab36: imul rbx, rsi
    rbx = t93;

    // 0x141deab3a: xor rbx, r10
    rbx = t94;

    // 0x141deab47: xor rcx, rbx
    rcx = t95;

    // 0x141deab5d: mov rax, rdx
    rax = v3925;

    // 0x141deab60: imul rax, rsi
    rax = t96;

    // 0x141deab82: imul r12, rdx
    r12 = t97;

    // 0x141deab86: xor r13, r10
    r13 = t98;

    // 0x141deab9a: add rax, r12
    rax = t99;

    // 0x141deab9d: add rax, r13
    rax = t100;

    // 0x141deaba0: mov rsi, rax
    rsi = v4804;

    // 0x141deaba5: or rcx, r11
    rcx = t101;

    // 0x141deaba8: sete bl
    rbx = t102;

    // 0x141deabb5: xor r15, r11
    r15 = t103;

    // 0x141deabb8: imul r15, r11
    r15 = t104;

    // 0x141deabbc: mov rcx, r15
    rcx = v4839;

    // 0x141deabbf: shr rcx, 0x3c
    rcx = t105;

    // 0x141deabc3: mov r13, r15
    r13 = v4839;

    // 0x141deabc6: shr r13, 0x20
    r13 = t106;

    // 0x141deabca: shr r13, cl
    r13 = t107;

    // 0x141deabcd: xor r13, r15
    r13 = t108;

    // 0x141deabd0: imul r13, r11
    r13 = t109;

    // 0x141deabd4: xor r13, r10
    r13 = t110;

    // 0x141deabe9: sete cl
    rcx = t111;

    // 0x141deabec: and ecx, ebx
    rcx = t112;

    // 0x141deabee: mov rax, rcx
    rax = v4901;

    // 0x141deabff: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3567;

    // 0x141deac06: mov rbx, rdx
    rbx = v4923;

    // 0x141deac09: xor rbx, r11
    rbx = t113;

    // 0x141deac0c: imul rbx, r11
    rbx = t114;

    // 0x141deac10: mov rcx, rbx
    rcx = v4934;

    // 0x141deac13: shr rcx, 0x3c
    rcx = t115;

    // 0x141deac17: mov r10, rbx
    r10 = v4934;

    // 0x141deac1a: shr r10, 0x20
    r10 = t116;

    // 0x141deac1e: shr r10, cl
    r10 = t117;

    // 0x141deac21: xor r10, rbx
    r10 = t118;

    // 0x141deac2e: mov r15, rdx
    r15 = v4923;

    // 0x141deac31: xor r15, rbx
    r15 = t119;

    // 0x141deac34: imul r15, rbx
    r15 = t120;

    // 0x141deac38: mov rcx, r15
    rcx = v4981;

    // 0x141deac3b: shr rcx, 0x3c
    rcx = t121;

    // 0x141deac3f: mov r13, r15
    r13 = v4981;

    // 0x141deac42: shr r13, 0x20
    r13 = t122;

    // 0x141deac46: shr r13, cl
    r13 = t123;

    // 0x141deac49: imul r10, r11
    r10 = t124;

    // 0x141deac4d: xor r13, r15
    r13 = t125;

    // 0x141deac50: imul r13, rbx
    r13 = t126;

    // 0x141deac54: mov rcx, rsi
    rcx = v4812;

    // 0x141deac57: imul rcx, rax
    rcx = t127;

    // 0x141deac5f: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x141deac63: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2835;

    // 0x141deac70: sub r12, rcx
    r12 = t128;

    // 0x141deac7d: add rcx, r12
    rcx = t129;

    // 0x141deac84: mov rbx, rcx
    rbx = v5082;

    // 0x141deac87: xor r13, r10
    r13 = t130;

    // 0x141deacad: sete dil
    rdi = t131;

    // 0x141deacbf: mov r11, rdx
    r11 = v4923;

    // 0x141deacc2: xor r11, r8
    r11 = t132;

    // 0x141deacc5: imul r11, r8
    r11 = t133;

    // 0x141deacc9: mov rcx, r11
    rcx = v5137;

    // 0x141deaccc: shr rcx, 0x3c
    rcx = t134;

    // 0x141deacd0: mov r15, r11
    r15 = v5137;

    // 0x141deacd3: shr r15, 0x20
    r15 = t135;

    // 0x141deacd7: shr r15, cl
    r15 = t136;

    // 0x141deace4: mov rax, qword ptr [rbp - 0x18]
    rax = v4414;

    // 0x141deacec: xor r15, r11
    r15 = t137;

    // 0x141deacef: imul r15, r8
    r15 = t138;

    // 0x141deacf3: xor r15, r10
    r15 = t139;

    // 0x141dead03: sete r15b
    r15 = t140;

    // 0x141dead15: mov r9, rdx
    r9 = v4923;

    // 0x141dead18: xor r9, r8
    r9 = t141;

    // 0x141dead1b: imul r9, r8
    r9 = t142;

    // 0x141dead1f: mov rcx, r9
    rcx = v5226;

    // 0x141dead22: shr rcx, 0x3c
    rcx = t143;

    // 0x141dead26: mov r11, r9
    r11 = v5226;

    // 0x141dead29: shr r11, 0x20
    r11 = t144;

    // 0x141dead2d: shr r11, cl
    r11 = t145;

    // 0x141dead30: xor r11, r9
    r11 = t146;

    // 0x141dead33: imul r11, r8
    r11 = t147;

    // 0x141dead37: xor r11, r10
    r11 = t148;

    // 0x141dead52: sete r11b
    r11 = t149;

    // 0x141dead64: mov r8, rdx
    r8 = v4923;

    // 0x141dead67: xor r8, rax
    r8 = t150;

    // 0x141dead6a: imul r8, rax
    r8 = t151;

    // 0x141dead6e: mov rcx, r8
    rcx = v5304;

    // 0x141dead71: shr rcx, 0x3c
    rcx = t152;

    // 0x141dead75: mov r9, r8
    r9 = v5304;

    // 0x141dead78: shr r9, 0x20
    r9 = t153;

    // 0x141dead7c: shr r9, cl
    r9 = t154;

    // 0x141dead7f: xor r9, r8
    r9 = t155;

    // 0x141dead82: imul r9, rax
    r9 = t156;

    // 0x141dead86: xor r9, r10
    r9 = t157;

    // 0x141dead89: add r9, r12
    r9 = t158;

    // 0x141dead93: sub r9, rbx
    r9 = v5351;

    // 0x141deada0: add r8, r9
    r8 = t159;

    // 0x141deadad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x141deadc1: imul rax, qword ptr [rbp - 0x20]
    rax = t160;

    // 0x141deadc6: mov ecx, r15d
    rcx = t161;

    // 0x141deadc9: and cl, dil
    rcx = t162;

    // 0x141deadcc: and cl, r11b
    rcx = t163;

    // 0x141deadcf: movzx ecx, cl
    rcx = t164;

    // 0x141deade3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4280;

    // 0x141deadf6: mov rdx, r12
    rdx = v5064;

    // 0x141deadf9: sub rdx, rdi
    rdx = v5491;

    // 0x141deae06: add r10, rdx
    r10 = t165;

    // 0x141deae14: mov r15d, eax
    r15 = t166;

    // 0x141deae1c: and r15d, ecx
    r15 = t167;

    // 0x141deae1f: mov rdi, r14
    rdi = v5285;

    // 0x141deae22: add r14d, eax
    r14 = t168;

    // 0x141deae25: and r14d, ecx
    r14 = t169;

    // 0x141deae2d: mov rcx, rdi
    rcx = v5541;

    // 0x141deae3b: mov r13, rax
    r13 = v5409;

    // 0x141deae3e: shr r13, 0x1a
    r13 = t170;

    // 0x141deae42: mov r11d, r13d
    r11 = t171;

    // 0x141deae45: and r11d, ebx
    r11 = t172;

    // 0x141deae55: add r13d, ecx
    r13 = t173;

    // 0x141deae58: mov r15d, r13d
    r15 = t173;

    // 0x141deae5b: shl r13, 0x1a
    r13 = t174;

    // 0x141deae5f: or r14, r13
    r14 = t175;

    // 0x141deae62: mov r13, rdi
    r13 = v5541;

    // 0x141deae69: shr rax, 0x34
    rax = t176;

    // 0x141deae6d: add eax, r13d
    rax = t177;

    // 0x141deae70: and r15d, ebx
    r15 = t178;

    // 0x141deae90: add r11d, eax
    r11 = t177;

    // 0x141deae93: shl r11, 0x34
    r11 = t179;

    // 0x141deaea1: and r14, rax
    r14 = t180;

    // 0x141deaea4: or r14, r11
    r14 = t181;

    // 0x141deaeb1: mov rax, r14
    rax = v5756;

    // 0x141deaeb4: xor rax, r11
    rax = t182;

    // 0x141deaeb7: imul rax, r11
    rax = t183;

    // 0x141deaebb: mov rcx, rax
    rcx = v5774;

    // 0x141deaebe: shr rcx, 0x3c
    rcx = t184;

    // 0x141deaec2: mov r9, rax
    r9 = v5774;

    // 0x141deaec5: shr r9, 0x20
    r9 = t185;

    // 0x141deaec9: shr r9, cl
    r9 = t186;

    // 0x141deaecc: xor r9, rax
    r9 = t187;

    // 0x141deaed9: mov r13, r14
    r13 = v5756;

    // 0x141deaedc: xor r13, r15
    r13 = t188;

    // 0x141deaedf: imul r13, r15
    r13 = t189;

    // 0x141deaee3: mov rcx, r13
    rcx = v5821;

    // 0x141deaee6: shr rcx, 0x3c
    rcx = t190;

    // 0x141deaeea: mov rax, r13
    rax = v5821;

    // 0x141deaeed: shr rax, 0x20
    rax = t191;

    // 0x141deaef1: shr rax, cl
    rax = t192;

    // 0x141deaef4: imul r9, r11
    r9 = t193;

    // 0x141deaef8: xor rax, r13
    rax = t194;

    // 0x141deaefb: imul rax, r15
    rax = t195;

    // 0x141deaeff: xor r9, rax
    r9 = t196;

    // 0x141deaf13: sete dil
    rdi = t197;

    // 0x141deaf25: mov r11, r14
    r11 = v5756;

    // 0x141deaf28: xor r11, r9
    r11 = t198;

    // 0x141deaf2b: imul r11, r9
    r11 = t199;

    // 0x141deaf2f: mov rcx, r11
    rcx = v5903;

    // 0x141deaf32: shr rcx, 0x3c
    rcx = t200;

    // 0x141deaf36: mov r15, r11
    r15 = v5903;

    // 0x141deaf39: shr r15, 0x20
    r15 = t201;

    // 0x141deaf3d: shr r15, cl
    r15 = t202;

    // 0x141deaf40: xor r15, r11
    r15 = t203;

    // 0x141deaf43: imul r15, r9
    r15 = t204;

    // 0x141deaf47: xor r15, rax
    r15 = t205;

    // 0x141deaf5a: sete r9b
    r9 = t206;

    // 0x141deaf5e: mov r13, r9
    r13 = v5967;

    // 0x141deaf76: mov r11, r14
    r11 = v5756;

    // 0x141deaf79: xor r11, r9
    r11 = t207;

    // 0x141deaf7c: imul r11, r9
    r11 = t208;

    // 0x141deaf80: mov rcx, r11
    rcx = v5997;

    // 0x141deaf83: shr rcx, 0x3c
    rcx = t209;

    // 0x141deaf87: mov r15, r11
    r15 = v5997;

    // 0x141deaf8a: shr r15, 0x20
    r15 = t210;

    // 0x141deaf8e: shr r15, cl
    r15 = t211;

    // 0x141deaf91: xor r15, r11
    r15 = t212;

    // 0x141deaf94: imul r15, r9
    r15 = t213;

    // 0x141deaf98: mov r9d, edi
    r9 = t214;

    // 0x141deaf9b: and r9b, r13b
    r9 = t215;

    // 0x141deaf9e: and r9b, sil
    r9 = t216;

    // 0x141deafa1: xor r15, rax
    r15 = t217;

    // 0x141deafb3: sete bl
    rbx = t218;

    // 0x141deafc7: xor r14, r11
    r14 = t219;

    // 0x141deafca: imul r14, r11
    r14 = t220;

    // 0x141deafce: mov rcx, r14
    rcx = v6100;

    // 0x141deafd1: shr rcx, 0x3c
    rcx = t221;

    // 0x141deafd5: mov rsi, r14
    rsi = v6100;

    // 0x141deafd8: shr rsi, 0x20
    rsi = t222;

    // 0x141deafdc: shr rsi, cl
    rsi = t223;

    // 0x141deafdf: xor rsi, r14
    rsi = t224;

    // 0x141deafe2: imul rsi, r11
    rsi = t225;

    // 0x141deafe6: xor rsi, rax
    rsi = t226;

    // 0x141deafe9: mov r15, rsi
    r15 = v6140;

    // 0x141deaff3: sub rdx, r10
    rdx = v5493;

    // 0x141deb000: add rsi, rdx
    rsi = t227;

    // 0x141deb00d: mov r8, qword ptr [rbp - 0x88]
    r8 = v3580;

    // 0x141deb014: mov r13, r8
    r13 = v6180;

    // 0x141deb017: xor r13, r11
    r13 = v6178;

    // 0x141deb01e: mov rcx, r13
    rcx = v6191;

    // 0x141deb025: mov r14, r13
    r14 = v6191;

    // 0x141deb039: mov rdx, r8
    rdx = v6180;

    // 0x141deb03c: xor rdx, rdi
    rdx = v6220;

    // 0x141deb043: mov rcx, rdx
    rcx = v6231;

    // 0x141deb04a: mov rax, rdx
    rax = v6231;

    // 0x141deb068: add rsi, r15
    rsi = t228;

    // 0x141deb06f: mov r13, rcx
    r13 = v6284;

    // 0x141deb092: mov rdi, r8
    rdi = v6180;

    // 0x141deb095: xor rdi, rdx
    rdi = v6328;

    // 0x141deb09c: mov rcx, rdi
    rcx = v6339;

    // 0x141deb0a3: mov r9, rdi
    r9 = v6339;

    // 0x141deb0d6: mov rdi, r8
    rdi = v6180;

    // 0x141deb0d9: xor rdi, rdx
    rdi = v6402;

    // 0x141deb0e0: mov rcx, rdi
    rcx = v6413;

    // 0x141deb0e7: mov r9, rdi
    r9 = v6413;

    // 0x141deb11a: xor r8, rdx
    r8 = v6476;

    // 0x141deb121: mov rcx, r8
    rcx = v6485;

    // 0x141deb128: mov r9, r8
    r9 = v6485;

    // 0x141deb143: add r12, r9
    r12 = t229;

    // 0x141deb146: sub r12, qword ptr [rbp - 0xc8]
    r12 = v6543;

    // 0x141deb14d: sub r12, qword ptr [rbp - 0xd0]
    r12 = v6551;

    // 0x141deb154: sub r12, r10
    r12 = v6559;

    // 0x141deb157: sub r12, rsi
    r12 = v6567;

    // 0x141deb164: add rax, r12
    rax = t230;

    // 0x141deb167: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4740;

    // 0x141deb16b: add rcx, qword ptr [rbp - 0xb0]
    rcx = t231;

    // 0x141deb172: add rcx, qword ptr [rbp - 0x40]
    rcx = t232;

    // 0x141deb176: add rcx, qword ptr [rbp - 0xd8]
    rcx = v6603;

    // 0x141deb17d: add rcx, r10
    rcx = v6611;

    // 0x141deb180: add rcx, rsi
    rcx = v6619;

    // 0x141deb18d: add rdx, rcx
    rdx = t233;

    // 0x141deb1a6: add rdx, rax
    rdx = v6637;

    // 0x141deb1b2: mov r11, qword ptr [rbp - 0x118]
    r11 = v2792;

    // 0x141deb1b9: mov ecx, r11d
    rcx = t234;

    // 0x141deb1bc: and ecx, esi
    rcx = t235;

    // 0x141deb1be: add ecx, ecx
    rcx = t236;

    // 0x141deb1c0: lea edi, [r11 + rsi]
    rdi = t237;

    // 0x141deb1c9: and edi, eax
    rdi = t238;

    // 0x141deb1cb: neg ecx
    rcx = t239;

    // 0x141deb1cd: lea edx, [r11 + rcx]
    rdx = t240;

    // 0x141deb1d1: add edx, 0xddcbe3
    rdx = t241;

    // 0x141deb1d7: and edx, eax
    rdx = t242;

    // 0x141deb1d9: mov rcx, r11
    rcx = v6706;

    // 0x141deb1dc: shr rcx, 0x18
    rcx = t243;

    // 0x141deb1e0: and ecx, 0x126924c
    rcx = t244;

    // 0x141deb1eb: setb r8b
    r8 = t245;

    // 0x141deb1f3: seta sil
    rsi = t246;

    // 0x141deb1f7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2978;

    // 0x141deb1fe: lea ebx, [r8 + rdi]
    rbx = t247;

    // 0x141deb208: lea r10d, [rbx + r9]
    r10 = t248;

    // 0x141deb20c: mov edi, r10d
    rdi = t248;

    // 0x141deb20f: and edi, eax
    rdi = t249;

    // 0x141deb211: sub r10d, ecx
    r10 = t250;

    // 0x141deb214: sub r10d, esi
    r10 = t251;

    // 0x141deb217: and eax, r10d
    rax = t252;

    // 0x141deb21a: shl r10, 0x19
    r10 = t253;

    // 0x141deb21e: or rdx, r10
    rdx = t254;

    // 0x141deb221: mov r10, r11
    r10 = v6706;

    // 0x141deb224: shr r10, 0x32
    r10 = t255;

    // 0x141deb228: mov r14, r11
    r14 = v6706;

    // 0x141deb22b: shr r14, 0x31
    r14 = t256;

    // 0x141deb22f: and r14d, 0x5f9
    r14 = t257;

    // 0x141deb23f: sete r12b
    r12 = t258;

    // 0x141deb243: and r12d, r8d
    r12 = t259;

    // 0x141deb24b: setb bl
    rbx = t260;

    // 0x141deb24e: or ebx, r12d
    rbx = t261;

    // 0x141deb251: or ecx, esi
    rcx = t262;

    // 0x141deb253: neg ecx
    rcx = t263;

    // 0x141deb25e: sete r8b
    r8 = t264;

    // 0x141deb262: and r8d, esi
    r8 = t265;

    // 0x141deb269: seta cl
    rcx = t266;

    // 0x141deb26c: or ecx, r8d
    rcx = t267;

    // 0x141deb26f: add ecx, r14d
    rcx = t268;

    // 0x141deb272: add ebx, r10d
    rbx = t269;

    // 0x141deb275: sub ebx, ecx
    rbx = t270;

    // 0x141deb281: and r14, rdx
    r14 = t271;

    // 0x141deb284: add ebx, 0x22fc
    rbx = t272;

    // 0x141deb28a: shl rbx, 0x32
    rbx = t273;

    // 0x141deb28e: or r14, rbx
    r14 = t274;

    // 0x141deb291: mov r15, qword ptr [rbp - 0x18]
    r15 = v5434;

    // 0x141deb295: or r15, qword ptr [rbp - 0xe0]
    r15 = v5046;

    // 0x141deb29c: mov r9, r14
    r9 = v7074;

    // 0x141deb29f: neg r9
    r9 = t275;

    // 0x141deb2ac: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3489;

    // 0x141deb2b0: imul rax, rdi
    rax = t276;

    // 0x141deb2be: imul rbx, rdi
    rbx = t277;

    // 0x141deb2cc: imul rcx, rdi
    rcx = t278;

    // 0x141deb2d0: sub rdi, r14
    rdi = t279;

    // 0x141deb2d3: mov rsi, rdi
    rsi = v7120;

    // 0x141deb2d6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3925;

    // 0x141deb2da: imul rsi, rdx
    rsi = t280;

    // 0x141deb2de: mov r8, r9
    r8 = v7092;

    // 0x141deb2e1: sub r8, rsi
    r8 = t281;

    // 0x141deb2e4: add rax, r8
    rax = t282;

    // 0x141deb2e7: add rbx, r8
    rbx = t283;

    // 0x141deb2ea: add rcx, r8
    rcx = t284;

    // 0x141deb2ed: mov r10, qword ptr [rbp - 0x78]
    r10 = v4901;

    // 0x141deb2f1: imul rax, r10
    rax = t285;

    // 0x141deb2f5: add rsi, rax
    rsi = t286;

    // 0x141deb2f8: sub rbx, rax
    rbx = t287;

    // 0x141deb2fb: sub rcx, rax
    rcx = t288;

    // 0x141deb2fe: sub rdi, rsi
    rdi = t289;

    // 0x141deb301: add rsi, r14
    rsi = t290;

    // 0x141deb30c: add rsi, rdi
    rsi = v7208;

    // 0x141deb30f: sub rbx, rdi
    rbx = v7184;

    // 0x141deb312: sub rcx, rdi
    rcx = v7192;

    // 0x141deb315: mov rax, rbx
    rax = v7239;

    // 0x141deb318: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5511;

    // 0x141deb320: add rsi, rax
    rsi = v7231;

    // 0x141deb323: sub rcx, rax
    rcx = v7247;

    // 0x141deb326: sub rbx, rax
    rbx = v7239;

    // 0x141deb331: add rsi, rcx
    rsi = v7263;

    // 0x141deb334: sub rbx, rcx
    rbx = v7279;

    // 0x141deb337: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6663;

    // 0x141deb33f: add rbx, rsi
    rbx = v7302;

    // 0x141deb342: or rcx, rdi
    rcx = v7257;

    // 0x141deb345: or rcx, r13
    rcx = v6303;

    // 0x141deb356: mov rax, qword ptr [rbp - 0x38]
    rax = v3502;

    // 0x141deb35a: imul r8, rax
    r8 = t291;

    // 0x141deb362: add r8, rax
    r8 = v7359;

    // 0x141deb365: or rdx, r10
    rdx = t292;

    // 0x141deb368: or rdx, r15
    rdx = v7377;

    // 0x141deb36f: mov r13, qword ptr [rbp - 0x128]
    r13 = v3515;

    // 0x141deb376: sub r13, r14
    r13 = t293;

    // 0x141deb379: mov r15, rdx
    r15 = v7384;

    // 0x141deb37c: imul r15, r13
    r15 = t294;

    // 0x141deb380: mov eax, r11d
    rax = t295;

    // 0x141deb383: and eax, 0x1f368d5
    rax = t296;

    // 0x141deb388: add eax, eax
    rax = t297;

    // 0x141deb38a: neg eax
    rax = t298;

    // 0x141deb38c: lea esi, [r11 + rax]
    rsi = t299;

    // 0x141deb390: add esi, 0x3f368d5
    rsi = t300;

    // 0x141deb396: lea r12d, [r11 + 0x3f368d5]
    r12 = t301;

    // 0x141deb39d: mov eax, r11d
    rax = t302;

    // 0x141deb3a5: and eax, ecx
    rax = t303;

    // 0x141deb3a7: and r12d, ecx
    r12 = t304;

    // 0x141deb3aa: and esi, ecx
    rsi = t305;

    // 0x141deb3ac: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3000;

    // 0x141deb3b3: mov r11d, edi
    r11 = t306;

    // 0x141deb3b6: and r11d, ecx
    r11 = t307;

    // 0x141deb3b9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2978;

    // 0x141deb3c0: and r10d, 0x4a1acf
    r10 = t308;

    // 0x141deb3cc: seta cl
    rcx = t309;

    // 0x141deb3d2: mov r12, rdi
    r12 = v7491;

    // 0x141deb3d5: adc r12d, 0x250d67
    r12 = t310;

    // 0x141deb3dc: mov eax, r12d
    rax = t310;

    // 0x141deb3df: sub eax, r10d
    rax = t311;

    // 0x141deb3e2: sub eax, ecx
    rax = t312;

    // 0x141deb3e4: mov edi, eax
    rdi = t312;

    // 0x141deb3e6: shl rax, 0x1a
    rax = t313;

    // 0x141deb3ea: or rsi, rax
    rsi = t314;

    // 0x141deb3f2: and edi, eax
    rdi = t315;

    // 0x141deb3f4: and r12d, eax
    r12 = t316;

    // 0x141deb3f7: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3042;

    // 0x141deb3fe: and edx, 0x4c4
    rdx = t317;

    // 0x141deb406: add r10d, ecx
    r10 = t318;

    // 0x141deb409: sete al
    rax = t319;

    // 0x141deb40c: and eax, ecx
    rax = t320;

    // 0x141deb413: seta cl
    rcx = t321;

    // 0x141deb416: or ecx, eax
    rcx = t322;

    // 0x141deb418: or ecx, edx
    rcx = t323;

    // 0x141deb41d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x141deb424: mov rax, qword ptr [rbp - 0x40]
    rax = v6685;

    // 0x141deb436: mov rax, qword ptr [rbp - 0x48]
    rax = v3022;

    // 0x141deb43a: adc ax, 0
    rax = t324;

    // 0x141deb43e: sub eax, ecx
    rax = t325;

    // 0x141deb44a: and rsi, rcx
    rsi = t326;

    // 0x141deb44d: add eax, 0xa62
    rax = t327;

    // 0x141deb452: shl rax, 0x34
    rax = t328;

    // 0x141deb456: or rsi, rax
    rsi = t329;

    // 0x141deb463: imul rax, rsi
    rax = t330;

    // 0x141deb467: sub r9, r15
    r9 = t331;

    // 0x141deb46a: add rax, r9
    rax = t332;

    // 0x141deb472: sub r13, r15
    r13 = t333;

    // 0x141deb475: sub r13, rax
    r13 = v7795;

    // 0x141deb478: add r9, rsi
    r9 = t334;

    // 0x141deb47b: add r15, r14
    r15 = t335;

    // 0x141deb47e: sub r9, rax
    r9 = v7811;

    // 0x141deb481: add r15, rax
    r15 = v7819;

    // 0x141deb489: sub r9, r13
    r9 = v7827;

    // 0x141deb48c: add r15, r13
    r15 = v7835;

    // 0x141deb494: add r15, r9
    r15 = v7855;

    // 0x141deb4a1: mov r13, qword ptr [rbp - 0x58]
    r13 = v2807;

    // 0x141deb4a8: mov r10, qword ptr [rbp - 0x148]
    r10 = v3554;

    // 0x141deb4af: sub rax, r10
    rax = v7879;

    // 0x141deb4bc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3541;

    // 0x141deb4c3: sbb rdx, rdi
    rdx = v7896;

    // 0x141deb4eb: mov dl, byte ptr [rbp - 4]
    rdx = t336;

    // 0x141deb4ee: or dl, byte ptr [rbp - 6]
    rdx = t337;

    // 0x141deb4f1: mov r14b, byte ptr [rbp - 0xb]
    r14 = t338;

    // 0x141deb4f5: mov al, byte ptr [rbp - 5]
    rax = t339;

    // 0x141deb4f8: or al, r14b
    rax = t340;

    // 0x141deb4fb: or dl, al
    rdx = t341;

    // 0x141deb4fd: mov r8d, edx
    r8 = t342;

    // 0x141deb504: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4280;

    // 0x141deb519: movzx r8d, r8b
    r8 = t343;

    // 0x141deb51d: mov r9d, r8d
    r9 = t343;

    // 0x141deb52e: add rcx, r10
    rcx = v7886;

    // 0x141deb553: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3567;

    // 0x141deb55a: imul rcx, rsi
    rcx = t344;

    // 0x141deb55e: mov r10, qword ptr [rbp - 0x50]
    r10 = v7339;

    // 0x141deb566: add rcx, rsi
    rcx = v8091;

    // 0x141deb57b: mov r15, r13
    r15 = v7877;

    // 0x141deb581: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3580;

    // 0x141deb588: sub rcx, rdi
    rcx = v8126;

    // 0x141deb598: mov r11, qword ptr [rbp - 0x20]
    r11 = v5511;

    // 0x141deb59f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6663;

    // 0x141deb5aa: add r8, rdi
    r8 = v8133;

    // 0x141deb5c3: mov r13, qword ptr [rbp - 0x70]
    r13 = v6303;

    // 0x141deb5c7: or rcx, r13
    rcx = v8207;

    // 0x141deb5ca: imul rcx, qword ptr [rbp - 0x160]
    rcx = v3457;

    // 0x141deb5dc: mov r8, qword ptr [rbp - 0x168]
    r8 = v3427;

    // 0x141deb5e3: imul rsi, r8
    rsi = t345;

    // 0x141deb5f4: imul rdi, r8
    rdi = t346;

    // 0x141deb5f8: add rsi, rcx
    rsi = t347;

    // 0x141deb5fb: sub rdi, rcx
    rdi = t348;

    // 0x141deb602: add rdi, rsi
    rdi = v8248;

    // 0x141deb60d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3595;

    // 0x141deb614: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5541;

    // 0x141deb61b: sub rsi, rcx
    rsi = t349;

    // 0x141deb61e: mov r14, r10
    r14 = v8097;

    // 0x141deb625: add rsi, rcx
    rsi = v8287;

    // 0x141deb63a: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3608;

    // 0x141deb649: add rcx, rsi
    rcx = v8326;

    // 0x141deb654: mov r8, qword ptr [rbp - 0x158]
    r8 = v3621;

    // 0x141deb65b: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5107;

    // 0x141deb662: sub r8, rdi
    r8 = v8355;

    // 0x141deb665: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7384;

    // 0x141deb669: imul rcx, r8
    rcx = t350;

    // 0x141deb66d: add rdi, rcx
    rdi = v8369;

    // 0x141deb67a: mov r9, qword ptr [rbp - 0x98]
    r9 = v2794;

    // 0x141deb685: sub rsi, rdi
    rsi = t351;

    // 0x141deb688: mov r10, rdi
    r10 = v8373;

    // 0x141deb695: add rdi, rsi
    rdi = t352;

    // 0x141deb69c: add rcx, rdi
    rcx = v8369;

    // 0x141deb69f: sub r8, rcx
    r8 = t353;

    // 0x141deb6af: mov rsi, r9
    rsi = v8383;

    // 0x141deb6b2: sub rsi, r10
    rsi = t354;

    // 0x141deb6b5: add rsi, rcx
    rsi = t355;

    // 0x141deb6b8: lea rcx, [r10 + rdi]
    rcx = v8397;

    // 0x141deb6bc: sub rsi, rdi
    rsi = v8448;

    // 0x141deb6bf: mov rdi, r8
    rdi = v8421;

    // 0x141deb6c6: add rcx, rdi
    rcx = v8456;

    // 0x141deb6c9: sub rsi, rdi
    rsi = v8458;

    // 0x141deb6d6: add rdi, rsi
    rdi = t356;

    // 0x141deb6dd: mov r11, rdx
    r11 = v8162;

    // 0x141deb6e0: add rdi, rcx
    rdi = v8472;

    // 0x141deb6ed: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4464;

    // 0x141deb6f4: imul rcx, rsi
    rcx = t357;

    // 0x141deb6fc: add rcx, rsi
    rcx = v8514;

    // 0x141deb6ff: mov r10, qword ptr [rbp - 0x180]
    r10 = v3649;

    // 0x141deb717: mov r9, qword ptr [rbp - 0x188]
    r9 = v3636;

    // 0x141deb731: mov r8, r9
    r8 = v8564;

    // 0x141deb73c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2835;

    // 0x141deb747: mov dl, byte ptr [rbp - 9]
    rdx = t358;

    // 0x141deb74a: and dl, byte ptr [rbp - 8]
    rdx = t359;

    // 0x141deb74d: and dl, byte ptr [rbp - 0xa]
    rdx = t360;

    // 0x141deb750: movzx edx, dl
    rdx = t361;

    // 0x141deb757: mov eax, dword ptr [rbp - 0x64]
    rax = t362;

    // 0x141deb75a: and al, byte ptr [rbp - 7]
    rax = t363;

    // 0x141deb75d: and al, byte ptr [rbp - 0x30]
    rax = t364;

    // 0x141deb763: mov rax, qword ptr [rbp - 0xf8]
    rax = v5967;

    // 0x141deb775: add rdx, r8
    rdx = v8677;

    // 0x141deb778: add rax, qword ptr [rbp - 0xb8]
    rax = v2938;

    // 0x141deb7b8: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3662;

    // 0x141deb7bf: lea rdx, [rcx + rdi]
    rdx = t365;

    // 0x141deb7c3: imul rdx, qword ptr [rbp - 0x38]
    rdx = t366;

    // 0x141deb7d2: imul rsi, rdi
    rsi = t367;

    // 0x141deb7d6: add rsi, rcx
    rsi = t368;

    // 0x141deb7d9: sub rsi, rdx
    rsi = t369;

    // 0x141deb7e0: add rdx, rax
    rdx = t370;

    // 0x141deb7ed: add rax, rdx
    rax = t371;

    // 0x141deb7f0: add rax, rsi
    rax = v8806;

    // 0x141deb805: add rcx, qword ptr [rbp - 0x130]
    rcx = t372;

    // 0x141deb80c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4901;

    // 0x141deb810: imul rcx, r10
    rcx = t373;

    // 0x141deb81e: sub rax, rcx
    rax = t374;

    // 0x141deb821: mov r9, qword ptr [rbp - 0x20]
    r9 = v5511;

    // 0x141deb829: add rax, rcx
    rax = v8845;

    // 0x141deb82c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6140;

    // 0x141deb833: sub rdx, rax
    rdx = t375;

    // 0x141deb840: add rcx, rdx
    rcx = t376;

    // 0x141deb847: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6525;

    // 0x141deb84e: sub rdx, rax
    rdx = t377;

    // 0x141deb851: sub rdx, rcx
    rdx = v8899;

    // 0x141deb854: mov rsi, rdx
    rsi = v8907;

    // 0x141deb861: add rdx, rsi
    rdx = t378;

    // 0x141deb864: add rax, qword ptr [rbp - 0xb0]
    rax = t379;

    // 0x141deb86b: add rax, rcx
    rax = v8927;

    // 0x141deb878: add rcx, rax
    rcx = t380;

    // 0x141deb87f: add rcx, rdx
    rcx = v8945;

    // 0x141deb894: mov rax, qword ptr [rbp - 0x80]
    rax = v3925;

    // 0x141deb898: imul r8, rax
    r8 = t381;

    // 0x141deb8ae: imul rdi, rax
    rdi = t382;

    // 0x141deb8bc: lea rcx, [rdi + rax]
    rcx = t383;

    // 0x141deb8c0: imul rcx, r10
    rcx = t384;

    // 0x141deb8c4: sub rdi, rcx
    rdi = t385;

    // 0x141deb8d1: add rdx, rdi
    rdx = t386;

    // 0x141deb8d9: sub rdi, rdx
    rdi = v9008;

    // 0x141deb8e6: add rsi, rdi
    rsi = t387;

    // 0x141deb8ed: sub rdi, rsi
    rdi = v9030;

    // 0x141deb8f0: add rax, rdi
    rax = t388;

    // 0x141deb8f7: sub rdi, rax
    rdi = v9052;

    // 0x141deb8fa: mov r9, rdi
    r9 = v9072;

    // 0x141deb907: add rdi, r9
    rdi = t389;

    // 0x141deb90e: add r8, qword ptr [rbp - 0xa8]
    r8 = t390;

    // 0x141deb915: add r8, rcx
    r8 = t391;

    // 0x141deb918: add r8, rdx
    r8 = v9104;

    // 0x141deb91b: add r8, rsi
    r8 = v9112;

    // 0x141deb91e: mov rcx, r8
    rcx = v9120;

    // 0x141deb921: add rcx, rax
    rcx = v9128;

    // 0x141deb924: add rcx, rdi
    rcx = v9130;

    // 0x141deb927: add rcx, qword ptr [rbp - 0x40]
    rcx = t392;

    // 0x141deb935: add rax, rcx
    rax = t393;

    // 0x141deb93f: pop rbp
    rbp = v2057;

    // 0x1403bddcc: mov rsp, r12
    rsp = v7681;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7324;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7369;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7867;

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
    r9 = v8103;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8175;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8268;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8305;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8336;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8504;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8524;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8814;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9246;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9190;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9190;

    // 0x1401b0898: imul rdx, rax
    rdx = t394;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9320;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t395;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9320;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t396;

    // 0x1401b08aa: shr rbx, cl
    rbx = t397;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t398;

    // 0x1401b08b0: imul rbx, rax
    rbx = t399;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t400;

    // 0x1401b08c1: imul rax, rbx
    rax = t401;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t402;

    // 0x1401b08d2: xor rcx, rax
    rcx = t403;

    // 0x1401b08df: imul rax, rbx
    rax = t404;

    // 0x1401b08ed: xor r8, rax
    r8 = t405;

    // 0x1401b08fa: imul rax, rbx
    rax = t406;

    // 0x1401b0905: sub r9, rax
    r9 = t407;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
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
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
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
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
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

    // 0x14049051c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400fae00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400fae11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dea4f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dea50e: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x141dea536: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe7a1abba10626ede;

    // 0x141dea53f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2835;

    // 0x141dea54d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x141dea578: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0xfc;
    *(uint8_t*)0x7fff001fec9e = 0xaa;
    *(uint8_t*)0x7fff001fec9d = 0x3e;
    *(uint8_t*)0x7fff001fec9c = 0x62;
    *(uint8_t*)0x7fff001fec9b = 0x3f;
    *(uint8_t*)0x7fff001fec9a = 0x10;
    *(uint8_t*)0x7fff001fec99 = 0x6b;
    *(uint64_t*)0x7fff001fec98 = v2911;

    // 0x141dea58e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2938;

    // 0x141dea599: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2957;

    // 0x141dea5aa: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t492;
    *(uint8_t*)0x7fff001fed96 = t493;
    *(uint8_t*)0x7fff001fed95 = t494;
    *(uint8_t*)0x7fff001fed94 = t495;
    *(uint8_t*)0x7fff001fed93 = t496;
    *(uint8_t*)0x7fff001fed92 = t497;
    *(uint8_t*)0x7fff001fed91 = t498;
    *(uint64_t*)0x7fff001fed90 = v2978;

    // 0x141dea5bb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t499;
    *(uint8_t*)0x7fff001fecfe = t500;
    *(uint8_t*)0x7fff001fecfd = t501;
    *(uint8_t*)0x7fff001fecfc = t502;
    *(uint8_t*)0x7fff001fecfb = t503;
    *(uint8_t*)0x7fff001fecfa = t504;
    *(uint8_t*)0x7fff001fecf9 = t505;
    *(uint64_t*)0x7fff001fecf8 = v3000;

    // 0x141dea5c9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t506;
    *(uint8_t*)0x7fff001fedee = t507;
    *(uint8_t*)0x7fff001feded = t508;
    *(uint8_t*)0x7fff001fedec = t509;
    *(uint8_t*)0x7fff001fedeb = t510;
    *(uint8_t*)0x7fff001fedea = t511;
    *(uint8_t*)0x7fff001fede9 = t512;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x141dea5d4: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t513;
    *(uint8_t*)0x7fff001fecf6 = t514;
    *(uint8_t*)0x7fff001fecf5 = t515;
    *(uint8_t*)0x7fff001fecf4 = t516;
    *(uint8_t*)0x7fff001fecf3 = t517;
    *(uint8_t*)0x7fff001fecf2 = t518;
    *(uint8_t*)0x7fff001fecf1 = t519;
    *(uint64_t*)0x7fff001fecf0 = v3042;

    // 0x141dea5db: mov edx, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x141dea5de: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t521;
    *(uint8_t*)0x7fff001fed1e = t522;
    *(uint8_t*)0x7fff001fed1d = t523;
    *(uint8_t*)0x7fff001fed1c = t524;
    *(uint8_t*)0x7fff001fed1b = t525;
    *(uint8_t*)0x7fff001fed1a = t526;
    *(uint8_t*)0x7fff001fed19 = t527;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141dea5e5: and edx, 0x14b6351
    *(bytes<0>*)<sym> = t528;

    // 0x141dea5eb: add edx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141dea5f2: lea ebx, [r8 + rsi]
    *(bytes<0>*)<sym> = t530;

    // 0x141dea5fc: and ebx, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x141dea5ff: neg edx
    *(bytes<0>*)<sym> = t532;

    // 0x141dea601: lea eax, [r8 + rdx]
    *(bytes<0>*)<sym> = t533;

    // 0x141dea605: add eax, 0x34b6351
    *(bytes<0>*)<sym> = t534;

    // 0x141dea60a: and eax, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x141dea60d: mov edx, edi
    *(bytes<0>*)<sym> = t536;

    // 0x141dea60f: and edx, 0x3e30327
    *(bytes<0>*)<sym> = t537;

    // 0x141dea617: cmp ebx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x141dea61f: cmp eax, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x141dea625: add r10d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x141dea62e: lea r11d, [r10 + r13]
    *(bytes<0>*)<sym> = t541;

    // 0x141dea635: sub r11d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141dea638: sub r11d, esi
    *(bytes<0>*)<sym> = t543;

    // 0x141dea64a: and r8d, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x141dea64d: and r14d, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141dea650: mov ebx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x141dea653: and ebx, 0x147
    *(bytes<0>*)<sym> = t547;

    // 0x141dea65c: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t548;

    // 0x141dea667: and r11d, edi
    *(bytes<0>*)<sym> = t549;

    // 0x141dea66c: cmp r8d, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x141dea673: or edi, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x141dea679: cmp r14d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x141dea680: add edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141dea682: neg edx
    *(bytes<0>*)<sym> = t554;

    // 0x141dea687: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t555;

    // 0x141dea691: and r8d, esi
    *(bytes<0>*)<sym> = t556;

    // 0x141dea694: or r8d, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x141dea697: add r8d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x141dea69a: add edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t559;

    // 0x141dea69d: sub edi, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x141dea6a0: add edi, 0x8a3
    *(bytes<0>*)<sym> = t561;

    // 0x141dea6ba: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t562;
    *(uint8_t*)0x7fff001fecce = t563;
    *(uint8_t*)0x7fff001feccd = t564;
    *(uint8_t*)0x7fff001feccc = t565;
    *(uint8_t*)0x7fff001feccb = t566;
    *(uint8_t*)0x7fff001fecca = t567;
    *(uint8_t*)0x7fff001fecc9 = t568;
    *(uint64_t*)0x7fff001fecc8 = v3427;

    // 0x141dea6ea: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t569;
    *(uint8_t*)0x7fff001fecd6 = t570;
    *(uint8_t*)0x7fff001fecd5 = t571;
    *(uint8_t*)0x7fff001fecd4 = t572;
    *(uint8_t*)0x7fff001fecd3 = t573;
    *(uint8_t*)0x7fff001fecd2 = t574;
    *(uint8_t*)0x7fff001fecd1 = t575;
    *(uint64_t*)0x7fff001fecd0 = v3457;

    // 0x141dea6f5: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xa0;
    *(uint8_t*)0x7fff001fed86 = 0x35;
    *(uint8_t*)0x7fff001fed85 = 0x9f;
    *(uint8_t*)0x7fff001fed84 = 0x2f;
    *(uint8_t*)0x7fff001fed83 = 0xe8;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0x38;
    *(uint64_t*)0x7fff001fed80 = v3476;

    // 0x141dea701: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t576;
    *(uint8_t*)0x7fff001fede6 = t577;
    *(uint8_t*)0x7fff001fede5 = t578;
    *(uint8_t*)0x7fff001fede4 = t579;
    *(uint8_t*)0x7fff001fede3 = t580;
    *(uint8_t*)0x7fff001fede2 = t581;
    *(uint8_t*)0x7fff001fede1 = t582;
    *(uint64_t*)0x7fff001fede0 = v3489;

    // 0x141dea70a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t583;
    *(uint8_t*)0x7fff001fedfe = t584;
    *(uint8_t*)0x7fff001fedfd = t585;
    *(uint8_t*)0x7fff001fedfc = t586;
    *(uint8_t*)0x7fff001fedfb = t587;
    *(uint8_t*)0x7fff001fedfa = t588;
    *(uint8_t*)0x7fff001fedf9 = t589;
    *(uint64_t*)0x7fff001fedf8 = v3502;

    // 0x141dea713: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3515;

    // 0x141dea722: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3528;

    // 0x141dea731: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3541;

    // 0x141dea740: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3554;

    // 0x141dea74f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t590;
    *(uint8_t*)0x7fff001feda6 = t591;
    *(uint8_t*)0x7fff001feda5 = t592;
    *(uint8_t*)0x7fff001feda4 = t593;
    *(uint8_t*)0x7fff001feda3 = t594;
    *(uint8_t*)0x7fff001feda2 = t595;
    *(uint8_t*)0x7fff001feda1 = t596;
    *(uint64_t*)0x7fff001feda0 = v3567;

    // 0x141dea75e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3580;

    // 0x141dea775: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t597;
    *(uint8_t*)0x7fff001fecc6 = t598;
    *(uint8_t*)0x7fff001fecc5 = t599;
    *(uint8_t*)0x7fff001fecc4 = t600;
    *(uint8_t*)0x7fff001fecc3 = t601;
    *(uint8_t*)0x7fff001fecc2 = t602;
    *(uint8_t*)0x7fff001fecc1 = t603;
    *(uint64_t*)0x7fff001fecc0 = v3595;

    // 0x141dea784: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3608;

    // 0x141dea793: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t604;
    *(uint8_t*)0x7fff001fecde = t605;
    *(uint8_t*)0x7fff001fecdd = t606;
    *(uint8_t*)0x7fff001fecdc = t607;
    *(uint8_t*)0x7fff001fecdb = t608;
    *(uint8_t*)0x7fff001fecda = t609;
    *(uint8_t*)0x7fff001fecd9 = t610;
    *(uint64_t*)0x7fff001fecd8 = v3621;

    // 0x141dea7aa: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3636;

    // 0x141dea7b9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3649;

    // 0x141dea7c8: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t611;
    *(uint8_t*)0x7fff001feca6 = t612;
    *(uint8_t*)0x7fff001feca5 = t613;
    *(uint8_t*)0x7fff001feca4 = t614;
    *(uint8_t*)0x7fff001feca3 = t615;
    *(uint8_t*)0x7fff001feca2 = t616;
    *(uint8_t*)0x7fff001feca1 = t617;
    *(uint64_t*)0x7fff001feca0 = v3662;

    // 0x141dea7d9: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x141dea829: mov byte ptr [rsi + rcx], bl
    *(uint8_t*)0x7fff001ff080 = 0x0;

    // 0x141dea860: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x141dea89e: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001ff0a7 = t618;
    *(uint8_t*)0x7fff001ff0a6 = t619;
    *(uint8_t*)0x7fff001ff0a5 = t620;
    *(uint8_t*)0x7fff001ff0a4 = t621;
    *(uint8_t*)0x7fff001ff0a3 = t622;
    *(uint8_t*)0x7fff001ff0a2 = t623;
    *(uint8_t*)0x7fff001ff0a1 = t624;
    *(uint64_t*)0x7fff001ff0a0 = v3634;

    // 0x141dea8b2: mov edx, r10d
    *(bytes<0>*)<sym> = t625;

    // 0x141dea8b5: shr edx, 0x1f
    *(bytes<0>*)<sym> = t626;

    // 0x141dea8f4: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t627;
    *(uint8_t*)0x7fff001fee16 = t628;
    *(uint8_t*)0x7fff001fee15 = t629;
    *(uint8_t*)0x7fff001fee14 = t630;
    *(uint8_t*)0x7fff001fee13 = t631;
    *(uint8_t*)0x7fff001fee12 = t632;
    *(uint8_t*)0x7fff001fee11 = t633;
    *(uint64_t*)0x7fff001fee10 = v3593;

    // 0x141dea8f8: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001ff057 = t627;
    *(uint8_t*)0x7fff001ff056 = t628;
    *(uint8_t*)0x7fff001ff055 = t629;
    *(uint8_t*)0x7fff001ff054 = t630;
    *(uint8_t*)0x7fff001ff053 = t631;
    *(uint8_t*)0x7fff001ff052 = t632;
    *(uint8_t*)0x7fff001ff051 = t633;
    *(uint64_t*)0x7fff001ff050 = v3593;

    // 0x141dea93b: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001ff04f = t627;
    *(uint8_t*)0x7fff001ff04e = t628;
    *(uint8_t*)0x7fff001ff04d = t629;
    *(uint8_t*)0x7fff001ff04c = t630;
    *(uint8_t*)0x7fff001ff04b = t631;
    *(uint8_t*)0x7fff001ff04a = t632;
    *(uint8_t*)0x7fff001ff049 = t633;
    *(uint64_t*)0x7fff001ff048 = v3593;

    // 0x141dea9c6: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x8e1e1f42dfcaec2b;

    // 0x141dea9c9: setb byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = 0x1;

    // 0x141dea9d9: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x8e1e1f42dfcaec2c;

    // 0x141dea9df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4280;

    // 0x141deaa13: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x88;
    *(uint8_t*)0x7fff001fedde = 0x89;
    *(uint8_t*)0x7fff001feddd = 0xfd;
    *(uint8_t*)0x7fff001feddc = 0xaa;
    *(uint8_t*)0x7fff001feddb = 0x97;
    *(uint8_t*)0x7fff001fedda = 0xf9;
    *(uint8_t*)0x7fff001fedd9 = 0x3a;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x141deaa42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4414;

    // 0x141deab14: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t634;
    *(uint8_t*)0x7fff001fed16 = t635;
    *(uint8_t*)0x7fff001fed15 = t636;
    *(uint8_t*)0x7fff001fed14 = t637;
    *(uint8_t*)0x7fff001fed13 = t638;
    *(uint8_t*)0x7fff001fed12 = t639;
    *(uint8_t*)0x7fff001fed11 = t640;
    *(uint64_t*)0x7fff001fed10 = v4464;

    // 0x141deab59: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t641;
    *(uint8_t*)0x7fff001fedb6 = t642;
    *(uint8_t*)0x7fff001fedb5 = t643;
    *(uint8_t*)0x7fff001fedb4 = t644;
    *(uint8_t*)0x7fff001fedb3 = t645;
    *(uint8_t*)0x7fff001fedb2 = t646;
    *(uint8_t*)0x7fff001fedb1 = t647;
    *(uint64_t*)0x7fff001fedb0 = v3925;

    // 0x141deab64: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t648;
    *(uint8_t*)0x7fff001fee0e = t649;
    *(uint8_t*)0x7fff001fee0d = t650;
    *(uint8_t*)0x7fff001fee0c = t651;
    *(uint8_t*)0x7fff001fee0b = t652;
    *(uint8_t*)0x7fff001fee0a = t653;
    *(uint8_t*)0x7fff001fee09 = t654;
    *(uint64_t*)0x7fff001fee08 = v4740;

    // 0x141deab77: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141deab89: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t655;
    *(uint8_t*)0x7fff001fed06 = t656;
    *(uint8_t*)0x7fff001fed05 = t657;
    *(uint8_t*)0x7fff001fed04 = t658;
    *(uint8_t*)0x7fff001fed03 = t659;
    *(uint8_t*)0x7fff001fed02 = t660;
    *(uint8_t*)0x7fff001fed01 = t661;
    *(uint64_t*)0x7fff001fed00 = v4776;

    // 0x141deabe1: cmp r13, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x141deabec: and ecx, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x141deabf1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v4901;

    // 0x141deac5b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t671;
    *(uint8_t*)0x7fff001fedf6 = t672;
    *(uint8_t*)0x7fff001fedf5 = t673;
    *(uint8_t*)0x7fff001fedf4 = t674;
    *(uint8_t*)0x7fff001fedf3 = t675;
    *(uint8_t*)0x7fff001fedf2 = t676;
    *(uint8_t*)0x7fff001fedf1 = t677;
    *(uint64_t*)0x7fff001fedf0 = v5027;

    // 0x141deac69: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5046;

    // 0x141deac94: cmp r13, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x141deaca6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5107;

    // 0x141deacb1: mov byte ptr [rbp - 9], dil
    *(uint8_t*)0x7fff001fee27 = t679;
    *(uint8_t*)0x7fff001fee27 = t679;

    // 0x141deace8: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5168;

    // 0x141dead00: cmp r15, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x141dead07: mov byte ptr [rbp - 0xa], r15b
    *(uint8_t*)0x7fff001fee26 = t681;
    *(uint8_t*)0x7fff001fee26 = t681;

    // 0x141dead44: cmp r11, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x141dead8c: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5086;

    // 0x141deadc6: mov ecx, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x141deadcf: movzx ecx, cl
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x141deadd4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5434;

    // 0x141deaddc: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5452;

    // 0x141deadef: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5478;

    // 0x141deae0c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5511;

    // 0x141deae14: mov r15d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141deae1c: and r15d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x141deae22: add r14d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141deae25: and r14d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x141deae30: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5541;

    // 0x141deae42: mov r11d, r13d
    *(bytes<0>*)<sym> = t689;

    // 0x141deae45: and r11d, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x141deae4b: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141deae55: add r13d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x141deae6d: add eax, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x141deae70: and r15d, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x141deae76: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141deae80: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141deaf0c: cmp r9, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x141deaf0f: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t694;
    *(uint8_t*)0x7fff001fee2a = t694;

    // 0x141deaf17: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t695;
    *(uint8_t*)0x7fff001fee29 = t695;

    // 0x141deaf57: cmp r15, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x141deaf61: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5967;

    // 0x141deaf68: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t697;
    *(uint8_t*)0x7fff001fee2b = t697;

    // 0x141deaf98: mov r9d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x141deafb0: cmp r15, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x141deafb6: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t700;
    *(uint32_t*)0x7fff001fedcc = t701;

    // 0x141deafb9: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t702;
    *(uint8_t*)0x7fff001fee2c = t702;

    // 0x141deafec: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t703;
    *(uint8_t*)0x7fff001fed46 = t704;
    *(uint8_t*)0x7fff001fed45 = t705;
    *(uint8_t*)0x7fff001fed44 = t706;
    *(uint8_t*)0x7fff001fed43 = t707;
    *(uint8_t*)0x7fff001fed42 = t708;
    *(uint8_t*)0x7fff001fed41 = t709;
    *(uint64_t*)0x7fff001fed40 = v6140;

    // 0x141deb07f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x85a70b4ea1fbd795;

    // 0x141deb085: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141deb0c1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbaa9e89dbc75c6e1;

    // 0x141deb0c8: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141deb105: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7689b1d02ee85c43;

    // 0x141deb10c: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141deb13c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xb7;
    *(uint8_t*)0x7fff001fed4e = 0xf0;
    *(uint8_t*)0x7fff001fed4d = 0xf0;
    *(uint8_t*)0x7fff001fed4c = 0x94;
    *(uint8_t*)0x7fff001fed4b = 0xc5;
    *(uint8_t*)0x7fff001fed4a = 0x6;
    *(uint8_t*)0x7fff001fed49 = 0x4f;
    *(uint64_t*)0x7fff001fed48 = v6525;

    // 0x141deb19e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6663;

    // 0x141deb1a9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t710;
    *(uint8_t*)0x7fff001fedf6 = t711;
    *(uint8_t*)0x7fff001fedf5 = t712;
    *(uint8_t*)0x7fff001fedf4 = t713;
    *(uint8_t*)0x7fff001fedf3 = t714;
    *(uint8_t*)0x7fff001fedf2 = t715;
    *(uint8_t*)0x7fff001fedf1 = t716;
    *(uint64_t*)0x7fff001fedf0 = v6685;

    // 0x141deb1b9: mov ecx, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x141deb1bc: and ecx, esi
    *(bytes<0>*)<sym> = t718;

    // 0x141deb1be: add ecx, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x141deb1c0: lea edi, [r11 + rsi]
    *(bytes<0>*)<sym> = t720;

    // 0x141deb1c9: and edi, eax
    *(bytes<0>*)<sym> = t721;

    // 0x141deb1cb: neg ecx
    *(bytes<0>*)<sym> = t722;

    // 0x141deb1cd: lea edx, [r11 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x141deb1d1: add edx, 0xddcbe3
    *(bytes<0>*)<sym> = t724;

    // 0x141deb1d7: and edx, eax
    *(bytes<0>*)<sym> = t725;

    // 0x141deb1e0: and ecx, 0x126924c
    *(bytes<0>*)<sym> = t726;

    // 0x141deb1e9: cmp edi, esi
    *(bytes<0>*)<sym> = t727;

    // 0x141deb1f1: cmp edx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x141deb1fe: lea ebx, [r8 + rdi]
    *(bytes<0>*)<sym> = t729;

    // 0x141deb208: lea r10d, [rbx + r9]
    *(bytes<0>*)<sym> = t730;

    // 0x141deb20f: and edi, eax
    *(bytes<0>*)<sym> = t731;

    // 0x141deb211: sub r10d, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x141deb214: sub r10d, esi
    *(bytes<0>*)<sym> = t733;

    // 0x141deb217: and eax, r10d
    *(bytes<0>*)<sym> = t734;

    // 0x141deb22f: and r14d, 0x5f9
    *(bytes<0>*)<sym> = t735;

    // 0x141deb239: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t736;

    // 0x141deb243: and r12d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x141deb248: cmp edi, r9d
    *(bytes<0>*)<sym> = t738;

    // 0x141deb24e: or ebx, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x141deb251: or ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x141deb253: neg ecx
    *(bytes<0>*)<sym> = t741;

    // 0x141deb258: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t742;

    // 0x141deb262: and r8d, esi
    *(bytes<0>*)<sym> = t743;

    // 0x141deb267: cmp eax, edi
    *(bytes<0>*)<sym> = t744;

    // 0x141deb26c: or ecx, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141deb26f: add ecx, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x141deb272: add ebx, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x141deb275: sub ebx, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x141deb284: add ebx, 0x22fc
    *(bytes<0>*)<sym> = t749;

    // 0x141deb308: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7083;

    // 0x141deb329: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6303;

    // 0x141deb348: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7339;

    // 0x141deb36b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t750;
    *(uint8_t*)0x7fff001fedfe = t751;
    *(uint8_t*)0x7fff001fedfd = t752;
    *(uint8_t*)0x7fff001fedfc = t753;
    *(uint8_t*)0x7fff001fedfb = t754;
    *(uint8_t*)0x7fff001fedfa = t755;
    *(uint8_t*)0x7fff001fedf9 = t756;
    *(uint64_t*)0x7fff001fedf8 = v7384;

    // 0x141deb380: mov eax, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x141deb383: and eax, 0x1f368d5
    *(bytes<0>*)<sym> = t757;

    // 0x141deb388: add eax, eax
    *(bytes<0>*)<sym> = t758;

    // 0x141deb38a: neg eax
    *(bytes<0>*)<sym> = t759;

    // 0x141deb38c: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t760;

    // 0x141deb390: add esi, 0x3f368d5
    *(bytes<0>*)<sym> = t761;

    // 0x141deb396: lea r12d, [r11 + 0x3f368d5]
    *(bytes<0>*)<sym> = t762;

    // 0x141deb39d: mov eax, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x141deb3a5: and eax, ecx
    *(bytes<0>*)<sym> = t763;

    // 0x141deb3a7: and r12d, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x141deb3aa: and esi, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x141deb3b3: mov r11d, edi
    *(bytes<0>*)<sym> = t766;

    // 0x141deb3b6: and r11d, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x141deb3c0: and r10d, 0x4a1acf
    *(bytes<0>*)<sym> = t768;

    // 0x141deb3c9: cmp esi, r12d
    *(bytes<0>*)<sym> = t769;

    // 0x141deb3cf: cmp r12d, eax
    *(bytes<0>*)<sym> = t770;

    // 0x141deb3d5: adc r12d, 0x250d67
    *(bytes<0>*)<sym> = t771;

    // 0x141deb3df: sub eax, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x141deb3e2: sub eax, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x141deb3f2: and edi, eax
    *(bytes<0>*)<sym> = t774;

    // 0x141deb3f4: and r12d, eax
    *(bytes<0>*)<sym> = t775;

    // 0x141deb3fe: and edx, 0x4c4
    *(bytes<0>*)<sym> = t776;

    // 0x141deb406: add r10d, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x141deb40c: and eax, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x141deb410: cmp edi, r12d
    *(bytes<0>*)<sym> = t779;

    // 0x141deb416: or ecx, eax
    *(bytes<0>*)<sym> = t780;

    // 0x141deb418: or ecx, edx
    *(bytes<0>*)<sym> = t781;

    // 0x141deb41a: cmp r12d, r11d
    *(bytes<0>*)<sym> = t782;

    // 0x141deb428: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t783;
    *(uint8_t*)0x7fff001fee46 = t784;
    *(uint8_t*)0x7fff001fee45 = t785;
    *(uint8_t*)0x7fff001fee44 = t786;
    *(uint8_t*)0x7fff001fee43 = t787;
    *(uint8_t*)0x7fff001fee42 = t788;
    *(uint8_t*)0x7fff001fee41 = t789;
    *(uint64_t*)0x7fff001fee40 = v7683;

    // 0x141deb42c: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t790;
    *(uint8_t*)0x7fff001fee4e = t791;
    *(uint8_t*)0x7fff001fee4d = t792;
    *(uint8_t*)0x7fff001fee4c = t793;
    *(uint8_t*)0x7fff001fee4b = t794;
    *(uint8_t*)0x7fff001fee4a = t795;
    *(uint8_t*)0x7fff001fee49 = t796;
    *(uint64_t*)0x7fff001fee48 = v7324;

    // 0x141deb431: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t797;
    *(uint8_t*)0x7fff001fee76 = t798;
    *(uint8_t*)0x7fff001fee75 = t799;
    *(uint8_t*)0x7fff001fee74 = t800;
    *(uint8_t*)0x7fff001fee73 = t801;
    *(uint8_t*)0x7fff001fee72 = t802;
    *(uint8_t*)0x7fff001fee71 = t803;
    *(uint64_t*)0x7fff001fee70 = v7369;

    // 0x141deb43e: sub eax, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x141deb44d: add eax, 0xa62
    *(bytes<0>*)<sym> = t805;

    // 0x141deb4fd: mov r8d, edx
    *(bytes<0>*)<sym> = t806;

    // 0x141deb50b: mov dword ptr [rbp - 0x48], r11d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141deb519: movzx r8d, r8b
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x141deb534: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t809;
    *(uint8_t*)0x7fff001fee8e = t810;
    *(uint8_t*)0x7fff001fee8d = t811;
    *(uint8_t*)0x7fff001fee8c = t812;
    *(uint8_t*)0x7fff001fee8b = t813;
    *(uint8_t*)0x7fff001fee8a = t814;
    *(uint8_t*)0x7fff001fee89 = t815;
    *(uint64_t*)0x7fff001fee88 = v7867;

    // 0x141deb539: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8040;

    // 0x141deb541: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8048;

    // 0x141deb569: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v8103;

    // 0x141deb5ad: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8175;

    // 0x141deb605: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t823;
    *(uint8_t*)0x7fff001fef3e = t824;
    *(uint8_t*)0x7fff001fef3d = t825;
    *(uint8_t*)0x7fff001fef3c = t826;
    *(uint8_t*)0x7fff001fef3b = t827;
    *(uint8_t*)0x7fff001fef3a = t828;
    *(uint8_t*)0x7fff001fef39 = t829;
    *(uint64_t*)0x7fff001fef38 = v8268;

    // 0x141deb628: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t830;
    *(uint8_t*)0x7fff001fef66 = t831;
    *(uint8_t*)0x7fff001fef65 = t832;
    *(uint8_t*)0x7fff001fef64 = t833;
    *(uint8_t*)0x7fff001fef63 = t834;
    *(uint8_t*)0x7fff001fef62 = t835;
    *(uint8_t*)0x7fff001fef61 = t836;
    *(uint64_t*)0x7fff001fef60 = v8305;

    // 0x141deb64c: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8336;

    // 0x141deb734: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t837;
    *(uint8_t*)0x7fff001fef96 = t838;
    *(uint8_t*)0x7fff001fef95 = t839;
    *(uint8_t*)0x7fff001fef94 = t840;
    *(uint8_t*)0x7fff001fef93 = t841;
    *(uint8_t*)0x7fff001fef92 = t842;
    *(uint8_t*)0x7fff001fef91 = t843;
    *(uint64_t*)0x7fff001fef90 = v8504;

    // 0x141deb750: movzx edx, dl
    *(bytes<0>*)<sym> = t844;
    *(bytes<0>*)<sym> = t845;

    // 0x141deb757: mov eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t701;

    // 0x141deb786: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t846;
    *(uint8_t*)0x7fff001fef9e = t847;
    *(uint8_t*)0x7fff001fef9d = t848;
    *(uint8_t*)0x7fff001fef9c = t849;
    *(uint8_t*)0x7fff001fef9b = t850;
    *(uint8_t*)0x7fff001fef9a = t851;
    *(uint8_t*)0x7fff001fef99 = t852;
    *(uint64_t*)0x7fff001fef98 = v8524;

    // 0x141deb78e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8694;

    // 0x141deb796: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8702;

    // 0x141deb7f3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t853;
    *(uint8_t*)0x7fff001fefb6 = t854;
    *(uint8_t*)0x7fff001fefb5 = t855;
    *(uint8_t*)0x7fff001fefb4 = t856;
    *(uint8_t*)0x7fff001fefb3 = t857;
    *(uint8_t*)0x7fff001fefb2 = t858;
    *(uint8_t*)0x7fff001fefb1 = t859;
    *(uint64_t*)0x7fff001fefb0 = v8814;

    // 0x141deb882: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t860;
    *(uint8_t*)0x7fff001fefde = t861;
    *(uint8_t*)0x7fff001fefdd = t862;
    *(uint8_t*)0x7fff001fefdc = t863;
    *(uint8_t*)0x7fff001fefdb = t864;
    *(uint8_t*)0x7fff001fefda = t865;
    *(uint8_t*)0x7fff001fefd9 = t866;
    *(uint64_t*)0x7fff001fefd8 = v8957;

    // 0x1403bddcf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403bddd4;

    // 0x1403bdddc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403bdde0;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t867;
    *(uint8_t*)0x7fff001feff6 = t868;
    *(uint8_t*)0x7fff001feff5 = t869;
    *(uint8_t*)0x7fff001feff4 = t870;
    *(uint8_t*)0x7fff001feff3 = t871;
    *(uint8_t*)0x7fff001feff2 = t872;
    *(uint8_t*)0x7fff001feff1 = t873;
    *(uint64_t*)0x7fff001feff0 = v9210;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t874;
    *(uint8_t*)0x7fff001fefee = t875;
    *(uint8_t*)0x7fff001fefed = t876;
    *(uint8_t*)0x7fff001fefec = t877;
    *(uint8_t*)0x7fff001fefeb = t878;
    *(uint8_t*)0x7fff001fefea = t879;
    *(uint8_t*)0x7fff001fefe9 = t880;
    *(uint64_t*)0x7fff001fefe8 = v9242;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t881;
    *(uint8_t*)0x7fff001fefe6 = t882;
    *(uint8_t*)0x7fff001fefe5 = t883;
    *(uint8_t*)0x7fff001fefe4 = t884;
    *(uint8_t*)0x7fff001fefe3 = t885;
    *(uint8_t*)0x7fff001fefe2 = t886;
    *(uint8_t*)0x7fff001fefe1 = t887;
    *(uint64_t*)0x7fff001fefe0 = v9240;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xd790e0ea105b9108: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t888;
    *(uint8_t*)0xb7df636e95b14a2a = t888;

    // 0xd790e0ea105b910a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t889;
    *(uint8_t*)0xb7df636e95b14a2a = t889;

    // 0xd790e0ea105b910c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t890;
    *(uint8_t*)0xb7df636e95b14a2a = t890;

    // 0xd790e0ea105b910e: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t891;
    *(uint8_t*)0xb7df636e95b14a2a = t891;

    // 0xd790e0ea105b9110: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t892;
    *(uint8_t*)0xb7df636e95b14a2a = t892;

    // 0xd790e0ea105b9112: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t893;
    *(uint8_t*)0xb7df636e95b14a2a = t893;

    // 0xd790e0ea105b9114: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t894;
    *(uint8_t*)0xb7df636e95b14a2a = t894;

    // 0xd790e0ea105b9116: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t895;
    *(uint8_t*)0xb7df636e95b14a2a = t895;

    // 0xd790e0ea105b9118: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t896;
    *(uint8_t*)0xb7df636e95b14a2a = t896;

    // 0xd790e0ea105b911a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t897;
    *(uint8_t*)0xb7df636e95b14a2a = t897;

    // 0xd790e0ea105b911c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t898;
    *(uint8_t*)0xb7df636e95b14a2a = t898;

    // 0xd790e0ea105b911e: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t899;
    *(uint8_t*)0xb7df636e95b14a2a = t899;

    // 0xd790e0ea105b9120: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t900;
    *(uint8_t*)0xb7df636e95b14a2a = t900;

    // 0xd790e0ea105b9122: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t901;
    *(uint8_t*)0xb7df636e95b14a2a = t901;

    // 0xd790e0ea105b9124: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t902;
    *(uint8_t*)0xb7df636e95b14a2a = t902;

    // 0xd790e0ea105b9126: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t903;
    *(uint8_t*)0xb7df636e95b14a2a = t903;

    // 0xd790e0ea105b9128: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t904;
    *(uint8_t*)0xb7df636e95b14a2a = t904;

    // 0xd790e0ea105b912a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t905;
    *(uint8_t*)0xb7df636e95b14a2a = t905;

    // 0xd790e0ea105b912c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t906;
    *(uint8_t*)0xb7df636e95b14a2a = t906;

    // 0xd790e0ea105b912e: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t907;
    *(uint8_t*)0xb7df636e95b14a2a = t907;

    // 0xd790e0ea105b9130: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t908;
    *(uint8_t*)0xb7df636e95b14a2a = t908;

    // 0xd790e0ea105b9132: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t909;
    *(uint8_t*)0xb7df636e95b14a2a = t909;

    // 0xd790e0ea105b9134: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t910;
    *(uint8_t*)0xb7df636e95b14a2a = t910;

    // 0xd790e0ea105b9136: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t911;
    *(uint8_t*)0xb7df636e95b14a2a = t911;

    // 0xd790e0ea105b9138: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t912;
    *(uint8_t*)0xb7df636e95b14a2a = t912;

    // 0xd790e0ea105b913a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t913;
    *(uint8_t*)0xb7df636e95b14a2a = t913;

    // 0xd790e0ea105b913c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t914;
    *(uint8_t*)0xb7df636e95b14a2a = t914;

    // 0xd790e0ea105b913e: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t915;
    *(uint8_t*)0xb7df636e95b14a2a = t915;

    // 0xd790e0ea105b9140: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t916;
    *(uint8_t*)0xb7df636e95b14a2a = t916;

    // 0xd790e0ea105b9142: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t917;
    *(uint8_t*)0xb7df636e95b14a2a = t917;

    // 0xd790e0ea105b9144: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t918;
    *(uint8_t*)0xb7df636e95b14a2a = t918;

    // 0xd790e0ea105b9146: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t919;
    *(uint8_t*)0xb7df636e95b14a2a = t919;

    // 0xd790e0ea105b9148: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t920;
    *(uint8_t*)0xb7df636e95b14a2a = t920;

    // 0xd790e0ea105b914a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t921;
    *(uint8_t*)0xb7df636e95b14a2a = t921;

    // 0xd790e0ea105b914c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t922;
    *(uint8_t*)0xb7df636e95b14a2a = t922;

    // 0xd790e0ea105b914e: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t923;
    *(uint8_t*)0xb7df636e95b14a2a = t923;

    // 0xd790e0ea105b9150: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t924;
    *(uint8_t*)0xb7df636e95b14a2a = t924;

    // 0xd790e0ea105b9152: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t925;
    *(uint8_t*)0xb7df636e95b14a2a = t925;

    // 0xd790e0ea105b9154: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t926;
    *(uint8_t*)0xb7df636e95b14a2a = t926;

    // 0xd790e0ea105b9156: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t927;
    *(uint8_t*)0xb7df636e95b14a2a = t927;

    // 0xd790e0ea105b9158: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t928;
    *(uint8_t*)0xb7df636e95b14a2a = t928;

    // 0xd790e0ea105b915a: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t929;
    *(uint8_t*)0xb7df636e95b14a2a = t929;

    // 0xd790e0ea105b915c: add byte ptr [rax], al
    *(uint8_t*)0xb7df636e95b14a2a = t930;
    *(uint8_t*)0xb7df636e95b14a2a = t930;
```
