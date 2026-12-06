# Devirtualized pseudocode — chain driver_1403db07d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db07d` |
| seed | `0x4990c5a228c96417` |
| insns_emulated | `4000` |
| expected_insns | `12913` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142c0db52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3406 |
| raw mem_writes | 3784 |
| stmts after lifting | 7190 |
| constant-only writes before fold | 4764 |
| constant-only writes after fold  | 4764 |
| byte-stores coalesced | 388 |
| stmts killed by DCE | 3514 |
| CSE duplicate RHS avoided | 46 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb18
   rip = 0x142c0db55
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2837)
    t2 = zext<?>(v2840)
    t3 = zext<?>(v2857)
    t4 = zext<?>(v2860)
    t5 = (v2868 >> 0x1f)
    t6 = zext<?>(v2890)
    t7 = zext<?>(v2906)
    t8 = concat(0x0, ((v2932 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2940)
   t10 = zext<?>(v2945)
   t11 = (v2953 << 0x1f)
   t12 = (v2861 | v2955)
   t13 = (v2969 >> 0x3e)
   t14 = concat(extract<63:8>(v2946), (((~(v3031) & ~(v3035)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3039)
   t16 = zext<?>(v3048)
   t17 = concat(extract<63:8>(v3049), ((v3062 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v2932 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v2932 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0)) | (((~(v3031) & ~(v3035)) == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((v2932 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0)) | (((~(v3031) & ~(v3035)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978)))
   t21 = zext<?>(v3089)
   t22 = (v3090 << 0x3e)
   t23 = (v2962 & v3099)
   t24 = (v3101 | v3092)
   t25 = (v3235 - v3108)
   t26 = (v3904 ^ v3902)
   t27 = (v3906 * v3902)
   t28 = (v3917 >> 0x3c)
   t29 = (v3926 >> 0x20)
   t30 = (v3928 >> (zext<64>(extract<7:0>(v3919)) & 0x3f))
   t31 = (v3944 ^ v3942)
   t32 = (v3946 * v3942)
   t33 = (v3957 >> 0x3c)
   t34 = (v3966 >> 0x20)
   t35 = (v3968 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t36 = (v3935 ^ v3913)
   t37 = (v3982 * v3902)
   t38 = (v3975 ^ v3953)
   t39 = (v3993 * v3942)
   t40 = (v4000 ^ v3989)
   t41 = (v4011 ^ v4004)
   t42 = (v4022 ^ v4020)
   t43 = (v4024 * v4020)
   t44 = (v4035 >> 0x3c)
   t45 = (v4044 >> 0x20)
   t46 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
   t47 = (v4053 ^ v4031)
   t48 = (v4060 * v4020)
   t49 = (v4067 ^ v3989)
   t50 = (v4089 ^ v4071)
   t51 = (v4100 ^ v4098)
   t52 = (v4102 * v4098)
   t53 = (v4113 >> 0x3c)
   t54 = (v4122 >> 0x20)
   t55 = (v4124 >> (zext<64>(extract<7:0>(v4115)) & 0x3f))
   t56 = (v4091 | v4013)
   t57 = (v4131 ^ v4109)
   t58 = (v4145 * v4098)
   t59 = (v4152 ^ v3989)
   t60 = (v4163 ^ v4156)
   t61 = (v4165 | v4138)
   t62 = concat(0x0, ((v4208 == 1) ? 0x1 : 0x0))
   t63 = (v4630 ^ v4626)
   t64 = (v4632 * v4626)
   t65 = (v4643 >> 0x3c)
   t66 = (v4652 >> 0x20)
   t67 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t68 = (v4661 ^ v4639)
   t69 = (v4677 ^ v4675)
   t70 = (v4679 * v4675)
   t71 = (v4690 >> 0x3c)
   t72 = (v4699 >> 0x20)
   t73 = (v4701 >> (zext<64>(extract<7:0>(v4692)) & 0x3f))
   t74 = (v4668 * v4626)
   t75 = (v4708 ^ v4686)
   t76 = (v4719 * v4675)
   t77 = (v4726 ^ v4715)
   t78 = (v4737 ^ v4730)
   t79 = concat(0x0, ((v4751 == 1) ? 0x1 : 0x0))
   t80 = (v3900 ^ v4755)
   t81 = (v4768 * v4755)
   t82 = (v4779 >> 0x3c)
   t83 = (v4788 >> 0x20)
   t84 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t85 = (v4797 ^ v4775)
   t86 = (v4804 * v4755)
   t87 = (v4811 ^ v4715)
   t88 = (v4822 ^ v4815)
   t89 = (v4628 ^ v4831)
   t90 = (v4833 * v4831)
   t91 = (v4844 >> 0x3c)
   t92 = (v4853 >> 0x20)
   t93 = (v4855 >> (zext<64>(extract<7:0>(v4846)) & 0x3f))
   t94 = (v4862 ^ v4840)
   t95 = (v4869 * v4831)
   t96 = (v4876 ^ v4715)
   t97 = (v4887 ^ v4880)
   t98 = (v4746 | v4824)
   t99 = (v4896 | v4889)
  t100 = concat(extract<63:8>(v4846), ((v4908 == 0) ? 0x1 : 0x0))
  t101 = (v4939 ^ v4937)
  t102 = (v4943 * v4937)
  t103 = (v4954 >> 0x3c)
  t104 = (v4963 >> 0x20)
  t105 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
  t106 = (v4972 ^ v4950)
  t107 = (v4999 * v4937)
  t108 = (v5012 ^ v5010)
  t109 = (v5014 * v5010)
  t110 = (v5025 >> 0x3c)
  t111 = (v5034 >> 0x20)
  t112 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
  t113 = (v5043 ^ v5021)
  t114 = (v5050 * v5010)
  t115 = (v5057 ^ v5006)
  t116 = (v5068 ^ v5061)
  t117 = (v5079 ^ v5077)
  t118 = (v5094 * v5077)
  t119 = (v5105 >> 0x3c)
  t120 = (v5114 >> 0x20)
  t121 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t122 = (v5123 ^ v5101)
  t123 = (v5130 * v5077)
  t124 = (v5137 ^ v5006)
  t125 = (v5161 ^ v5159)
  t126 = (v5163 * v5159)
  t127 = (v5174 >> 0x3c)
  t128 = (v5183 >> 0x20)
  t129 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
  t130 = (v5199 ^ v5141)
  t131 = (v5201 | v5070)
  t132 = (v5192 ^ v5170)
  t133 = (v5215 * v5159)
  t134 = (v5222 ^ v5006)
  t135 = (v5233 ^ v5226)
  t136 = (v5235 | v5208)
  t137 = concat(0x0, ((v5267 == 1) ? 0x1 : 0x0))
  t138 = (v4889 | v4824)
  t139 = concat(0x0, ((v5403 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5407)
  t141 = zext<?>(v5415)
  t142 = zext<?>(v5446)
  t143 = zext<?>(v5506)
  t144 = (v5532 * v5514)
  t145 = (v5538 + v5534)
  t146 = (v5540 * v2051)
  t147 = zext<?>(v5582)
  t148 = zext<?>(v5587)
  t149 = zext<?>(v5607)
  t150 = zext<?>(v5610)
  t151 = (v5611 << 0x1f)
  t152 = (v5621 | v5588)
  t153 = zext<?>(v5635)
  t154 = zext<?>(v5657)
  t155 = concat(extract<63:8>(v5658), (extract<7:0>(v5655) + zext<?>(v5649)))
  t156 = zext<?>(v5669)
  t157 = (v5670 << 0x3e)
  t158 = (v5628 & v5679)
  t159 = (v5681 | v5672)
  t160 = (v5697 - v5688)
  t161 = zext<?>(v5724)
  t162 = zext<?>(v5727)
  t163 = zext<?>(v5743)
  t164 = zext<?>(v5746)
  t165 = (v5747 << 0x1f)
  t166 = (v5757 | v5728)
  t167 = zext<?>(v5771)
  t168 = zext<?>(v5787)
  t169 = concat(extract<63:8>(v5788), (extract<7:0>(v5655) + zext<?>(v5781)))
  t170 = zext<?>(v5799)
  t171 = (v5800 << 0x3e)
  t172 = (v5764 & v5679)
  t173 = (v5809 | v5802)
  t174 = (v5695 - v5816)
  t175 = zext<?>(v5846)
  t176 = zext<?>(v5849)
  t177 = zext<?>(v5865)
  t178 = zext<?>(v5868)
  t179 = (v5869 << 0x1f)
  t180 = (v5879 | v5850)
  t181 = zext<?>(v5893)
  t182 = zext<?>(v5909)
  t183 = concat(extract<63:8>(v5910), (extract<7:0>(v5655) + zext<?>(v5903)))
  t184 = zext<?>(v5921)
  t185 = (v5922 << 0x3e)
  t186 = (v5886 & v5679)
  t187 = (v5931 | v5924)
  t188 = (v5960 - v5940)
  t189 = (v5987 - v5580)
  t190 = zext<?>(v6018)
  t191 = zext<?>(v6027)
  t192 = zext<?>(v6043)
  t193 = (v6044 << 0x1f)
  t194 = (v6054 | v6028)
  t195 = zext<?>(v6068)
  t196 = concat(extract<63:8>(v5655), (extract<7:0>(v5655) + zext<?>(v6078)))
  t197 = zext<?>(v6255)
  t198 = (v6256 << 0x3e)
  t199 = (v6061 & v5938)
  t200 = (v6265 | v6258)
  t201 = (v6322 - v6272)
  t202 = concat(extract<63:8>(v7485), 0x0)
  t203 = (v11091 ^ v11089)
  t204 = (v11093 * v11089)
  t205 = (v11104 >> 0x3c)
  t206 = (v11113 >> 0x20)
  t207 = (v11115 >> (zext<64>(extract<7:0>(v11106)) & 0x3f))
  t208 = (v11122 ^ v11100)
  t209 = (v11129 * v11089)
  t210 = (v11136 ^ v3989)
  t211 = (v11207 + v11199)
  t212 = (v11338 ^ v11334)
  t213 = (v11340 * v11334)
  t214 = (v11351 >> 0x3c)
  t215 = (v11360 >> 0x20)
  t216 = (v11362 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t217 = (v11369 ^ v11347)
  t218 = (v11386 * v11334)
  t219 = (v11393 ^ v5006)
  t220 = (v11479 + v11471)
  t221 = (v11547 * v11549)
  t222 = (v11778 - v11336)
  t223 = (v11804 + v11794)
  t224 = (v11886 * v5514)
  t225 = (v12530 + v6419)
  t226 = -(v16101)
  t227 = (v16140 + v16150)
  t228 = (v16192 + v16166)
  t229 = (v16227 + v16208)
  t230 = (v16991 + v16999)
  t231 = (v17019 + v17015)
  t232 = (v17081 + v17073)
  t233 = (v17188 * v4941)
  t234 = zext<?>(v17199)
  t235 = zext<?>(v17204)
  t236 = zext<?>(v17212)
  t237 = zext<?>(v17220)
  t238 = zext<?>(v17223)
  t239 = zext<?>(v17231)
  t240 = (v17234 >> 0x1e)
  t241 = zext<?>(v17243)
  t242 = zext<?>(v17251)
  t243 = zext<?>(v17259)
  t244 = zext<?>(v17262)
  t245 = zext<?>(v17270)
  t246 = zext<?>(v17275)
  t247 = zext<?>(v17278)
  t248 = zext<?>(v17286)
  t249 = zext<?>(v17294)
  t250 = zext<?>(v17310)
  t251 = zext<?>(v17321)
  t252 = (v17311 << 0x1e)
  t253 = (v17232 | v17329)
  t254 = (v17195 >> 0x3c)
  t255 = zext<?>(v17350)
  t256 = zext<?>(v17358)
  t257 = concat(0x0, (((~(v17375) & ~(v17379)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v17383)
  t259 = zext<?>(v17386)
  t260 = concat(0x0, (((~(v17404) & ~(v17408)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v17412)
  t262 = (v17421 & v17336)
  t263 = (v17413 << 0x3c)
  t264 = (v17423 | v17430)
  t265 = (v17444 * v17437)
  t266 = (v17562 - v17564)
  t267 = concat(extract<63:8>(v18540), 0x0)
  t268 = (v18709 - v18711)
  t269 = (v18760 * v18707)
  t270 = (v19180 + v11140)
  t271 = (v19182 + v19200)
  t272 = (v19663 - v19649)
  t273 = (v19683 + v19681)
  t274 = zext<?>(v20152)
  t275 = zext<?>(v20155)
  t276 = zext<?>(v20172)
  t277 = zext<?>(v20175)
  t278 = (v20183 >> 0x19)
  t279 = zext<?>(v20192)
  t280 = zext<?>(v20195)
  t281 = concat(0x0, ((v20219 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v20227)
  t283 = (v20230 << 0x19)
  t284 = (v20176 | v20232)
  t285 = (v20246 >> 0x32)
  t286 = concat(0x0, ((v20278 == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v20282)
  t288 = zext<?>(v20290)
  t289 = (v20291 << 0x32)
  t290 = (v20239 & v20306)
  t291 = (v20308 - v20315)
  t292 = (v20317 + v20299)
  t293 = (v20755 ^ v20753)
  t294 = (v20757 * v20753)
  t295 = (v20768 >> 0x3c)
  t296 = (v20777 >> 0x20)
  t297 = (v20779 >> (zext<64>(extract<7:0>(v20770)) & 0x3f))
  t298 = (v20786 ^ v20764)
  t299 = (v20802 ^ v20800)
  t300 = (v20804 * v20800)
  t301 = (v20815 >> 0x3c)
  t302 = (v20824 >> 0x20)
  t303 = (v20826 >> (zext<64>(extract<7:0>(v20817)) & 0x3f))
  t304 = (v20793 * v20753)
  t305 = (v20833 ^ v20811)
  t306 = (v20844 * v20800)
  t307 = (v20851 ^ v20840)
  t308 = (v20864 ^ v20862)
  t309 = (v20866 * v20862)
  t310 = (v20877 >> 0x3c)
  t311 = (v20886 >> 0x20)
  t312 = (v20888 >> (zext<64>(extract<7:0>(v20879)) & 0x3f))
  t313 = (v20902 ^ v20855)
  t314 = (v20895 ^ v20873)
  t315 = (v20911 * v20862)
  t316 = (v20918 ^ v20840)
  t317 = (v20940 ^ v20922)
  t318 = (v20942 | v20904)
  t319 = (v20958 ^ v20956)
  t320 = (v20960 * v20956)
  t321 = (v20971 >> 0x3c)
  t322 = (v20980 >> 0x20)
  t323 = (v20982 >> (zext<64>(extract<7:0>(v20973)) & 0x3f))
  t324 = (v20989 ^ v20967)
  t325 = (v20996 * v20956)
  t326 = (v21003 ^ v20840)
  t327 = (v21014 ^ v21007)
  t328 = (v21016 | v20949)
  t329 = concat(0x0, ((v21046 == 1) ? 0x1 : 0x0))
  t330 = (v21156 * v18449)
  t331 = zext<?>(v21181)
  t332 = zext<?>(v21186)
  t333 = concat(0x0, ((v21203 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v21211)
  t335 = (v21214 << 0x19)
  t336 = (v21187 | v21216)
  t337 = concat(0x0, ((v21242 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v21246)
  t339 = zext<?>(v21256)
  t340 = (v21257 << 0x32)
  t341 = (v21223 & v21272)
  t342 = (v21274 - v21281)
  t343 = (v21283 + v21265)
  t344 = zext<?>(v21303)
  t345 = zext<?>(v21306)
  t346 = zext<?>(v21324)
  t347 = zext<?>(v21338)
  t348 = (v21339 << 0x19)
  t349 = (v21307 | v21349)
  t350 = zext<?>(v21363)
  t351 = zext<?>(v21381)
  t352 = concat(extract<63:16>(v21382), (extract<15:0>(v21254) + zext<?>(v21375)))
  t353 = zext<?>(v21393)
  t354 = (v21394 << 0x32)
  t355 = (v21356 & v21272)
  t356 = (v21403 - v21281)
  t357 = (v21410 + v21396)
  t358 = zext<?>(v21430)
  t359 = zext<?>(v21433)
  t360 = zext<?>(v21449)
  t361 = zext<?>(v21452)
  t362 = (v21453 << 0x19)
  t363 = (v21434 | v21463)
  t364 = zext<?>(v21477)
  t365 = zext<?>(v21493)
  t366 = concat(extract<63:16>(v21494), (extract<15:0>(v21254) + zext<?>(v21487)))
  t367 = zext<?>(v21505)
  t368 = (v21506 << 0x32)
  t369 = (v21470 & v21272)
  t370 = (v21515 - v21281)
  t371 = (v21524 + v21508)
  t372 = (v21555 - v21281)
  t373 = (v21582 >> 0x23)
  t374 = (0x1c + v21580)
  t375 = (v21602 & v21615)
  t376 = zext<?>(v21632)
  t377 = zext<?>(v21635)
  t378 = (v21636 << 0x23)
  t379 = (v21644 | v21617)
  t380 = (v21522 - v21651)
  t381 = (v21698 + v21651)
  t382 = zext<?>(v21721)
  t383 = zext<?>(v21726)
  t384 = concat(0x0, ((v21743 == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v21753)
  t386 = (v21762 << 0x19)
  t387 = (v21727 | v21764)
  t388 = concat(0x0, ((v21790 == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v21794)
  t390 = zext<?>(v21802)
  t391 = (v21803 << 0x32)
  t392 = (v21771 & v21818)
  t393 = (v21820 | v21811)
  t394 = (v21827 - v22097)
  t395 = (v22126 * v21580)
  t396 = (v22132 - v22050)
  t397 = zext<?>(v22157)
  t398 = zext<?>(v22162)
  t399 = zext<?>(v22188)
  t400 = zext<?>(v22191)
  t401 = (v22199 >> 0x19)
  t402 = zext<?>(v22210)
  t403 = zext<?>(v22213)
  t404 = concat(0x0, ((v22239 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v22247)
  t406 = (v22252 << 0x19)
  t407 = (v22192 | v22254)
  t408 = (v22268 >> 0x32)
  t409 = concat(0x0, ((v22291 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v22295)
  t411 = zext<?>(v22303)
  t412 = (v22304 << 0x32)
  t413 = (v22261 & v22319)
  t414 = (v22321 - v22050)
  t415 = (v22328 + v22312)
  t416 = zext<?>(v22372)
  t417 = zext<?>(v22375)
  t418 = concat(0x0, ((v22392 == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v22400)
  t420 = (v22416 << 0x19)
  t421 = (v22376 | v22418)
  t422 = concat(0x0, ((v22444 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v22448)
  t424 = zext<?>(v22456)
  t425 = (v22457 << 0x32)
  t426 = (v22425 & v22319)
  t427 = (v22483 - v22050)
  t428 = (v22490 + v22476)
  t429 = zext<?>(v22820)
  t430 = zext<?>(v22825)
  t431 = concat(0x0, ((v22842 == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v22850)
  t433 = (v22853 << 0x19)
  t434 = (v22826 | v22855)
  t435 = concat(0x0, ((v22881 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v22885)
  t437 = zext<?>(v22893)
  t438 = (v22894 << 0x32)
  t439 = (v22862 & v22909)
  t440 = (v22911 - v22050)
  t441 = (v22918 + v22902)
  t442 = zext<?>(v22936)
  t443 = zext<?>(v22939)
  t444 = zext<?>(v22949)
  t445 = zext<?>(v22957)
  t446 = zext<?>(v22973)
  t447 = zext<?>(v22981)
  t448 = zext<?>(v22984)
  t449 = zext<?>(v22992)
  t450 = zext<?>(v23007)
  t451 = zext<?>(v23014)
  t452 = zext<?>(v23022)
  t453 = zext<?>(v23034)
  t454 = zext<?>(v23045)
  t455 = zext<?>(v23104)
  t456 = zext<?>(v23125)
  t457 = zext<?>(v23137)
  t458 = zext<?>(v23145)
  t459 = zext<?>(v23155)
  t460 = zext<?>(v23176)
  t461 = zext<?>(v23184)
  t462 = zext<?>(v23193)
  t463 = zext<?>(v23196)
  t464 = zext<?>(v23204)
  t465 = zext<?>(v23238)
  t466 = zext<?>(v23247)
  t467 = zext<?>(v23267)
  t468 = zext<?>(v23272)
  t469 = zext<?>(v23277)
  t470 = (v23288 >> 0x1a)
  t471 = zext<?>(v23299)
  t472 = zext<?>(v23318)
  t473 = zext<?>(v23323)
  t474 = zext<?>(v23332)
  t475 = zext<?>(v23340)
  t476 = zext<?>(v23348)
  t477 = zext<?>(v23357)
  t478 = zext<?>(v23368)
  t479 = concat(0x0, (((~(v23385) & ~(v23389)) == 1) ? 0x1 : 0x0))
  t480 = zext<?>(v23408)
  t481 = zext<?>(v23426)
  t482 = zext<?>(v23434)
  t483 = zext<?>(v23442)
  t484 = zext<?>(v23450)
  t485 = zext<?>(v23458)
  t486 = zext<?>(v23486)
  t487 = concat(0x0, (((~(v23514) & ~(v23518)) == 1) ? 0x1 : 0x0))
  t488 = concat(extract<63:16>(v23530), extract<15:0>(v23434))
  t489 = zext<?>(v23565)
  t490 = zext<?>(v23568)
  t491 = zext<?>(v23586)
  t492 = concat(extract<63:16>(v23530), (extract<15:0>(v23434) + zext<?>(v23580)))
  t493 = zext<?>(v23597)
  t494 = zext<?>(v23606)
  t495 = zext<?>(v23614)
  t496 = zext<?>(v23619)
  t497 = concat(0x0, ((v23636 == 1) ? 0x1 : 0x0))
  t498 = zext<?>(v23646)
  t499 = (v23655 << 0x19)
  t500 = (v23620 | v23657)
  t501 = concat(0x0, ((v23683 == 1) ? 0x1 : 0x0))
  t502 = zext<?>(v23687)
  t503 = zext<?>(v23695)
  t504 = (v23696 << 0x32)
  t505 = (v23664 & v23711)
  t506 = (v23713 | v23704)
  t507 = (v23720 - v21702)
  t508 = zext<?>(v24160)
  t509 = (v24227 + 0x20)
  t510 = (v24229 & v24237)
  t511 = zext<?>(v24256)
  t512 = (v24257 << 0x23)
  t513 = (v24274 | v24239)
  t514 = (v24288 - v24281)
  t515 = zext<?>(v24319)
  t516 = zext<?>(v24324)
  t517 = concat(0x0, ((v24341 == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v24351)
  t519 = (v24360 << 0x19)
  t520 = (v24325 | v24362)
  t521 = concat(0x0, ((v24388 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v24392)
  t523 = zext<?>(v24400)
  t524 = (v24401 << 0x32)
  t525 = (v24369 & v24416)
  t526 = (v24418 - v24298)
  t527 = (v24438 + v24409)
  t528 = (v24454 - v24304)
  t529 = extract<63:56>(v2048)
  t530 = extract<55:48>(v2048)
  t531 = extract<47:40>(v2048)
  t532 = extract<39:32>(v2048)
  t533 = extract<31:24>(v2048)
  t534 = extract<23:16>(v2048)
  t535 = extract<15:8>(v2048)
  t536 = extract<63:56>(v2050)
  t537 = extract<55:48>(v2050)
  t538 = extract<47:40>(v2050)
  t539 = extract<39:32>(v2050)
  t540 = extract<31:24>(v2050)
  t541 = extract<23:16>(v2050)
  t542 = extract<15:8>(v2050)
  t543 = extract<63:56>(v2054)
  t544 = extract<55:48>(v2054)
  t545 = extract<47:40>(v2054)
  t546 = extract<39:32>(v2054)
  t547 = extract<31:24>(v2054)
  t548 = extract<23:16>(v2054)
  t549 = extract<15:8>(v2054)
  t550 = extract<63:56>(v2058)
  t551 = extract<55:48>(v2058)
  t552 = extract<47:40>(v2058)
  t553 = extract<39:32>(v2058)
  t554 = extract<31:24>(v2058)
  t555 = extract<23:16>(v2058)
  t556 = extract<15:8>(v2058)
  t557 = extract<63:56>(v2056)
  t558 = extract<55:48>(v2056)
  t559 = extract<47:40>(v2056)
  t560 = extract<39:32>(v2056)
  t561 = extract<31:24>(v2056)
  t562 = extract<23:16>(v2056)
  t563 = extract<15:8>(v2056)
  t564 = extract<63:56>(v2051)
  t565 = extract<55:48>(v2051)
  t566 = extract<47:40>(v2051)
  t567 = extract<39:32>(v2051)
  t568 = extract<31:24>(v2051)
  t569 = extract<23:16>(v2051)
  t570 = extract<15:8>(v2051)
  t571 = extract<63:56>(v2053)
  t572 = extract<55:48>(v2053)
  t573 = extract<47:40>(v2053)
  t574 = extract<39:32>(v2053)
  t575 = extract<31:24>(v2053)
  t576 = extract<23:16>(v2053)
  t577 = extract<15:8>(v2053)
  t578 = extract<63:56>(v2055)
  t579 = extract<55:48>(v2055)
  t580 = extract<47:40>(v2055)
  t581 = extract<39:32>(v2055)
  t582 = extract<31:24>(v2055)
  t583 = extract<23:16>(v2055)
  t584 = extract<15:8>(v2055)
  t585 = extract<63:56>(v2057)
  t586 = extract<55:48>(v2057)
  t587 = extract<47:40>(v2057)
  t588 = extract<39:32>(v2057)
  t589 = extract<31:24>(v2057)
  t590 = extract<23:16>(v2057)
  t591 = extract<15:8>(v2057)
  t592 = extract<63:56>(v2403)
  t593 = extract<55:48>(v2403)
  t594 = extract<47:40>(v2403)
  t595 = extract<39:32>(v2403)
  t596 = extract<31:24>(v2403)
  t597 = extract<23:16>(v2403)
  t598 = extract<15:8>(v2403)
  t599 = extract<63:56>(v2059)
  t600 = extract<55:48>(v2059)
  t601 = extract<47:40>(v2059)
  t602 = extract<39:32>(v2059)
  t603 = extract<31:24>(v2059)
  t604 = extract<23:16>(v2059)
  t605 = extract<15:8>(v2059)
  t606 = extract<63:56>(v2049)
  t607 = extract<55:48>(v2049)
  t608 = extract<47:40>(v2049)
  t609 = extract<39:32>(v2049)
  t610 = extract<31:24>(v2049)
  t611 = extract<23:16>(v2049)
  t612 = extract<15:8>(v2049)
  t613 = extract<31:0>(v2831)
  t614 = (v2837 & 0x7fffffff)
  t615 = extract<31:24>(v2840)
  t616 = extract<23:16>(v2840)
  t617 = extract<15:8>(v2840)
  t618 = extract<31:0>((v2831 + v2855))
  t619 = (v2857 & 0x7fffffff)
  t620 = extract<63:56>(v2831)
  t621 = extract<55:48>(v2831)
  t622 = extract<47:40>(v2831)
  t623 = extract<39:32>(v2831)
  t624 = extract<31:24>(v2831)
  t625 = extract<23:16>(v2831)
  t626 = extract<15:8>(v2831)
  t627 = extract<31:0>(v2883)
  t628 = extract<63:56>(v2883)
  t629 = extract<55:48>(v2883)
  t630 = extract<47:40>(v2883)
  t631 = extract<39:32>(v2883)
  t632 = extract<31:24>(v2883)
  t633 = extract<23:16>(v2883)
  t634 = extract<15:8>(v2883)
  t635 = (v2890 & 0x7fffffff)
  t636 = extract<31:24>(v2906)
  t637 = extract<23:16>(v2906)
  t638 = extract<15:8>(v2906)
  t639 = (v2860 - 0x258)
  t640 = extract<31:0>((v2938 + v2893))
  t641 = (v2940 & 0x7fffffff)
  t642 = extract<63:56>(v2971)
  t643 = extract<55:48>(v2971)
  t644 = extract<47:40>(v2971)
  t645 = extract<39:32>(v2971)
  t646 = extract<31:24>(v2971)
  t647 = extract<23:16>(v2971)
  t648 = extract<15:8>(v2971)
  t649 = (0x280dcabe - v2945)
  t650 = (v2940 - 0xed7a289c)
  t651 = (v3039 & 0x7fffffff)
  t652 = (v3048 - 0x3a93a222)
  t653 = (((((v2932 == 1) ? 0x1 : 0x0) & ((v3062 == 1) ? 0x1 : 0x0)) | (((~(v3031) & ~(v3035)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v2978))
  t654 = zext<?>(v3088)
  t655 = extract<63:56>(v3108)
  t656 = extract<55:48>(v3108)
  t657 = extract<47:40>(v3108)
  t658 = extract<39:32>(v3108)
  t659 = extract<31:24>(v3108)
  t660 = extract<23:16>(v3108)
  t661 = extract<15:8>(v3108)
  t662 = extract<63:56>(v3258)
  t663 = extract<55:48>(v3258)
  t664 = extract<47:40>(v3258)
  t665 = extract<39:32>(v3258)
  t666 = extract<31:24>(v3258)
  t667 = extract<23:16>(v3258)
  t668 = extract<15:8>(v3258)
  t669 = extract<63:56>(v3989)
  t670 = extract<55:48>(v3989)
  t671 = extract<47:40>(v3989)
  t672 = extract<39:32>(v3989)
  t673 = extract<31:24>(v3989)
  t674 = extract<23:16>(v3989)
  t675 = extract<15:8>(v3989)
  t676 = extract<63:56>(v3900)
  t677 = extract<55:48>(v3900)
  t678 = extract<47:40>(v3900)
  t679 = extract<39:32>(v3900)
  t680 = extract<31:24>(v3900)
  t681 = extract<23:16>(v3900)
  t682 = extract<15:8>(v3900)
  t683 = extract<63:56>(v4941)
  t684 = extract<55:48>(v4941)
  t685 = extract<47:40>(v4941)
  t686 = extract<39:32>(v4941)
  t687 = extract<31:24>(v4941)
  t688 = extract<23:16>(v4941)
  t689 = extract<15:8>(v4941)
  t690 = extract<63:56>(v5006)
  t691 = extract<55:48>(v5006)
  t692 = extract<47:40>(v5006)
  t693 = extract<39:32>(v5006)
  t694 = extract<31:24>(v5006)
  t695 = extract<23:16>(v5006)
  t696 = extract<15:8>(v5006)
  t697 = (extract<31:0>(v4753) & extract<31:0>(v5405))
  t698 = (0x1 | v5407)
  t699 = (0xf & v5415)
  t700 = (v5446 & 0x1)
  t701 = extract<63:56>(v5514)
  t702 = extract<55:48>(v5514)
  t703 = extract<47:40>(v5514)
  t704 = extract<39:32>(v5514)
  t705 = extract<31:24>(v5506)
  t706 = extract<23:16>(v5506)
  t707 = extract<15:8>(v5506)
  t708 = extract<63:56>(v5550)
  t709 = extract<55:48>(v5550)
  t710 = extract<47:40>(v5550)
  t711 = extract<39:32>(v5550)
  t712 = extract<31:24>(v5550)
  t713 = extract<23:16>(v5550)
  t714 = extract<15:8>(v5550)
  t715 = extract<63:56>(v5565)
  t716 = extract<55:48>(v5565)
  t717 = extract<47:40>(v5565)
  t718 = extract<39:32>(v5565)
  t719 = extract<31:24>(v5565)
  t720 = extract<23:16>(v5565)
  t721 = extract<15:8>(v5565)
  t722 = extract<31:0>((0x2bc + v5580))
  t723 = (v5582 & 0x7fffffff)
  t724 = (v5587 - v2840)
  t725 = extract<31:0>(v5605)
  t726 = (v5607 + zext<?>(v5599))
  t727 = (v5610 & 0x7fffffff)
  t728 = (v5635 - v2906)
  t729 = extract<31:0>(v5655)
  t730 = (extract<7:0>(v5655) + zext<?>(v5649))
  t731 = zext<?>(v5668)
  t732 = extract<63:56>(v5709)
  t733 = extract<55:48>(v5709)
  t734 = extract<47:40>(v5709)
  t735 = extract<39:32>(v5709)
  t736 = extract<31:24>(v5709)
  t737 = extract<23:16>(v5709)
  t738 = extract<15:8>(v5709)
  t739 = extract<31:0>((0xc + v5580))
  t740 = (v5724 & 0x7fffffff)
  t741 = (v5727 - v2840)
  t742 = (v5743 + zext<?>(v5737))
  t743 = (v5746 & 0x7fffffff)
  t744 = (v5771 - v2906)
  t745 = (extract<7:0>(v5655) + zext<?>(v5781))
  t746 = zext<?>(v5798)
  t747 = extract<63:56>(v5831)
  t748 = extract<55:48>(v5831)
  t749 = extract<47:40>(v5831)
  t750 = extract<39:32>(v5831)
  t751 = extract<31:24>(v5831)
  t752 = extract<23:16>(v5831)
  t753 = extract<15:8>(v5831)
  t754 = extract<31:0>((0x10 + v5580))
  t755 = (v5846 & 0x7fffffff)
  t756 = (v5849 - v2840)
  t757 = (v5865 + zext<?>(v5859))
  t758 = (v5868 & 0x7fffffff)
  t759 = (v5893 - v2906)
  t760 = (extract<7:0>(v5655) + zext<?>(v5903))
  t761 = zext<?>(v5920)
  t762 = extract<63:56>(v5940)
  t763 = extract<55:48>(v5940)
  t764 = extract<47:40>(v5940)
  t765 = extract<39:32>(v5940)
  t766 = extract<31:24>(v5940)
  t767 = extract<23:16>(v5940)
  t768 = extract<15:8>(v5940)
  t769 = extract<63:56>(v5972)
  t770 = extract<55:48>(v5972)
  t771 = extract<47:40>(v5972)
  t772 = extract<39:32>(v5972)
  t773 = extract<31:24>(v5972)
  t774 = extract<23:16>(v5972)
  t775 = extract<15:8>(v5972)
  t776 = extract<63:56>(v6001)
  t777 = extract<55:48>(v6001)
  t778 = extract<47:40>(v6001)
  t779 = extract<39:32>(v6001)
  t780 = extract<31:24>(v6001)
  t781 = extract<23:16>(v6001)
  t782 = extract<15:8>(v6001)
  t783 = (extract<31:0>(v5991) + 0x4)
  t784 = (v6018 & 0x7fffffff)
  t785 = (v6027 - v2840)
  t786 = (extract<31:0>(v5605) + zext<?>(v6037))
  t787 = (v6043 & 0x7fffffff)
  t788 = (v6068 - v2906)
  t789 = extract<63:56>(v6099)
  t790 = extract<55:48>(v6099)
  t791 = extract<47:40>(v6099)
  t792 = extract<39:32>(v6099)
  t793 = extract<31:24>(v6099)
  t794 = extract<23:16>(v6099)
  t795 = extract<15:8>(v6099)
  t796 = extract<63:56>(v6138)
  t797 = extract<55:48>(v6138)
  t798 = extract<47:40>(v6138)
  t799 = extract<39:32>(v6138)
  t800 = extract<31:24>(v6138)
  t801 = extract<23:16>(v6138)
  t802 = extract<15:8>(v6138)
  t803 = extract<63:56>(v6164)
  t804 = extract<55:48>(v6164)
  t805 = extract<47:40>(v6164)
  t806 = extract<39:32>(v6164)
  t807 = extract<31:24>(v6164)
  t808 = extract<23:16>(v6164)
  t809 = extract<15:8>(v6164)
  t810 = extract<63:56>(v6177)
  t811 = extract<55:48>(v6177)
  t812 = extract<47:40>(v6177)
  t813 = extract<39:32>(v6177)
  t814 = extract<31:24>(v6177)
  t815 = extract<23:16>(v6177)
  t816 = extract<15:8>(v6177)
  t817 = (extract<7:0>(v5655) + zext<?>(v6078))
  t818 = zext<?>(v6254)
  t819 = extract<63:56>(v6272)
  t820 = extract<55:48>(v6272)
  t821 = extract<47:40>(v6272)
  t822 = extract<39:32>(v6272)
  t823 = extract<31:24>(v6272)
  t824 = extract<23:16>(v6272)
  t825 = extract<15:8>(v6272)
  t826 = extract<63:56>(v6332)
  t827 = extract<55:48>(v6332)
  t828 = extract<47:40>(v6332)
  t829 = extract<39:32>(v6332)
  t830 = extract<31:24>(v6332)
  t831 = extract<23:16>(v6332)
  t832 = extract<15:8>(v6332)
  t833 = extract<63:56>(v11140)
  t834 = extract<55:48>(v11140)
  t835 = extract<47:40>(v11140)
  t836 = extract<39:32>(v11140)
  t837 = extract<31:24>(v11140)
  t838 = extract<23:16>(v11140)
  t839 = extract<15:8>(v11140)
  t840 = extract<63:56>(v11397)
  t841 = extract<55:48>(v11397)
  t842 = extract<47:40>(v11397)
  t843 = extract<39:32>(v11397)
  t844 = extract<31:24>(v11397)
  t845 = extract<23:16>(v11397)
  t846 = extract<15:8>(v11397)
  t847 = extract<63:56>(v11858)
  t848 = extract<55:48>(v11858)
  t849 = extract<47:40>(v11858)
  t850 = extract<39:32>(v11858)
  t851 = extract<31:24>(v11858)
  t852 = extract<23:16>(v11858)
  t853 = extract<15:8>(v11858)
  t854 = extract<63:56>(v11890)
  t855 = extract<55:48>(v11890)
  t856 = extract<47:40>(v11890)
  t857 = extract<39:32>(v11890)
  t858 = extract<31:24>(v11890)
  t859 = extract<23:16>(v11890)
  t860 = extract<15:8>(v11890)
  t861 = extract<63:56>(v12532)
  t862 = extract<55:48>(v12532)
  t863 = extract<47:40>(v12532)
  t864 = extract<39:32>(v12532)
  t865 = extract<31:24>(v12532)
  t866 = extract<23:16>(v12532)
  t867 = extract<15:8>(v12532)
  t868 = extract<63:56>(v16084)
  t869 = extract<55:48>(v16084)
  t870 = extract<47:40>(v16084)
  t871 = extract<39:32>(v16084)
  t872 = extract<31:24>(v16084)
  t873 = extract<23:16>(v16084)
  t874 = extract<15:8>(v16084)
  t875 = extract<63:56>(v16150)
  t876 = extract<55:48>(v16150)
  t877 = extract<47:40>(v16150)
  t878 = extract<39:32>(v16150)
  t879 = extract<31:24>(v16150)
  t880 = extract<23:16>(v16150)
  t881 = extract<15:8>(v16150)
  t882 = extract<63:56>(v17167)
  t883 = extract<55:48>(v17167)
  t884 = extract<47:40>(v17167)
  t885 = extract<39:32>(v17167)
  t886 = extract<31:24>(v17167)
  t887 = extract<23:16>(v17167)
  t888 = extract<15:8>(v17167)
  t889 = extract<31:0>(v17195)
  t890 = (v17199 & 0x7fff)
  t891 = (v17204 << 0x3)
  t892 = (v17220 & 0x7ff8000)
  t893 = extract<31:0>((v17213 + (v17224 * 0x8)))
  t894 = (0x7fff & extract<31:0>(v17236))
  t895 = (v17243 << 0x3)
  t896 = extract<31:0>(v17236)
  t897 = (v17259 & 0x7ff8000)
  t898 = extract<31:0>((v17252 + (v17263 * 0x8)))
  t899 = (v17275 >> 0x1b)
  t900 = (v17278 & 0x7)
  t901 = (v17286 | v17270)
  t902 = (v17231 - v17212)
  t903 = (v17294 + zext<?>(v17304))
  t904 = (0x3fffffff & v17310)
  t905 = (extract<31:0>(v17236) >> 0x1b)
  t906 = (v17350 & 0x7)
  t907 = (v17251 - v17270)
  t908 = extract<31:0>((v17359 + (v17343 * 0x8)))
  t909 = (extract<31:0>(v17381) + v17383)
  t910 = (v17270 - v17321)
  t911 = (extract<31:0>(v17410) + v17386)
  t912 = extract<63:56>(v17547)
  t913 = extract<55:48>(v17547)
  t914 = extract<47:40>(v17547)
  t915 = extract<39:32>(v17547)
  t916 = extract<31:24>(v17547)
  t917 = extract<23:16>(v17547)
  t918 = extract<15:8>(v17547)
  t919 = extract<63:56>(v17566)
  t920 = extract<55:48>(v17566)
  t921 = extract<47:40>(v17566)
  t922 = extract<39:32>(v17566)
  t923 = extract<31:24>(v17566)
  t924 = extract<23:16>(v17566)
  t925 = extract<15:8>(v17566)
  t926 = extract<63:56>(v18423)
  t927 = extract<55:48>(v18423)
  t928 = extract<47:40>(v18423)
  t929 = extract<39:32>(v18423)
  t930 = extract<31:24>(v18423)
  t931 = extract<23:16>(v18423)
  t932 = extract<15:8>(v18423)
  t933 = extract<63:56>(v18436)
  t934 = extract<55:48>(v18436)
  t935 = extract<47:40>(v18436)
  t936 = extract<39:32>(v18436)
  t937 = extract<31:24>(v18436)
  t938 = extract<23:16>(v18436)
  t939 = extract<15:8>(v18436)
  t940 = extract<63:56>(v18449)
  t941 = extract<55:48>(v18449)
  t942 = extract<47:40>(v18449)
  t943 = extract<39:32>(v18449)
  t944 = extract<31:24>(v18449)
  t945 = extract<23:16>(v18449)
  t946 = extract<15:8>(v18449)
  t947 = extract<63:56>(v18475)
  t948 = extract<55:48>(v18475)
  t949 = extract<47:40>(v18475)
  t950 = extract<39:32>(v18475)
  t951 = extract<31:24>(v18475)
  t952 = extract<23:16>(v18475)
  t953 = extract<15:8>(v18475)
  t954 = extract<63:56>(v18501)
  t955 = extract<55:48>(v18501)
  t956 = extract<47:40>(v18501)
  t957 = extract<39:32>(v18501)
  t958 = extract<31:24>(v18501)
  t959 = extract<23:16>(v18501)
  t960 = extract<15:8>(v18501)
  t961 = extract<63:56>(v18514)
  t962 = extract<55:48>(v18514)
  t963 = extract<47:40>(v18514)
  t964 = extract<39:32>(v18514)
  t965 = extract<31:24>(v18514)
  t966 = extract<23:16>(v18514)
  t967 = extract<15:8>(v18514)
  t968 = extract<63:56>(v18540)
  t969 = extract<55:48>(v18540)
  t970 = extract<47:40>(v18540)
  t971 = extract<39:32>(v18540)
  t972 = extract<31:24>(v18540)
  t973 = extract<23:16>(v18540)
  t974 = extract<15:8>(v18540)
  t975 = extract<31:0>(v20127)
  t976 = (v20152 & 0x1ffffff)
  t977 = extract<31:24>(v20155)
  t978 = extract<23:16>(v20155)
  t979 = extract<15:8>(v20155)
  t980 = extract<31:0>((v20170 + v20127))
  t981 = (v20172 & 0x1ffffff)
  t982 = extract<31:0>(v20185)
  t983 = (v20192 & 0x1ffffff)
  t984 = extract<31:24>(v20195)
  t985 = extract<23:16>(v20195)
  t986 = extract<15:8>(v20195)
  t987 = extract<7:0>(v20195)
  t988 = (v20175 - 0x258)
  t989 = extract<31:0>((v20225 + v20185))
  t990 = extract<63:56>(v20248)
  t991 = extract<55:48>(v20248)
  t992 = extract<47:40>(v20248)
  t993 = extract<39:32>(v20248)
  t994 = extract<31:24>(v20248)
  t995 = extract<23:16>(v20248)
  t996 = extract<15:8>(v20248)
  t997 = (v20227 & 0x1ffffff)
  t998 = (extract<31:0>(v20280) & extract<31:0>(v20225))
  t999 = (v20282 + extract<31:0>(v20248))
  t1000 = extract<63:56>(v20840)
  t1001 = extract<55:48>(v20840)
  t1002 = extract<47:40>(v20840)
  t1003 = extract<39:32>(v20840)
  t1004 = extract<31:24>(v20840)
  t1005 = extract<23:16>(v20840)
  t1006 = extract<15:8>(v20840)
  t1007 = extract<63:56>(v21164)
  t1008 = extract<55:48>(v21164)
  t1009 = extract<47:40>(v21164)
  t1010 = extract<39:32>(v21164)
  t1011 = extract<31:24>(v21164)
  t1012 = extract<23:16>(v21164)
  t1013 = extract<15:8>(v21164)
  t1014 = extract<31:0>((v21179 + v20127))
  t1015 = (v21181 & 0x1ffffff)
  t1016 = (v21186 - 0x2bc)
  t1017 = extract<31:0>((v21209 + v20185))
  t1018 = (v21211 & 0x1ffffff)
  t1019 = (extract<31:0>(v21244) & extract<31:0>(v21209))
  t1020 = (v21246 + extract<31:0>(v21254))
  t1021 = extract<31:0>((0xc + v20127))
  t1022 = (v21303 & 0x1ffffff)
  t1023 = (v21306 - v20155)
  t1024 = extract<63:56>(v20185)
  t1025 = extract<55:48>(v20185)
  t1026 = extract<47:40>(v20185)
  t1027 = extract<39:32>(v20185)
  t1028 = extract<31:24>(v20185)
  t1029 = extract<23:16>(v20185)
  t1030 = extract<15:8>(v20185)
  t1031 = (v21324 + zext<?>(v21318))
  t1032 = (v21338 & 0x1ffffff)
  t1033 = (v21363 - v20195)
  t1034 = extract<31:0>(v21254)
  t1035 = (extract<15:0>(v21254) + zext<?>(v21375))
  t1036 = zext<?>(v21392)
  t1037 = extract<31:0>((0x10 + v20127))
  t1038 = (v21430 & 0x1ffffff)
  t1039 = (v21433 - v20155)
  t1040 = (v21449 + zext<?>(v21443))
  t1041 = (v21452 & 0x1ffffff)
  t1042 = (v21477 - v20195)
  t1043 = (extract<15:0>(v21254) + zext<?>(v21487))
  t1044 = zext<?>(v21504)
  t1045 = extract<63:56>(v20127)
  t1046 = extract<55:48>(v20127)
  t1047 = extract<47:40>(v20127)
  t1048 = extract<39:32>(v20127)
  t1049 = extract<31:24>(v20127)
  t1050 = extract<23:16>(v20127)
  t1051 = extract<15:8>(v20127)
  t1052 = extract<63:56>(v21584)
  t1053 = extract<55:48>(v21584)
  t1054 = extract<47:40>(v21584)
  t1055 = extract<39:32>(v21584)
  t1056 = extract<31:24>(v21584)
  t1057 = extract<23:16>(v21584)
  t1058 = extract<15:8>(v21584)
  t1059 = extract<63:56>(v21580)
  t1060 = extract<55:48>(v21580)
  t1061 = extract<47:40>(v21580)
  t1062 = extract<39:32>(v21580)
  t1063 = extract<31:24>(v21580)
  t1064 = extract<23:16>(v21580)
  t1065 = extract<15:8>(v21580)
  t1066 = (v21617 - 0x1c)
  t1067 = extract<31:0>(v21584)
  t1068 = (v21632 + zext<?>(v21626))
  t1069 = extract<63:56>(v21702)
  t1070 = extract<55:48>(v21702)
  t1071 = extract<47:40>(v21702)
  t1072 = extract<39:32>(v21702)
  t1073 = extract<31:24>(v21702)
  t1074 = extract<23:16>(v21702)
  t1075 = extract<15:8>(v21702)
  t1076 = extract<31:0>((0x4 + v20127))
  t1077 = (v21721 & 0x1ffffff)
  t1078 = (v21726 - 0x4)
  t1079 = (extract<31:0>(v21751) + extract<31:0>(v21749))
  t1080 = (v21753 & 0x1ffffff)
  t1081 = (extract<31:0>(v21792) & extract<31:0>(v21749))
  t1082 = (v21794 + extract<31:0>(v21254))
  t1083 = extract<63:56>(v21881)
  t1084 = extract<55:48>(v21881)
  t1085 = extract<47:40>(v21881)
  t1086 = extract<39:32>(v21881)
  t1087 = extract<31:24>(v21881)
  t1088 = extract<23:16>(v21881)
  t1089 = extract<15:8>(v21881)
  t1090 = extract<63:56>(v21920)
  t1091 = extract<55:48>(v21920)
  t1092 = extract<47:40>(v21920)
  t1093 = extract<39:32>(v21920)
  t1094 = extract<31:24>(v21920)
  t1095 = extract<23:16>(v21920)
  t1096 = extract<15:8>(v21920)
  t1097 = extract<63:56>(v21946)
  t1098 = extract<55:48>(v21946)
  t1099 = extract<47:40>(v21946)
  t1100 = extract<39:32>(v21946)
  t1101 = extract<31:24>(v21946)
  t1102 = extract<23:16>(v21946)
  t1103 = extract<15:8>(v21946)
  t1104 = extract<63:56>(v21959)
  t1105 = extract<55:48>(v21959)
  t1106 = extract<47:40>(v21959)
  t1107 = extract<39:32>(v21959)
  t1108 = extract<31:24>(v21959)
  t1109 = extract<23:16>(v21959)
  t1110 = extract<15:8>(v21959)
  t1111 = extract<63:56>(v21998)
  t1112 = extract<55:48>(v21998)
  t1113 = extract<47:40>(v21998)
  t1114 = extract<39:32>(v21998)
  t1115 = extract<31:24>(v21998)
  t1116 = extract<23:16>(v21998)
  t1117 = extract<15:8>(v21998)
  t1118 = extract<31:0>(v22128)
  t1119 = (v22157 & 0x1ffffff)
  t1120 = extract<31:24>(v22162)
  t1121 = extract<23:16>(v22162)
  t1122 = extract<15:8>(v22162)
  t1123 = extract<31:0>((0x8 + v22128))
  t1124 = (v22188 & 0x1ffffff)
  t1125 = extract<31:0>(v22203)
  t1126 = (v22210 & 0x1ffffff)
  t1127 = extract<31:24>(v22213)
  t1128 = extract<23:16>(v22213)
  t1129 = extract<15:8>(v22213)
  t1130 = (v22191 - 0x8)
  t1131 = extract<31:0>((v22245 + v22203))
  t1132 = (v22247 & 0x1ffffff)
  t1133 = (extract<31:0>(v22293) & extract<31:0>(v22245))
  t1134 = (v22295 + extract<31:0>(v22272))
  t1135 = extract<31:0>((0xc + v22270))
  t1136 = (v22372 & 0x1ffffff)
  t1137 = (v22375 - 0xc)
  t1138 = extract<31:0>((v22398 + v22250))
  t1139 = extract<63:56>(v22250)
  t1140 = extract<55:48>(v22250)
  t1141 = extract<47:40>(v22250)
  t1142 = extract<39:32>(v22250)
  t1143 = extract<31:24>(v22250)
  t1144 = extract<23:16>(v22250)
  t1145 = extract<15:8>(v22250)
  t1146 = (v22400 & 0x1ffffff)
  t1147 = (extract<31:0>(v22446) & extract<31:0>(v22398))
  t1148 = (v22448 + extract<31:0>(v22272))
  t1149 = extract<63:56>(v22272)
  t1150 = extract<55:48>(v22272)
  t1151 = extract<47:40>(v22272)
  t1152 = extract<39:32>(v22272)
  t1153 = extract<31:24>(v22272)
  t1154 = extract<23:16>(v22272)
  t1155 = extract<15:8>(v22272)
  t1156 = extract<63:56>(v22270)
  t1157 = extract<55:48>(v22270)
  t1158 = extract<47:40>(v22270)
  t1159 = extract<39:32>(v22270)
  t1160 = extract<31:24>(v22270)
  t1161 = extract<23:16>(v22270)
  t1162 = extract<15:8>(v22270)
  t1163 = extract<31:0>((0x10 + v22270))
  t1164 = (v22820 & 0x1ffffff)
  t1165 = (v22825 - 0x10)
  t1166 = extract<31:0>((v22848 + v22403))
  t1167 = (v22850 & 0x1ffffff)
  t1168 = (extract<31:0>(v22883) & extract<31:0>(v22848))
  t1169 = (v22885 + extract<31:0>(v22272))
  t1170 = extract<31:0>(v22270)
  t1171 = (v22936 >> 0x2)
  t1172 = (v22939 & 0xfff)
  t1173 = (v22949 * 0xbaf)
  t1174 = extract<31:24>(v22949)
  t1175 = extract<23:16>(v22949)
  t1176 = extract<15:8>(v22949)
  t1177 = extract<7:0>(v22949)
  t1178 = (v22957 << 0xc)
  t1179 = (v22981 >> 0xe)
  t1180 = (v22984 & 0xfff)
  t1181 = extract<31:24>(v22992)
  t1182 = extract<23:16>(v22992)
  t1183 = extract<15:8>(v22992)
  t1184 = (v22992 * 0xf4d)
  t1185 = (v23007 << 0xc)
  t1186 = (v22949 * 0xf4d)
  t1187 = extract<31:24>(v23022)
  t1188 = extract<23:16>(v23022)
  t1189 = extract<15:8>(v23022)
  t1190 = extract<7:0>(v23022)
  t1191 = (v23014 + v23022)
  t1192 = (v23034 + v22973)
  t1193 = (v23034 & 0xffffff)
  t1194 = extract<63:56>(v23054)
  t1195 = extract<55:48>(v23054)
  t1196 = extract<47:40>(v23054)
  t1197 = extract<39:32>(v23054)
  t1198 = extract<31:24>(v23045)
  t1199 = extract<23:16>(v23045)
  t1200 = extract<15:8>(v23045)
  t1201 = (v23045 & 0xffffff)
  t1202 = (v23045 & 0x3ffff)
  t1203 = extract<31:24>(v23155)
  t1204 = extract<23:16>(v23155)
  t1205 = extract<15:8>(v23155)
  t1206 = (v23045 & 0xec25)
  t1207 = (v23176 + v23176)
  t1208 = extract<31:0>((v23079 + v23174))
  t1209 = (v23193 & 0x3ffff)
  t1210 = -(v23184)
  t1211 = (v23204 + v23045)
  t1212 = (v23238 + 0xec25)
  t1213 = extract<63:56>(v23248)
  t1214 = extract<55:48>(v23248)
  t1215 = extract<47:40>(v23248)
  t1216 = extract<39:32>(v23248)
  t1217 = extract<31:24>(v23247)
  t1218 = extract<23:16>(v23247)
  t1219 = extract<15:8>(v23247)
  t1220 = (v22949 * 0x2c)
  t1221 = (v22992 * 0xbaf)
  t1222 = (v23272 + v23267)
  t1223 = (extract<31:0>(v23290) & 0xff)
  t1224 = extract<63:56>(v23300)
  t1225 = extract<55:48>(v23300)
  t1226 = extract<47:40>(v23300)
  t1227 = extract<39:32>(v23300)
  t1228 = extract<31:24>(v23299)
  t1229 = extract<23:16>(v23299)
  t1230 = extract<15:8>(v23299)
  t1231 = (v23299 * 0xf4d)
  t1232 = (v23318 + v23277)
  t1233 = (v22957 >> 0xc)
  t1234 = (v23007 >> 0xc)
  t1235 = (v23340 + v23332)
  t1236 = (v23348 + v23323)
  t1237 = (v23125 >> 0x12)
  t1238 = (v23022 - v23104)
  t1239 = (v23125 - v23104)
  t1240 = extract<31:24>(v23125)
  t1241 = extract<23:16>(v23125)
  t1242 = extract<15:8>(v23125)
  t1243 = ((extract<31:0>(v23391) + v23357) + zext<?>(v23395))
  t1244 = extract<31:24>(v23408)
  t1245 = extract<23:16>(v23408)
  t1246 = extract<15:8>(v23408)
  t1247 = extract<7:0>(v23408)
  t1248 = (v23408 << 0x6)
  t1249 = (v23426 | v23368)
  t1250 = (v23125 >> 0x11)
  t1251 = (v23408 << 0x7)
  t1252 = (v23450 | v23442)
  t1253 = (v23247 & 0x3ffff)
  t1254 = extract<63:56>(v23487)
  t1255 = extract<55:48>(v23487)
  t1256 = extract<47:40>(v23487)
  t1257 = extract<39:32>(v23487)
  t1258 = extract<31:24>(v23486)
  t1259 = extract<23:16>(v23486)
  t1260 = extract<15:8>(v23486)
  t1261 = (v23486 - v23196)
  t1262 = extract<31:0>(v23546)
  t1263 = (v23565 & 0x16ac)
  t1264 = (v23196 - 0xec25)
  t1265 = extract<31:0>((v23520 + (v23569 * 0x2)))
  t1266 = (extract<31:0>(v23589) - v23586)
  t1267 = (v23597 << 0x12)
  t1268 = extract<31:0>((0x14 + v23286))
  t1269 = (v23614 & 0x1ffffff)
  t1270 = (v23619 - 0x14)
  t1271 = (extract<31:0>(v23644) + extract<31:0>(v23642))
  t1272 = (v23646 & 0x1ffffff)
  t1273 = (extract<31:0>(v23685) & extract<31:0>(v23642))
  t1274 = (v23687 + extract<31:0>(v22272))
  t1275 = extract<31:0>((0x5ab00000 + (v23607 + v24158)))
  t1276 = extract<31:24>((0x5ab00000 + (v23607 + v24158)))
  t1277 = extract<23:16>((0x5ab00000 + (v23607 + v24158)))
  t1278 = extract<15:8>((0x5ab00000 + (v23607 + v24158)))
  t1279 = (v24239 - 0x20)
  t1280 = (extract<31:0>(v24254) + zext<?>(v24248))
  t1281 = extract<63:56>(v24300)
  t1282 = extract<55:48>(v24300)
  t1283 = extract<47:40>(v24300)
  t1284 = extract<39:32>(v24300)
  t1285 = extract<31:24>(v24300)
  t1286 = extract<23:16>(v24300)
  t1287 = extract<15:8>(v24300)
  t1288 = extract<31:0>((0x18 + v24317))
  t1289 = (v24319 & 0x1ffffff)
  t1290 = (v24324 - 0x18)
  t1291 = (extract<31:0>(v24349) + extract<31:0>(v24347))
  t1292 = (v24351 & 0x1ffffff)
  t1293 = (extract<31:0>(v24390) & extract<31:0>(v24347))
  t1294 = (v24392 + extract<31:0>(v22272))
  t1295 = extract<63:56>(v24298)
  t1296 = extract<55:48>(v24298)
  t1297 = extract<47:40>(v24298)
  t1298 = extract<39:32>(v24298)
  t1299 = extract<31:24>(v24298)
  t1300 = extract<23:16>(v24298)
  t1301 = extract<15:8>(v24298)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141172e8c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428dca0d: mov rbp, rsp
    rbp = v2809;

    // 0x1428dca17: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1428dca1f: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x1428dca2c: mov eax, esi
    rax = t1;

    // 0x1428dca2e: and eax, edx
    rax = t2;

    // 0x1428dca3b: lea r9d, [rsi + rcx]
    r9 = t3;

    // 0x1428dca3f: and r9d, edx
    r9 = t4;

    // 0x1428dca42: mov rax, rsi
    rax = v2831;

    // 0x1428dca45: mov r11, rsi
    r11 = v2831;

    // 0x1428dca4f: shr rax, 0x1f
    rax = t5;

    // 0x1428dca53: mov esi, eax
    rsi = t6;

    // 0x1428dca55: mov r8, rax
    r8 = v2883;

    // 0x1428dca5f: and esi, edx
    rsi = t7;

    // 0x1428dca72: setb al
    rax = t8;

    // 0x1428dca75: lea ecx, [rax + r8]
    rcx = t9;

    // 0x1428dca79: mov edx, ecx
    rdx = t9;

    // 0x1428dca7b: and edx, r10d
    rdx = t10;

    // 0x1428dca7e: mov rsi, rcx
    rsi = v2941;

    // 0x1428dca81: shl rsi, 0x1f
    rsi = t11;

    // 0x1428dca85: or r9, rsi
    r9 = t12;

    // 0x1428dca88: mov rsi, r11
    rsi = v2870;

    // 0x1428dca8b: shr rsi, 0x3e
    rsi = t13;

    // 0x1428dca8f: mov r11, rsi
    r11 = v2971;

    // 0x1428dcab7: seta dl
    rdx = t14;

    // 0x1428dcaba: sub ecx, esi
    rcx = t15;

    // 0x1428dcabc: and ecx, r10d
    rcx = t16;

    // 0x1428dcac2: sete cl
    rcx = t17;

    // 0x1428dcac5: and al, cl
    rax = t18;

    // 0x1428dcac7: or al, dl
    rax = t19;

    // 0x1428dcac9: add al, r11b
    rax = t20;

    // 0x1428dcacc: movzx eax, al
    rax = t21;

    // 0x1428dcacf: shl rax, 0x3e
    rax = t22;

    // 0x1428dcadd: and r9, rcx
    r9 = t23;

    // 0x1428dcae0: or r9, rax
    r9 = t24;

    // 0x1428dcaf9: mov rsi, rcx
    rsi = v3143;

    // 0x1428dcb3b: mov r14, rdi
    r14 = v2833;

    // 0x1428dcb57: sub rdx, r9
    rdx = t25;

    // 0x1428dcb61: imul rdx, rcx
    rdx = v3237;

    // 0x1428dcb69: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428dcb90: mov rsi, r8
    rsi = v3301;

    // 0x1428dcb93: mov r10, r8
    r10 = v3301;

    // 0x1428dcba1: mov r8, rax
    r8 = v3286;

    // 0x1428dcbc9: mov r8, r10
    r8 = v3314;

    // 0x1428dcc11: mov rdx, rsi
    rdx = v3493;

    // 0x1428dcc14: mov r9, rsi
    r9 = v3493;

    // 0x1428dcc1e: mov rcx, rdx
    rcx = v3513;

    // 0x1428dcc25: mov rsi, rdx
    rsi = v3513;

    // 0x1428dcc32: mov r8, rsi
    r8 = v3542;

    // 0x1428dcc3f: mov rsi, r9
    rsi = v3504;

    // 0x1428dcc49: mov rcx, rsi
    rcx = v3562;

    // 0x1428dcc50: mov rdi, rsi
    rdi = v3562;

    // 0x1428dcc99: mov rdx, r9
    rdx = v3504;

    // 0x1428dcca3: mov rcx, rdx
    rcx = v3675;

    // 0x1428dccaa: mov rsi, rdx
    rsi = v3675;

    // 0x1428dccec: mov rdx, r9
    rdx = v3504;

    // 0x1428dccf6: mov rcx, rdx
    rcx = v3784;

    // 0x1428dccfd: mov rsi, rdx
    rsi = v3784;

    // 0x1428dcd48: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1428dcd5a: mov rsi, r9
    rsi = v3900;

    // 0x1428dcd5d: xor rsi, rdx
    rsi = t26;

    // 0x1428dcd60: imul rsi, rdx
    rsi = t27;

    // 0x1428dcd64: mov rcx, rsi
    rcx = v3913;

    // 0x1428dcd67: shr rcx, 0x3c
    rcx = t28;

    // 0x1428dcd6b: mov r10, rsi
    r10 = v3913;

    // 0x1428dcd6e: shr r10, 0x20
    r10 = t29;

    // 0x1428dcd72: shr r10, cl
    r10 = t30;

    // 0x1428dcd7f: mov r8, r9
    r8 = v3900;

    // 0x1428dcd82: xor r8, rdi
    r8 = t31;

    // 0x1428dcd85: imul r8, rdi
    r8 = t32;

    // 0x1428dcd89: mov rcx, r8
    rcx = v3953;

    // 0x1428dcd8c: shr rcx, 0x3c
    rcx = t33;

    // 0x1428dcd90: mov rbx, r8
    rbx = v3953;

    // 0x1428dcd93: shr rbx, 0x20
    rbx = t34;

    // 0x1428dcd97: shr rbx, cl
    rbx = t35;

    // 0x1428dcd9a: xor r10, rsi
    r10 = t36;

    // 0x1428dcd9d: imul r10, rdx
    r10 = t37;

    // 0x1428dcda1: xor rbx, r8
    rbx = t38;

    // 0x1428dcda4: imul rbx, rdi
    rbx = t39;

    // 0x1428dcda8: xor rbx, r10
    rbx = t40;

    // 0x1428dcdb5: xor rdx, rbx
    rdx = t41;

    // 0x1428dcdc2: mov rdi, r9
    rdi = v3900;

    // 0x1428dcdc5: xor rdi, rsi
    rdi = t42;

    // 0x1428dcdc8: imul rdi, rsi
    rdi = t43;

    // 0x1428dcdcc: mov rcx, rdi
    rcx = v4031;

    // 0x1428dcdcf: shr rcx, 0x3c
    rcx = t44;

    // 0x1428dcdd3: mov r8, rdi
    r8 = v4031;

    // 0x1428dcdd6: shr r8, 0x20
    r8 = t45;

    // 0x1428dcdda: shr r8, cl
    r8 = t46;

    // 0x1428dcddd: xor r8, rdi
    r8 = t47;

    // 0x1428dcde0: imul r8, rsi
    r8 = t48;

    // 0x1428dcde4: xor r8, r10
    r8 = t49;

    // 0x1428dcdf8: xor rsi, r8
    rsi = t50;

    // 0x1428dce05: mov r8, r9
    r8 = v3900;

    // 0x1428dce08: xor r8, rdi
    r8 = t51;

    // 0x1428dce0b: imul r8, rdi
    r8 = t52;

    // 0x1428dce0f: mov rcx, r8
    rcx = v4109;

    // 0x1428dce12: shr rcx, 0x3c
    rcx = t53;

    // 0x1428dce16: mov rbx, r8
    rbx = v4109;

    // 0x1428dce19: shr rbx, 0x20
    rbx = t54;

    // 0x1428dce1d: shr rbx, cl
    rbx = t55;

    // 0x1428dce20: or rsi, rdx
    rsi = t56;

    // 0x1428dce23: xor rbx, r8
    rbx = t57;

    // 0x1428dce26: imul rbx, rdi
    rbx = t58;

    // 0x1428dce2a: xor rbx, r10
    rbx = t59;

    // 0x1428dce37: xor rcx, rbx
    rcx = t60;

    // 0x1428dce4d: or rcx, rsi
    rcx = t61;

    // 0x1428dce55: sete cl
    rcx = t62;

    // 0x1428dce8b: mov rdx, rcx
    rdx = v4254;

    // 0x1428dce8e: mov r10, rcx
    r10 = v4254;

    // 0x1428dce91: xor rdx, rax
    rdx = v4258;

    // 0x1428dce98: mov rcx, rdx
    rcx = v4271;

    // 0x1428dce9f: mov rbx, rdx
    rbx = v4271;

    // 0x1428dceb3: mov rdi, r10
    rdi = v4262;

    // 0x1428dceb6: xor rdi, rsi
    rdi = v4300;

    // 0x1428dcebd: mov rcx, rdi
    rcx = v4311;

    // 0x1428dcec4: mov r8, rdi
    r8 = v4311;

    // 0x1428dcf17: mov rdx, r10
    rdx = v4262;

    // 0x1428dcf1a: xor rdx, rax
    rdx = v4408;

    // 0x1428dcf21: mov rcx, rdx
    rcx = v4430;

    // 0x1428dcf28: mov rsi, rdx
    rsi = v4430;

    // 0x1428dcf6d: mov rdx, r10
    rdx = v4262;

    // 0x1428dcf70: xor rdx, rax
    rdx = v4529;

    // 0x1428dcf77: mov rcx, rdx
    rcx = v4540;

    // 0x1428dcf7e: mov rsi, rdx
    rsi = v4540;

    // 0x1428dcfbc: mov r8, r9
    r8 = v3900;

    // 0x1428dcfbf: mov rsi, r9
    rsi = v3900;

    // 0x1428dcfc2: xor rsi, rbx
    rsi = t63;

    // 0x1428dcfc5: imul rsi, rbx
    rsi = t64;

    // 0x1428dcfc9: mov rcx, rsi
    rcx = v4639;

    // 0x1428dcfcc: shr rcx, 0x3c
    rcx = t65;

    // 0x1428dcfd0: mov rdx, rsi
    rdx = v4639;

    // 0x1428dcfd3: shr rdx, 0x20
    rdx = t66;

    // 0x1428dcfd7: shr rdx, cl
    rdx = t67;

    // 0x1428dcfda: xor rdx, rsi
    rdx = t68;

    // 0x1428dcfe7: mov rax, r9
    rax = v3900;

    // 0x1428dcfea: xor rax, rsi
    rax = t69;

    // 0x1428dcfed: imul rax, rsi
    rax = t70;

    // 0x1428dcff1: mov rcx, rax
    rcx = v4686;

    // 0x1428dcff4: shr rcx, 0x3c
    rcx = t71;

    // 0x1428dcff8: mov rdi, rax
    rdi = v4686;

    // 0x1428dcffb: shr rdi, 0x20
    rdi = t72;

    // 0x1428dcfff: shr rdi, cl
    rdi = t73;

    // 0x1428dd002: imul rdx, rbx
    rdx = t74;

    // 0x1428dd006: xor rdi, rax
    rdi = t75;

    // 0x1428dd009: imul rdi, rsi
    rdi = t76;

    // 0x1428dd00d: xor rdi, rdx
    rdi = t77;

    // 0x1428dd01c: xor rsi, rdi
    rsi = t78;

    // 0x1428dd01f: sete bl
    rbx = t79;

    // 0x1428dd033: xor r9, rax
    r9 = t80;

    // 0x1428dd036: imul r9, rax
    r9 = t81;

    // 0x1428dd03a: mov rcx, r9
    rcx = v4775;

    // 0x1428dd03d: shr rcx, 0x3c
    rcx = t82;

    // 0x1428dd041: mov rdi, r9
    rdi = v4775;

    // 0x1428dd044: shr rdi, 0x20
    rdi = t83;

    // 0x1428dd048: shr rdi, cl
    rdi = t84;

    // 0x1428dd04b: xor rdi, r9
    rdi = t85;

    // 0x1428dd04e: imul rdi, rax
    rdi = t86;

    // 0x1428dd052: xor rdi, rdx
    rdi = t87;

    // 0x1428dd05f: xor r14, rdi
    r14 = t88;

    // 0x1428dd06c: xor r8, r9
    r8 = t89;

    // 0x1428dd06f: imul r8, r9
    r8 = t90;

    // 0x1428dd073: mov rcx, r8
    rcx = v4840;

    // 0x1428dd076: shr rcx, 0x3c
    rcx = t91;

    // 0x1428dd07a: mov rdi, r8
    rdi = v4840;

    // 0x1428dd07d: shr rdi, 0x20
    rdi = t92;

    // 0x1428dd081: shr rdi, cl
    rdi = t93;

    // 0x1428dd084: xor rdi, r8
    rdi = t94;

    // 0x1428dd087: imul rdi, r9
    rdi = t95;

    // 0x1428dd08b: xor rdi, rdx
    rdi = t96;

    // 0x1428dd098: xor r10, rdi
    r10 = t97;

    // 0x1428dd09b: or rsi, r14
    rsi = t98;

    // 0x1428dd09e: or rsi, r10
    rsi = t99;

    // 0x1428dd0a1: setne cl
    rcx = t100;

    // 0x1428dd0b6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428dd0c5: mov rdi, rcx
    rdi = v4935;

    // 0x1428dd0c8: mov r8, rcx
    r8 = v4935;

    // 0x1428dd0cb: xor rdi, rsi
    rdi = t101;

    // 0x1428dd0ce: imul rdi, rsi
    rdi = t102;

    // 0x1428dd0d2: mov rcx, rdi
    rcx = v4950;

    // 0x1428dd0d5: shr rcx, 0x3c
    rcx = t103;

    // 0x1428dd0d9: mov rax, rdi
    rax = v4950;

    // 0x1428dd0dc: shr rax, 0x20
    rax = t104;

    // 0x1428dd0e0: shr rax, cl
    rax = t105;

    // 0x1428dd0e3: mov r12, qword ptr [rbp - 0x118]
    r12 = v4613;

    // 0x1428dd0f4: xor rax, rdi
    rax = t106;

    // 0x1428dd0f7: imul rax, rsi
    rax = t107;

    // 0x1428dd105: mov rsi, r8
    rsi = v4941;

    // 0x1428dd108: xor rsi, rdx
    rsi = t108;

    // 0x1428dd10b: imul rsi, rdx
    rsi = t109;

    // 0x1428dd10f: mov rcx, rsi
    rcx = v5021;

    // 0x1428dd112: shr rcx, 0x3c
    rcx = t110;

    // 0x1428dd116: mov rdi, rsi
    rdi = v5021;

    // 0x1428dd119: shr rdi, 0x20
    rdi = t111;

    // 0x1428dd11d: shr rdi, cl
    rdi = t112;

    // 0x1428dd120: xor rdi, rsi
    rdi = t113;

    // 0x1428dd123: imul rdi, rdx
    rdi = t114;

    // 0x1428dd127: xor rdi, rax
    rdi = t115;

    // 0x1428dd134: xor rdx, rdi
    rdx = t116;

    // 0x1428dd141: mov rdi, r8
    rdi = v4941;

    // 0x1428dd144: mov r9, r8
    r9 = v4941;

    // 0x1428dd14e: xor rdi, rsi
    rdi = t117;

    // 0x1428dd151: imul rdi, rsi
    rdi = t118;

    // 0x1428dd155: mov rcx, rdi
    rcx = v5101;

    // 0x1428dd158: shr rcx, 0x3c
    rcx = t119;

    // 0x1428dd15c: mov r8, rdi
    r8 = v5101;

    // 0x1428dd15f: shr r8, 0x20
    r8 = t120;

    // 0x1428dd163: shr r8, cl
    r8 = t121;

    // 0x1428dd166: xor r8, rdi
    r8 = t122;

    // 0x1428dd169: imul r8, rsi
    r8 = t123;

    // 0x1428dd16d: xor r8, rax
    r8 = t124;

    // 0x1428dd181: mov rdi, r9
    rdi = v5081;

    // 0x1428dd184: xor rdi, rsi
    rdi = t125;

    // 0x1428dd187: imul rdi, rsi
    rdi = t126;

    // 0x1428dd18b: mov rcx, rdi
    rcx = v5170;

    // 0x1428dd18e: shr rcx, 0x3c
    rcx = t127;

    // 0x1428dd192: mov r11, rdi
    r11 = v5170;

    // 0x1428dd195: shr r11, 0x20
    r11 = t128;

    // 0x1428dd199: shr r11, cl
    r11 = t129;

    // 0x1428dd1a6: xor rcx, r8
    rcx = t130;

    // 0x1428dd1a9: or rcx, rdx
    rcx = t131;

    // 0x1428dd1ac: xor r11, rdi
    r11 = t132;

    // 0x1428dd1af: imul r11, rsi
    r11 = t133;

    // 0x1428dd1b3: xor r11, rax
    r11 = t134;

    // 0x1428dd1c0: xor rdx, r11
    rdx = t135;

    // 0x1428dd1c3: mov r8, qword ptr [rbp - 0x168]
    r8 = v3214;

    // 0x1428dd1cd: mov rax, qword ptr [rbp - 0x138]
    rax = v3143;

    // 0x1428dd1d9: or rdx, rcx
    rdx = t136;

    // 0x1428dd1dc: sete dil
    rdi = t137;

    // 0x1428dd1e0: mov rdx, rax
    rdx = v5246;

    // 0x1428dd20a: or rdx, rsi
    rdx = v5308;

    // 0x1428dd20d: mov r9, rax
    r9 = v5295;

    // 0x1428dd210: or r9, qword ptr [rbp - 0x120]
    r9 = v4185;

    // 0x1428dd217: or r9, qword ptr [rbp - 0x128]
    r9 = v4214;

    // 0x1428dd21e: or r9, rdx
    r9 = v5321;

    // 0x1428dd221: mov rsi, rdx
    rsi = v5321;

    // 0x1428dd22b: or r9, r12
    r9 = v4981;

    // 0x1428dd23c: or r10, r14
    r10 = t138;

    // 0x1428dd23f: sete dl
    rdx = t139;

    // 0x1428dd242: and ebx, edx
    rbx = t140;

    // 0x1428dd244: or eax, ebx
    rax = t141;

    // 0x1428dd246: or r13d, eax
    r13 = t141;

    // 0x1428dd24d: or r15d, r13d
    r15 = t141;

    // 0x1428dd253: and edx, r15d
    rdx = t142;

    // 0x1428dd256: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3640;

    // 0x1428dd261: mov rax, qword ptr [rbp - 0xa8]
    rax = v3868;

    // 0x1428dd268: or rax, r9
    rax = v5463;

    // 0x1428dd27f: imul rax, rcx
    rax = v5490;

    // 0x1428dd290: and edx, 1
    rdx = t143;

    // 0x1428dd293: or rdx, rsi
    rdx = v5507;

    // 0x1428dd2a7: imul rax, rdx
    rax = t144;

    // 0x1428dd2b5: add rdx, rax
    rdx = t145;

    // 0x1428dd2b8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2673;

    // 0x1428dd2bf: imul rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1428dd2cb: imul rdx, qword ptr [rax + 0xe8]
    rdx = t146;

    // 0x1428dd2da: mov r10, qword ptr [rbp - 0x190]
    r10 = v2831;

    // 0x1428dd2e1: lea eax, [r10 + 0x2bc]
    rax = t147;

    // 0x1428dd2ed: and eax, edx
    rax = t148;

    // 0x1428dd2ef: mov r11d, dword ptr [rbp - 0x90]
    r11 = t2;

    // 0x1428dd2f9: mov r15, qword ptr [rbp - 0x88]
    r15 = v2883;

    // 0x1428dd300: mov r14d, r15d
    r14 = t149;

    // 0x1428dd303: adc r14d, 0
    r14 = t150;

    // 0x1428dd307: mov ecx, r14d
    rcx = t150;

    // 0x1428dd30a: shl r14, 0x1f
    r14 = t151;

    // 0x1428dd30e: or r14, rax
    r14 = t152;

    // 0x1428dd311: and ecx, edx
    rcx = t153;

    // 0x1428dd319: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t7;

    // 0x1428dd321: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2971;

    // 0x1428dd325: mov eax, edi
    rax = t154;

    // 0x1428dd327: adc al, 0
    rax = t155;

    // 0x1428dd329: movzx eax, al
    rax = t156;

    // 0x1428dd32c: shl rax, 0x3e
    rax = t157;

    // 0x1428dd33a: and r14, r8
    r14 = t158;

    // 0x1428dd33d: or r14, rax
    r14 = t159;

    // 0x1428dd347: mov rax, r12
    rax = v5695;

    // 0x1428dd34a: sub rax, r14
    rax = t160;

    // 0x1428dd34d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3245;

    // 0x1428dd351: imul rax, rsi
    rax = v5699;

    // 0x1428dd35c: lea ecx, [r10 + 0xc]
    rcx = t161;

    // 0x1428dd360: and ecx, r9d
    rcx = t162;

    // 0x1428dd366: mov eax, r15d
    rax = t163;

    // 0x1428dd369: adc eax, 0
    rax = t164;

    // 0x1428dd36c: mov edx, eax
    rdx = t164;

    // 0x1428dd36e: shl rax, 0x1f
    rax = t165;

    // 0x1428dd372: or rax, rcx
    rax = t166;

    // 0x1428dd375: and edx, r9d
    rdx = t167;

    // 0x1428dd37a: mov ecx, edi
    rcx = t168;

    // 0x1428dd37c: adc cl, 0
    rcx = t169;

    // 0x1428dd37f: movzx ecx, cl
    rcx = t170;

    // 0x1428dd382: shl rcx, 0x3e
    rcx = t171;

    // 0x1428dd386: and rax, r8
    rax = t172;

    // 0x1428dd389: or rax, rcx
    rax = t173;

    // 0x1428dd38c: sub r12, rax
    r12 = t174;

    // 0x1428dd38f: imul r12, rsi
    r12 = v5823;

    // 0x1428dd397: lea ecx, [r10 + 0x10]
    rcx = t175;

    // 0x1428dd39b: and ecx, r9d
    rcx = t176;

    // 0x1428dd3a1: mov r13d, r15d
    r13 = t177;

    // 0x1428dd3a4: adc r13d, 0
    r13 = t178;

    // 0x1428dd3a8: mov edx, r13d
    rdx = t178;

    // 0x1428dd3ab: shl r13, 0x1f
    r13 = t179;

    // 0x1428dd3af: or r13, rcx
    r13 = t180;

    // 0x1428dd3b2: and edx, r9d
    rdx = t181;

    // 0x1428dd3b7: mov ecx, edi
    rcx = t182;

    // 0x1428dd3b9: adc cl, 0
    rcx = t183;

    // 0x1428dd3bc: movzx ecx, cl
    rcx = t184;

    // 0x1428dd3bf: shl rcx, 0x3e
    rcx = t185;

    // 0x1428dd3c3: and r13, r8
    r13 = t186;

    // 0x1428dd3c6: mov r12, r8
    r12 = v5679;

    // 0x1428dd3c9: or r13, rcx
    r13 = t187;

    // 0x1428dd3da: mov r8, rcx
    r8 = v5958;

    // 0x1428dd3dd: sub r8, r13
    r8 = t188;

    // 0x1428dd3e0: mov rdx, rsi
    rdx = v5707;

    // 0x1428dd3e3: imul r8, rsi
    r8 = v5962;

    // 0x1428dd3ee: mov r8, rcx
    r8 = v5958;

    // 0x1428dd3f1: mov rsi, rcx
    rsi = v5958;

    // 0x1428dd3f4: mov rcx, r10
    rcx = v5580;

    // 0x1428dd3f7: sub r8, r10
    r8 = t189;

    // 0x1428dd3fa: imul r8, rdx
    r8 = v5993;

    // 0x1428dd402: mov r10, rdx
    r10 = v5970;

    // 0x1428dd405: add ecx, 4
    rcx = t190;

    // 0x1428dd408: and ecx, r9d
    rcx = t191;

    // 0x1428dd40e: adc r15d, 0
    r15 = t192;

    // 0x1428dd412: mov edx, r15d
    rdx = t192;

    // 0x1428dd415: shl r15, 0x1f
    r15 = t193;

    // 0x1428dd419: or r15, rcx
    r15 = t194;

    // 0x1428dd41c: and edx, r9d
    rdx = t195;

    // 0x1428dd421: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2673;

    // 0x1428dd428: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1428dd432: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1428dd43d: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1428dd44b: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2406;

    // 0x1428dd459: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1428dd475: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1428dd483: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x1428dd491: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x1428dd49f: mov rdx, qword ptr [rcx + 0x1a0]
    rdx = v2742;

    // 0x1428dd4ad: mov rdx, qword ptr [rcx + 0x1a8]
    rdx = v2755;

    // 0x1428dd4bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3108;

    // 0x1428dd4bf: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3258;

    // 0x1428dd4ca: adc dil, 0
    rdi = t196;

    // 0x1428dd4ce: movzx ecx, dil
    rcx = t197;

    // 0x1428dd4d2: shl rcx, 0x3e
    rcx = t198;

    // 0x1428dd4d6: and r15, r12
    r15 = t199;

    // 0x1428dd4d9: or r15, rcx
    r15 = t200;

    // 0x1428dd4ed: mov r8, qword ptr [rbp - 0x168]
    r8 = v3214;

    // 0x1428dd50b: mov rcx, rsi
    rcx = v5989;

    // 0x1428dd50e: sub rcx, r15
    rcx = t201;

    // 0x1428dd511: imul rcx, r10
    rcx = v6324;

    // 0x1428dd523: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3301;

    // 0x1428dd53f: mov rbx, rsi
    rbx = v5989;

    // 0x1428dd542: imul rcx, r10
    rcx = v6361;

    // 0x1428dd546: mov r11, r10
    r11 = v6016;

    // 0x1428dd563: mov r9, rdi
    r9 = v6351;

    // 0x1428dd566: mov r15, rdi
    r15 = v6351;

    // 0x1428dd596: mov rdi, r15
    rdi = v6419;

    // 0x1428dd5a2: mov r13, rdi
    r13 = v6502;

    // 0x1428dd5ac: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5709;

    // 0x1428dd5cb: mov rcx, rbx
    rcx = v6369;

    // 0x1428dd5d1: imul rcx, r11
    rcx = v6580;

    // 0x1428dd624: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5831;

    // 0x1428dd663: mov rax, r10
    rax = v6703;

    // 0x1428dd669: mov r9, r14
    r9 = v6542;

    // 0x1428dd673: mov rsi, r10
    rsi = v6703;

    // 0x1428dd68b: mov rax, rbx
    rax = v6369;

    // 0x1428dd691: imul rax, r11
    rax = v6864;

    // 0x1428dd770: mov rax, qword ptr [rbp - 0x50]
    rax = v6703;

    // 0x1428dd77b: mov rax, qword ptr [rbp - 0x90]
    rax = v6542;

    // 0x1428dd817: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5940;

    // 0x1428dd81e: mov r8, qword ptr [rbp - 0x100]
    r8 = v5972;

    // 0x1428dd829: seta cl
    rcx = t202;

    // 0x1428dd868: mov r9, qword ptr [rbp - 0x38]
    r9 = v6419;

    // 0x1428dd87f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6421;

    // 0x1428dd892: mov rdi, rsi
    rdi = v7641;

    // 0x1428dd8a2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6707;

    // 0x1428dd8d9: mov rax, r9
    rax = v7598;

    // 0x1428dd923: mov rax, r8
    rax = v7489;

    // 0x1428dd92d: mov rsi, rdx
    rsi = v7856;

    // 0x1428dd930: mov rdx, rax
    rdx = v7864;

    // 0x1428dd936: mov r14, r8
    r14 = v7866;

    // 0x1428dd949: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7901;

    // 0x1428dd9c2: mov rsi, r14
    rsi = v7881;

    // 0x1428dda52: mov r10, rdx
    r10 = v7877;

    // 0x1428dda79: mov rax, qword ptr [rbp - 0x38]
    rax = v6419;

    // 0x1428ddac6: mov rdx, rax
    rdx = v8483;

    // 0x1428ddb1a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8088;

    // 0x1428ddb91: mov rax, qword ptr [rbp - 0x38]
    rax = v6419;

    // 0x1428ddba2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6421;

    // 0x1428ddbba: mov rax, qword ptr [rbp - 0x80]
    rax = v6502;

    // 0x1428ddbde: mov rax, qword ptr [rbp - 0x190]
    rax = v2831;

    // 0x1428ddbe5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6001;

    // 0x1428ddbf0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6233;

    // 0x1428ddbfb: mov r9, rcx
    r9 = v8932;

    // 0x1428ddc10: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8965;

    // 0x1428ddc1f: mov rdx, r8
    rdx = v8928;

    // 0x1428ddce1: mov rax, qword ptr [rbp - 0x30]
    rax = v6233;

    // 0x1428ddcec: mov rax, qword ptr [rbp - 0x28]
    rax = v8928;

    // 0x1428dddb5: mov rax, qword ptr [rbp - 0x38]
    rax = v6419;

    // 0x1428dddc6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6421;

    // 0x1428dddde: mov rax, qword ptr [rbp - 0x88]
    rax = v6272;

    // 0x1428ddde5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6332;

    // 0x1428dddec: mov rax, qword ptr [rbp - 0x80]
    rax = v6502;

    // 0x1428dde09: mov r8, rdx
    r8 = v9743;

    // 0x1428dde13: mov rax, qword ptr [rbp - 0xa8]
    rax = v6151;

    // 0x1428dde64: mov rcx, rsi
    rcx = v9713;

    // 0x1428dde71: mov r9, rsi
    r9 = v9713;

    // 0x1428dde8d: imul rcx, qword ptr [rbp - 0x48]
    rcx = v9917;

    // 0x1428ddf72: mov r12, qword ptr [rbp - 0x88]
    r12 = v9713;

    // 0x1428ddfc0: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6151;

    // 0x1428ddff9: mov rcx, rax
    rcx = v10501;

    // 0x1428de092: mov rax, qword ptr [rbp - 0x38]
    rax = v6419;

    // 0x1428de0a8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6421;

    // 0x1428de0c7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6707;

    // 0x1428de108: imul rax, qword ptr [rbp - 0x48]
    rax = v10928;

    // 0x1428de11e: mov r9, qword ptr [rbp - 0x168]
    r9 = v3214;

    // 0x1428de146: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3504;

    // 0x1428de154: mov rcx, rsi
    rcx = v10994;

    // 0x1428de15b: mov rdx, rsi
    rdx = v10994;

    // 0x1428de189: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3742;

    // 0x1428de19a: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3855;

    // 0x1428de1ad: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3900;

    // 0x1428de1b4: xor rsi, rdx
    rsi = t203;

    // 0x1428de1b7: imul rsi, rdx
    rsi = t204;

    // 0x1428de1bb: mov rcx, rsi
    rcx = v11100;

    // 0x1428de1be: shr rcx, 0x3c
    rcx = t205;

    // 0x1428de1c2: mov r8, rsi
    r8 = v11100;

    // 0x1428de1c5: shr r8, 0x20
    r8 = t206;

    // 0x1428de1c9: shr r8, cl
    r8 = t207;

    // 0x1428de1cc: xor r8, rsi
    r8 = t208;

    // 0x1428de1cf: imul r8, rdx
    r8 = t209;

    // 0x1428de1d3: xor r8, qword ptr [rbp - 0xf0]
    r8 = t210;

    // 0x1428de1da: mov rcx, r8
    rcx = v11140;

    // 0x1428de1e8: mov r15, rdi
    r15 = v11082;

    // 0x1428de1fc: sub rdx, rax
    rdx = v11177;

    // 0x1428de207: add rdx, rax
    rdx = v11160;

    // 0x1428de20a: sub rcx, rdx
    rcx = v11147;

    // 0x1428de217: add rax, rcx
    rax = t211;

    // 0x1428de224: mov r13, qword ptr [rbp - 0x1c0]
    r13 = v4262;

    // 0x1428de22b: mov rdi, r13
    rdi = v11219;

    // 0x1428de22e: xor rdi, rsi
    rdi = v11217;

    // 0x1428de235: mov rcx, rdi
    rcx = v11230;

    // 0x1428de23c: mov r8, rdi
    r8 = v11230;

    // 0x1428de24e: add rax, rdx
    rax = v11191;

    // 0x1428de270: sub rdx, rax
    rdx = v11300;

    // 0x1428de273: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5295;

    // 0x1428de27e: mov rsi, r8
    rsi = v11282;

    // 0x1428de281: sub rsi, rax
    rsi = v11316;

    // 0x1428de284: sub rsi, rdx
    rsi = v11318;

    // 0x1428de291: mov r10, qword ptr [rbp - 0x230]
    r10 = v4941;

    // 0x1428de298: mov r8, r10
    r8 = v11336;

    // 0x1428de29b: xor r8, rdi
    r8 = t212;

    // 0x1428de29e: imul r8, rdi
    r8 = t213;

    // 0x1428de2a2: mov rcx, r8
    rcx = v11347;

    // 0x1428de2a5: shr rcx, 0x3c
    rcx = t214;

    // 0x1428de2a9: mov r14, r8
    r14 = v11347;

    // 0x1428de2ac: shr r14, 0x20
    r14 = t215;

    // 0x1428de2b0: shr r14, cl
    r14 = t216;

    // 0x1428de2c0: xor r14, r8
    r14 = t217;

    // 0x1428de2c3: imul r14, rdi
    r14 = t218;

    // 0x1428de2c7: xor r14, qword ptr [rbp - 0x1d0]
    r14 = t219;

    // 0x1428de2d5: mov r8, qword ptr [rbp - 0x118]
    r8 = v4981;

    // 0x1428de2e4: add rsi, rax
    rsi = v11263;

    // 0x1428de2e7: mov rdi, r14
    rdi = v11397;

    // 0x1428de2ea: sub rdi, rax
    rdi = v11431;

    // 0x1428de2ed: sub rdi, rdx
    rdi = v11433;

    // 0x1428de2f0: sub rdi, rcx
    rdi = v11441;

    // 0x1428de2fd: sub rax, rsi
    rax = v11457;

    // 0x1428de308: sub rdi, rax
    rdi = v11449;

    // 0x1428de315: add rcx, rdi
    rcx = t220;

    // 0x1428de318: add rsi, qword ptr [rbp - 0x258]
    rsi = v6086;

    // 0x1428de31f: add rsi, rax
    rsi = v11489;

    // 0x1428de337: add rax, rcx
    rax = v11507;

    // 0x1428de358: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6099;

    // 0x1428de35f: imul rcx, rsi
    rcx = t221;

    // 0x1428de370: add rcx, rax
    rcx = v11551;

    // 0x1428de377: add rsi, rax
    rsi = v11549;

    // 0x1428de37a: mov r11, rax
    r11 = v11557;

    // 0x1428de37d: sub rsi, rcx
    rsi = v11577;

    // 0x1428de39c: add rcx, rax
    rcx = v11601;

    // 0x1428de39f: add rcx, rsi
    rcx = v11595;

    // 0x1428de3b3: mov rsi, r13
    rsi = v11219;

    // 0x1428de3b6: xor rsi, rax
    rsi = v11647;

    // 0x1428de3bd: mov rcx, rsi
    rcx = v11658;

    // 0x1428de3c4: mov rdi, rsi
    rdi = v11658;

    // 0x1428de3df: mov rsi, r13
    rsi = v11219;

    // 0x1428de3e2: xor rsi, rax
    rsi = v11698;

    // 0x1428de3e9: mov rcx, rsi
    rcx = v11709;

    // 0x1428de3f0: mov rdx, rsi
    rdx = v11709;

    // 0x1428de423: mov rax, rbx
    rax = v11310;

    // 0x1428de438: sub rcx, r10
    rcx = t222;

    // 0x1428de445: add rsi, rdi
    rsi = v11802;

    // 0x1428de448: add rsi, rcx
    rsi = t223;

    // 0x1428de459: add rax, r10
    rax = v11336;

    // 0x1428de460: add rax, rsi
    rax = v11826;

    // 0x1428de463: sub rdi, rsi
    rdi = v11790;

    // 0x1428de46e: add rdi, rax
    rdi = v11838;

    // 0x1428de48d: imul rax, qword ptr [rbp - 0x1b8]
    rax = t224;

    // 0x1428de4a6: imul rax, qword ptr [rbp - 0x110]
    rax = v11905;

    // 0x1428de4bb: imul rcx, qword ptr [rbp - 0x180]
    rcx = v3273;

    // 0x1428de4ca: mov rax, qword ptr [rbp - 0x260]
    rax = v6216;

    // 0x1428de4e0: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6125;

    // 0x1428de4e7: mov rax, qword ptr [rbp - 0x238]
    rax = v6190;

    // 0x1428de4f5: lea rcx, [r14 + rax]
    rcx = v11967;

    // 0x1428de500: add rax, r11
    rax = v11967;

    // 0x1428de503: mov r15, r11
    r15 = v11585;

    // 0x1428de506: add r14, rax
    r14 = v11994;

    // 0x1428de509: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8928;

    // 0x1428de50f: mov rax, qword ptr [rbp - 0x90]
    rax = v6542;

    // 0x1428de522: mov r11, qword ptr [rbp - 0x78]
    r11 = v7877;

    // 0x1428de52d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9713;

    // 0x1428de538: mov r10, qword ptr [rbp - 0x50]
    r10 = v6703;

    // 0x1428de54b: mov rax, qword ptr [rbp - 0x70]
    rax = v10501;

    // 0x1428de557: mov r8, qword ptr [rbp - 0x158]
    r8 = v8483;

    // 0x1428de59a: mov rax, qword ptr [rbp - 0x30]
    rax = v6233;

    // 0x1428de5f2: mov rax, qword ptr [rbp - 0x148]
    rax = v9863;

    // 0x1428de63d: mov rdx, r12
    rdx = v12509;

    // 0x1428de647: mov rax, qword ptr [rbp - 0x188]
    rax = v11890;

    // 0x1428de64e: add rax, qword ptr [rbp - 0x38]
    rax = t225;

    // 0x1428de660: mov rax, qword ptr [rbp - 0xf8]
    rax = v6125;

    // 0x1428de672: mov rax, qword ptr [rbp - 0x130]
    rax = v11082;

    // 0x1428de696: add rcx, r15
    rcx = v12596;

    // 0x1428de699: sub rcx, rax
    rcx = v12600;

    // 0x1428de6ab: sub r14, rax
    r14 = v12004;

    // 0x1428de6ae: sub r14, rcx
    r14 = v12631;

    // 0x1428de6c0: sub rdx, rax
    rdx = v12517;

    // 0x1428de6c3: sub rdx, rcx
    rdx = v12662;

    // 0x1428de6c6: sub rdx, r14
    rdx = v12670;

    // 0x1428de6d0: mov r15, qword ptr [rbp - 0x90]
    r15 = v6542;

    // 0x1428de6ee: mov rax, qword ptr [rbp - 0x78]
    rax = v7877;

    // 0x1428de6f6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9713;

    // 0x1428de704: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12132;

    // 0x1428de711: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12191;

    // 0x1428de736: mov r14, qword ptr [rbp - 8]
    r14 = v12268;

    // 0x1428de747: mov r14, qword ptr [rbp - 0x10]
    r14 = v12321;

    // 0x1428de78f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6703;

    // 0x1428de79f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6233;

    // 0x1428de7aa: mov r11, qword ptr [rbp - 0x28]
    r11 = v8928;

    // 0x1428de7bb: mov r9, r15
    r9 = v12697;

    // 0x1428de7c7: mov rdi, rcx
    rdi = v13067;

    // 0x1428de7e3: mov rcx, r11
    rcx = v13112;

    // 0x1428de81f: mov r11, qword ptr [rbp - 0x20]
    r11 = v12757;

    // 0x1428de83a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13038;

    // 0x1428de87a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7877;

    // 0x1428de887: mov r11, qword ptr [rbp - 0xb0]
    r11 = v12789;

    // 0x1428de8a8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10501;

    // 0x1428de8b3: mov r9, qword ptr [rbp - 8]
    r9 = v12837;

    // 0x1428de8dc: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v13067;

    // 0x1428de8f3: mov r14, r10
    r14 = v13363;

    // 0x1428de8fd: mov rax, qword ptr [rbp - 0x88]
    rax = v9713;

    // 0x1428de912: mov r11, qword ptr [rbp - 0x10]
    r11 = v12869;

    // 0x1428de931: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v13058;

    // 0x1428de93b: mov r12, qword ptr [rbp - 0x48]
    r12 = v13038;

    // 0x1428de945: mov rax, qword ptr [rbp - 8]
    rax = v12837;

    // 0x1428de956: mov r11, qword ptr [rbp - 0x28]
    r11 = v13112;

    // 0x1428de983: mov rax, qword ptr [rbp - 0x50]
    rax = v6703;

    // 0x1428de9bc: mov rax, qword ptr [rbp - 0x1b8]
    rax = v12998;

    // 0x1428de9df: mov rax, qword ptr [rbp - 0x10]
    rax = v12869;

    // 0x1428dea14: mov rax, qword ptr [rbp - 0x30]
    rax = v6233;

    // 0x1428dea3a: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13836;

    // 0x1428dea4c: mov r13, qword ptr [rbp - 0x228]
    r13 = v13407;

    // 0x1428dea7d: mov r9, qword ptr [rbp - 0x70]
    r9 = v10501;

    // 0x1428deabe: mov r10, r12
    r10 = v14064;

    // 0x1428deac1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v14011;

    // 0x1428dead1: mov rax, qword ptr [rbp - 0x140]
    rax = v12941;

    // 0x1428deade: mov r15, qword ptr [rbp - 0x158]
    r15 = v8483;

    // 0x1428deaf6: mov r9, qword ptr [rbp - 0x310]
    r9 = v6303;

    // 0x1428deafd: mov r11, qword ptr [rbp - 0x300]
    r11 = v6371;

    // 0x1428deb04: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6419;

    // 0x1428deb3f: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v6560;

    // 0x1428deb46: mov r9, qword ptr [rbp - 0x2f0]
    r9 = v6588;

    // 0x1428deb91: or r8, rcx
    r8 = v14545;

    // 0x1428debac: mov r10, qword ptr [rbp - 0x178]
    r10 = v12678;

    // 0x1428debc7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11749;

    // 0x1428dec34: mov rdx, qword ptr [rbp - 0x298]
    rdx = v8394;

    // 0x1428dec68: add r11, r10
    r11 = v14561;

    // 0x1428ded3d: mov rcx, qword ptr [rbp - 0x328]
    rcx = v6791;

    // 0x1428ded44: mov rdx, qword ptr [rbp - 0x320]
    rdx = v6872;

    // 0x1428ded6a: mov rax, rcx
    rax = v15153;

    // 0x1428deda9: mov r9, r14
    r9 = v14601;

    // 0x1428dedac: mov rsi, r14
    rsi = v14601;

    // 0x1428dee47: mov rax, qword ptr [rbp - 0x2e8]
    rax = v7738;

    // 0x1428dee4e: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v7909;

    // 0x1428def00: add r8, qword ptr [rbp - 0xf8]
    r8 = v15838;

    // 0x1428def15: mov rsi, qword ptr [rbp - 0x178]
    rsi = v14569;

    // 0x1428def1c: mov r8, qword ptr [rbp - 0x70]
    r8 = v14782;

    // 0x1428def20: sub rsi, r8
    rsi = v15859;

    // 0x1428def23: add rsi, rax
    rsi = v15855;

    // 0x1428def38: add rcx, qword ptr [rbp - 0xa0]
    rcx = v15881;

    // 0x1428def3f: mov rax, qword ptr [rbp - 0x180]
    rax = v12579;

    // 0x1428def46: sub rcx, rax
    rcx = v15885;

    // 0x1428def49: mov rdi, qword ptr [rbp - 0x278]
    rdi = v12616;

    // 0x1428def50: sub rcx, rdi
    rcx = v15895;

    // 0x1428def53: mov rdx, qword ptr [rbp - 0x280]
    rdx = v12564;

    // 0x1428def5a: sub rdx, rax
    rdx = v15913;

    // 0x1428def5d: sub rdx, rdi
    rdx = v15915;

    // 0x1428def60: add rax, qword ptr [rbp - 0x1c8]
    rax = v11601;

    // 0x1428def67: add rax, rdi
    rax = v15903;

    // 0x1428def6a: mov rdi, qword ptr [rbp - 0x288]
    rdi = v12647;

    // 0x1428def71: sub rcx, rdi
    rcx = v15905;

    // 0x1428def74: sub rdx, rdi
    rdx = v15923;

    // 0x1428def77: add rax, rdi
    rax = v15947;

    // 0x1428def7a: sub rcx, r8
    rcx = v15949;

    // 0x1428def7d: sub rdx, r8
    rdx = v15957;

    // 0x1428def80: add rax, r8
    rax = v15861;

    // 0x1428def8b: sub rcx, rsi
    rcx = v15973;

    // 0x1428def8e: sub rdx, rsi
    rdx = v15981;

    // 0x1428def91: add rax, rsi
    rax = v15997;

    // 0x1428def9c: sub rdx, rcx
    rdx = v16009;

    // 0x1428def9f: add rax, rcx
    rax = v16025;

    // 0x1428defaa: add rax, rdx
    rax = v16045;

    // 0x1428defbe: imul rax, qword ptr [rbp - 0x110]
    rax = v16068;

    // 0x1428defd3: imul rcx, qword ptr [rbp - 0x248]
    rcx = v3900;

    // 0x1428defdf: mov rax, qword ptr [rbp - 0x130]
    rax = v11082;

    // 0x1428defe6: mov rdx, qword ptr [rbp - 0x240]
    rdx = v6138;

    // 0x1428df01b: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v6112;

    // 0x1428df033: mov rax, rsi
    rax = v16126;

    // 0x1428df036: sub rax, rdx
    rax = t226;

    // 0x1428df039: add rdi, rax
    rdi = t227;

    // 0x1428df03c: mov rdx, rax
    rdx = v16150;

    // 0x1428df05f: add rax, rdx
    rax = t228;

    // 0x1428df062: sub rax, rdi
    rax = v16200;

    // 0x1428df073: add rcx, rax
    rcx = t229;

    // 0x1428df091: mov rax, qword ptr [rbp - 0x350]
    rax = v6854;

    // 0x1428df0aa: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13763;

    // 0x1428df0c7: sub rsi, rdi
    rsi = v16126;

    // 0x1428df0ca: sub rsi, rcx
    rsi = v16322;

    // 0x1428df115: mov rax, qword ptr [rbp - 0x2d8]
    rax = v8906;

    // 0x1428df11c: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v8973;

    // 0x1428df145: mov r14, r9
    r14 = v16248;

    // 0x1428df14f: mov rdi, r9
    rdi = v16248;

    // 0x1428df1a9: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v2993;

    // 0x1428df1cf: mov r10, r9
    r10 = v16248;

    // 0x1428df1dd: mov rax, qword ptr [rbp - 0x50]
    rax = v16289;

    // 0x1428df1e4: mov r8, r11
    r8 = v16643;

    // 0x1428df292: or r15, rax
    r15 = v16975;

    // 0x1428df2a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v16179;

    // 0x1428df2a7: mov rcx, qword ptr [rbp - 8]
    rcx = v16150;

    // 0x1428df2ab: sub rcx, rsi
    rcx = v16997;

    // 0x1428df2ae: add rax, rcx
    rax = t230;

    // 0x1428df2b1: mov rdx, rcx
    rdx = v16999;

    // 0x1428df2c6: add rcx, rdx
    rcx = t231;

    // 0x1428df2c9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v16307;

    // 0x1428df2d0: sub rax, rdi
    rax = v17007;

    // 0x1428df2d3: mov r9, qword ptr [rbp - 0xf8]
    r9 = v16349;

    // 0x1428df2da: sub rax, r9
    rax = v17033;

    // 0x1428df2dd: mov r8, qword ptr [rbp - 0x118]
    r8 = v4981;

    // 0x1428df2e8: sub rcx, rdi
    rcx = v17023;

    // 0x1428df2eb: sub rcx, r9
    rcx = v17057;

    // 0x1428df2ee: sub rcx, rax
    rcx = v17065;

    // 0x1428df2fb: add rdx, rcx
    rdx = t232;

    // 0x1428df2fe: add rax, r9
    rax = v17041;

    // 0x1428df301: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16109;

    // 0x1428df305: add rcx, qword ptr [rbp - 0x240]
    rcx = v6138;

    // 0x1428df30c: add rcx, rsi
    rcx = v17101;

    // 0x1428df30f: add rcx, rdi
    rcx = v17109;

    // 0x1428df312: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16330;

    // 0x1428df319: sub rsi, rax
    rsi = v17125;

    // 0x1428df31c: add rcx, rax
    rcx = v17117;

    // 0x1428df327: sub rsi, rdx
    rsi = v17127;

    // 0x1428df32a: add rcx, rdx
    rcx = v17135;

    // 0x1428df335: add rcx, rsi
    rcx = v17155;

    // 0x1428df349: imul r10, qword ptr [rbp - 0x230]
    r10 = t233;

    // 0x1428df351: mov esi, r10d
    rsi = t234;

    // 0x1428df359: and esi, edi
    rsi = t235;

    // 0x1428df35b: shl esi, 3
    rsi = t236;

    // 0x1428df35e: mov eax, r10d
    rax = t237;

    // 0x1428df361: and eax, 0x7ff8000
    rax = t238;

    // 0x1428df366: lea eax, [rsi + rax*8]
    rax = t239;

    // 0x1428df369: mov rcx, r10
    rcx = v17195;

    // 0x1428df36c: shr rcx, 0x1e
    rcx = t240;

    // 0x1428df370: and edi, ecx
    rdi = t241;

    // 0x1428df372: shl edi, 3
    rdi = t242;

    // 0x1428df375: mov edx, ecx
    rdx = t243;

    // 0x1428df377: and edx, 0x7ff8000
    rdx = t244;

    // 0x1428df37d: lea edx, [rdi + rdx*8]
    rdx = t245;

    // 0x1428df380: mov r9, rdi
    r9 = v17252;

    // 0x1428df383: mov edi, r10d
    rdi = t246;

    // 0x1428df386: shr edi, 0x1b
    rdi = t247;

    // 0x1428df389: and edi, 7
    rdi = t248;

    // 0x1428df38c: or edi, edx
    rdi = t249;

    // 0x1428df390: adc edi, 0
    rdi = t250;

    // 0x1428df398: and ebx, edi
    rbx = t251;

    // 0x1428df39a: shl rdi, 0x1e
    rdi = t252;

    // 0x1428df39e: or rax, rdi
    rax = t253;

    // 0x1428df3a1: shr r10, 0x3c
    r10 = t254;

    // 0x1428df3a5: shr ecx, 0x1b
    rcx = t255;

    // 0x1428df3a8: and ecx, 7
    rcx = t256;

    // 0x1428df3b0: seta sil
    rsi = t257;

    // 0x1428df3b4: lea ecx, [rcx + r10*8]
    rcx = t258;

    // 0x1428df3b8: add esi, ecx
    rsi = t259;

    // 0x1428df3be: seta cl
    rcx = t260;

    // 0x1428df3c1: add ecx, esi
    rcx = t261;

    // 0x1428df3cd: and rdx, rax
    rdx = t262;

    // 0x1428df3d0: shl rcx, 0x3c
    rcx = t263;

    // 0x1428df3d4: or rdx, rcx
    rdx = t264;

    // 0x1428df3e1: imul rax, rdx
    rax = t265;

    // 0x1428df3e5: mov rsi, qword ptr [rbp - 0x370]
    rsi = v4232;

    // 0x1428df3ec: sub rax, rsi
    rax = v17446;

    // 0x1428df3ef: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5295;

    // 0x1428df408: sub rdx, rax
    rdx = v17468;

    // 0x1428df40f: add rdx, rax
    rdx = v17462;

    // 0x1428df412: add rsi, rdx
    rsi = v17484;

    // 0x1428df420: add rdx, rsi
    rdx = v17492;

    // 0x1428df434: imul rax, qword ptr [rbp - 0x110]
    rax = v17531;

    // 0x1428df449: imul rdx, qword ptr [rbp - 0x190]
    rdx = v2831;

    // 0x1428df455: mov rax, qword ptr [rbp - 0x1e8]
    rax = v6164;

    // 0x1428df45c: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3301;

    // 0x1428df463: sub rax, rdx
    rax = t266;

    // 0x1428df46d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4214;

    // 0x1428df474: or rsi, qword ptr [rbp - 0x120]
    rsi = v4185;

    // 0x1428df47b: or rsi, qword ptr [rbp - 0x130]
    rsi = v11082;

    // 0x1428df49e: add rdx, rsi
    rdx = v17564;

    // 0x1428df4a4: mov rsi, rdx
    rsi = v17625;

    // 0x1428df4cf: mov rax, qword ptr [rbp - 0x88]
    rax = v9713;

    // 0x1428df4dc: mov r8, rdx
    r8 = v17664;

    // 0x1428df4f4: mov r11, r8
    r11 = v17683;

    // 0x1428df50d: add rsi, rdi
    rsi = v17641;

    // 0x1428df51a: mov r12, r8
    r12 = v17683;

    // 0x1428df52f: mov r10, qword ptr [rbp - 0x108]
    r10 = v15160;

    // 0x1428df560: mov rax, qword ptr [rbp - 0x48]
    rax = v13038;

    // 0x1428df5a3: mov rax, qword ptr [rbp - 0x38]
    rax = v15432;

    // 0x1428df5ba: or rbx, rax
    rbx = v17830;

    // 0x1428df5e4: mov r8, qword ptr [rbp - 0x340]
    r8 = v9743;

    // 0x1428df5eb: mov r10, qword ptr [rbp - 0x338]
    r10 = v9925;

    // 0x1428df5f9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13038;

    // 0x1428df5fd: mov rax, qword ptr [rbp - 0x1f8]
    rax = v2993;

    // 0x1428df634: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10908;

    // 0x1428df63b: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v10936;

    // 0x1428df642: mov r10, qword ptr [rbp - 0x2c0]
    r10 = v10964;

    // 0x1428df64d: mov r10, rax
    r10 = v18145;

    // 0x1428df6b0: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v2673;

    // 0x1428df6b7: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v11519;

    // 0x1428df6c1: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v11628;

    // 0x1428df6cc: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v11858;

    // 0x1428df6d7: mov rsi, qword ptr [rbp - 0x188]
    rsi = v12532;

    // 0x1428df6e2: mov rsi, qword ptr [rbp - 0x368]
    rsi = v5550;

    // 0x1428df6ed: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v11921;

    // 0x1428df6fb: mov rsi, qword ptr [rbp - 0x360]
    rsi = v5565;

    // 0x1428df709: mov rsi, qword ptr [rbp - 0x180]
    rsi = v16049;

    // 0x1428df717: mov rsi, qword ptr [rbp - 0x20]
    rsi = v16084;

    // 0x1428df722: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17167;

    // 0x1428df72d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v17512;

    // 0x1428df73b: mov rsi, qword ptr [rbp - 8]
    rsi = v17547;

    // 0x1428df746: sete sil
    rsi = t267;

    // 0x1428df76e: or rbx, rax
    rbx = v18603;

    // 0x1428df77f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v17746;

    // 0x1428df786: add rdx, qword ptr [rbp - 0x110]
    rdx = v17601;

    // 0x1428df78d: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v17566;

    // 0x1428df794: sub rcx, rdx
    rcx = v18642;

    // 0x1428df797: mov rdx, qword ptr [rbp - 0x198]
    rdx = v17761;

    // 0x1428df7a1: mov r12, qword ptr [rbp - 0x118]
    r12 = v4981;

    // 0x1428df7ac: sub rcx, rax
    rcx = v18644;

    // 0x1428df7b7: add rax, rdx
    rax = v18652;

    // 0x1428df7ba: add rax, rcx
    rax = v18680;

    // 0x1428df7c4: mov rsi, qword ptr [rbp - 0x358]
    rsi = v6177;

    // 0x1428df7cb: mov rax, rsi
    rax = v18707;

    // 0x1428df7ce: mov rcx, qword ptr [rbp - 0x250]
    rcx = v6203;

    // 0x1428df7d5: sub rax, rcx
    rax = t268;

    // 0x1428df7e0: lea rdx, [rax + rcx]
    rdx = v18711;

    // 0x1428df7e4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v12002;

    // 0x1428df7eb: add rcx, r15
    rcx = v18711;

    // 0x1428df7ee: add rax, rcx
    rax = v18729;

    // 0x1428df817: imul rcx, rsi
    rcx = t269;

    // 0x1428df81b: mov r13, rsi
    r13 = v18707;

    // 0x1428df81e: add rcx, r15
    rcx = v18762;

    // 0x1428df821: mov rbx, qword ptr [rbp - 0x130]
    rbx = v11082;

    // 0x1428df83a: add rsi, r15
    rsi = v18784;

    // 0x1428df83d: sub rsi, rcx
    rsi = v18788;

    // 0x1428df840: mov r14, qword ptr [rbp - 0x120]
    r14 = v4185;

    // 0x1428df84b: sub rax, rcx
    rax = v18737;

    // 0x1428df84e: sub rax, rsi
    rax = v18810;

    // 0x1428df851: mov r10, qword ptr [rbp - 0x128]
    r10 = v4214;

    // 0x1428df85c: mov r8, qword ptr [rbp - 0x290]
    r8 = v12509;

    // 0x1428df863: sub r8, rcx
    r8 = v18832;

    // 0x1428df866: sub r8, rsi
    r8 = v18834;

    // 0x1428df86c: sub r8, rax
    r8 = v18842;

    // 0x1428df87c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5295;

    // 0x1428df887: sub r9, rax
    r9 = v18850;

    // 0x1428df88a: sub r9, rdi
    r9 = v18882;

    // 0x1428df8a8: add r9, r15
    r9 = v18910;

    // 0x1428df8ab: add r15, r13
    r15 = v18766;

    // 0x1428df8ae: sub r9, rcx
    r9 = v18914;

    // 0x1428df8b1: sub r15, rcx
    r15 = v18922;

    // 0x1428df8b4: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v11601;

    // 0x1428df8bb: sub r9, rsi
    r9 = v18930;

    // 0x1428df8be: sub r15, rsi
    r15 = v18938;

    // 0x1428df8c1: add rcx, rsi
    rcx = v18806;

    // 0x1428df8c4: sub r9, rax
    r9 = v18954;

    // 0x1428df8c7: mov rdx, r15
    rdx = v18962;

    // 0x1428df8ca: sub rdx, rax
    rdx = v18986;

    // 0x1428df8cd: add rcx, rax
    rcx = v18828;

    // 0x1428df8d0: sub r9, rdi
    r9 = v18978;

    // 0x1428df8d3: sub rdx, rdi
    rdx = v18988;

    // 0x1428df8d6: add rcx, rdi
    rcx = v18878;

    // 0x1428df8dd: sub r9, r8
    r9 = v19004;

    // 0x1428df8e0: sub rdx, r8
    rdx = v19012;

    // 0x1428df8e3: add rcx, r8
    rcx = v19028;

    // 0x1428df8e6: mov r15, qword ptr [rbp - 0x160]
    r15 = v5308;

    // 0x1428df8f1: sub rdx, r9
    rdx = v19040;

    // 0x1428df8f4: add rcx, r9
    rcx = v19058;

    // 0x1428df8ff: add rcx, rdx
    rcx = v19078;

    // 0x1428df902: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2673;

    // 0x1428df921: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v6112;

    // 0x1428df928: mov rax, r13
    rax = v19112;

    // 0x1428df92e: mov rdi, rax
    rdi = v19116;

    // 0x1428df945: mov r8, rdi
    r8 = v19126;

    // 0x1428df948: sub r8, rsi
    r8 = v19148;

    // 0x1428df95c: add rdx, rsi
    rdx = v19144;

    // 0x1428df969: add rsi, qword ptr [rbp - 0x318]
    rsi = t270;

    // 0x1428df970: mov r14, qword ptr [rbp - 0x258]
    r14 = v6086;

    // 0x1428df97a: sub rdi, rdx
    rdi = v19192;

    // 0x1428df97d: add rsi, rdi
    rsi = t271;

    // 0x1428df984: sub rdi, rsi
    rdi = v19200;

    // 0x1428df998: mov r8, qword ptr [rbp - 0x308]
    r8 = v11282;

    // 0x1428df9a2: sub r8, r10
    r8 = v19244;

    // 0x1428df9ba: sub rdi, r8
    rdi = v19220;

    // 0x1428df9ca: mov rdi, rax
    rdi = v19116;

    // 0x1428df9cd: sub rdi, rdx
    rdi = v19294;

    // 0x1428df9da: sub rdi, rsi
    rdi = v19312;

    // 0x1428df9dd: sub rdi, r10
    rdi = v19320;

    // 0x1428df9e0: sub rdi, r11
    rdi = v19328;

    // 0x1428df9e7: sub rdi, r9
    rdi = v19336;

    // 0x1428df9fa: add rcx, rdx
    rcx = v19366;

    // 0x1428df9fd: add rcx, rsi
    rcx = v19374;

    // 0x1428dfa00: add rcx, r8
    rcx = v19382;

    // 0x1428dfa03: add rcx, r9
    rcx = v19390;

    // 0x1428dfa13: mov r11, qword ptr [rbp - 0x138]
    r11 = v5273;

    // 0x1428dfa1e: add rdx, r10
    rdx = v19408;

    // 0x1428dfa21: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2673;

    // 0x1428dfa40: mov r9, qword ptr [rbp - 0x130]
    r9 = v11082;

    // 0x1428dfa4b: mov rdx, rax
    rdx = v19443;

    // 0x1428dfa4e: sub rdx, rcx
    rdx = v19467;

    // 0x1428dfa65: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4185;

    // 0x1428dfa70: sub rax, rcx
    rax = v19487;

    // 0x1428dfa73: sub rax, rsi
    rax = v19501;

    // 0x1428dfa83: add rcx, r14
    rcx = v19190;

    // 0x1428dfa89: add rcx, rsi
    rcx = v19535;

    // 0x1428dfa9d: add rax, rdx
    rax = v19553;

    // 0x1428dfac7: add rax, rcx
    rax = v19586;

    // 0x1428dfae2: add rdx, rcx
    rdx = v19614;

    // 0x1428dfae9: add rdx, rax
    rdx = v19616;

    // 0x1428dfafe: mov rdx, qword ptr [rbp - 0x348]
    rdx = v11034;

    // 0x1428dfb0c: mov rcx, qword ptr [rbp - 0x330]
    rcx = v11397;

    // 0x1428dfb13: sub rcx, rdx
    rcx = t272;

    // 0x1428dfb16: sub rcx, rax
    rcx = v19665;

    // 0x1428dfb19: mov rsi, rcx
    rsi = v19673;

    // 0x1428dfb26: add rcx, rsi
    rcx = t273;

    // 0x1428dfb30: add rdx, rax
    rdx = v19693;

    // 0x1428dfb40: add rax, rcx
    rax = v19715;

    // 0x1428dfb71: add rdx, rsi
    rdx = v19754;

    // 0x1428dfb78: sub rsi, rdx
    rsi = v19750;

    // 0x1428dfb85: lea rdi, [rsi + rcx]
    rdi = v19776;

    // 0x1428dfb91: sub rsi, rdi
    rsi = v19768;

    // 0x1428dfb9e: add r8, rsi
    r8 = v19792;

    // 0x1428dfba9: sub rsi, r8
    rsi = v19784;

    // 0x1428dfbb6: add r9, rsi
    r9 = v19814;

    // 0x1428dfbc1: sub rsi, r9
    rsi = v19806;

    // 0x1428dfbc4: add rcx, rsi
    rcx = v19776;

    // 0x1428dfbcb: sub rsi, rcx
    rsi = v19828;

    // 0x1428dfbd8: add r10, rsi
    r10 = v19856;

    // 0x1428dfbdf: add rax, r13
    rax = v19112;

    // 0x1428dfbe2: add rax, rdx
    rax = v19870;

    // 0x1428dfbe5: add rax, rdi
    rax = v19878;

    // 0x1428dfbe8: add rax, r8
    rax = v19886;

    // 0x1428dfbeb: add rax, r9
    rax = v19894;

    // 0x1428dfbee: add rax, rcx
    rax = v19902;

    // 0x1428dfbf1: add rax, r10
    rax = v19910;

    // 0x1428dfc0f: pop rbp
    rbp = v2057;

    // 0x1403fa01e: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v19565;

    // 0x1403fa026: mov rax, qword ptr [r12 + 0xf0]
    rax = v18488;

    // 0x1403fa02e: mov rbx, qword ptr [r12 + 0x150]
    rbx = v18688;

    // 0x1403fa036: mov rcx, qword ptr [r12 + 8]
    rcx = v18410;

    // 0x1403fa03b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v19082;

    // 0x1403fa043: mov rsi, qword ptr [r12 + 0x198]
    rsi = v19422;

    // 0x14016d0c7: mov rax, qword ptr [r12]
    rax = v18397;

    // 0x142c0ce98: mov rbp, rsp
    rbp = v20105;

    // 0x142c0ce9b: sub rsp, 0x318
    rsp = 0x7fff001feb18;

    // 0x142c0cea2: mov r13, qword ptr [r12 + 0x120]
    r13 = v18540;

    // 0x142c0ceaa: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v20066;

    // 0x142c0cec9: mov eax, r13d
    rax = t274;

    // 0x142c0cecc: and eax, esi
    rax = t275;

    // 0x142c0ced9: lea eax, [rcx + r13]
    rax = t276;

    // 0x142c0cedd: and eax, esi
    rax = t277;

    // 0x142c0cedf: mov rdx, r13
    rdx = v20127;

    // 0x142c0cee2: shr rdx, 0x19
    rdx = t278;

    // 0x142c0cee6: mov edi, edx
    rdi = t279;

    // 0x142c0cee8: and edi, esi
    rdi = t280;

    // 0x142c0cef2: setb r8b
    r8 = t281;

    // 0x142c0cef6: lea ecx, [r8 + rdx]
    rcx = t282;

    // 0x142c0cefa: mov rdi, rcx
    rdi = v20228;

    // 0x142c0cefd: shl rdi, 0x19
    rdi = t283;

    // 0x142c0cf01: or rax, rdi
    rax = t284;

    // 0x142c0cf04: mov rsi, r13
    rsi = v20127;

    // 0x142c0cf07: shr rsi, 0x32
    rsi = t285;

    // 0x142c0cf18: sete r9b
    r9 = t286;

    // 0x142c0cf1c: and r9d, r8d
    r9 = t287;

    // 0x142c0cf1f: add r9d, esi
    r9 = t288;

    // 0x142c0cf22: shl r9, 0x32
    r9 = t289;

    // 0x142c0cf30: and rax, rcx
    rax = t290;

    // 0x142c0cf3a: sub rax, rcx
    rax = t291;

    // 0x142c0cf3d: add rax, r9
    rax = t292;

    // 0x142c0cf58: mov rdi, r10
    rdi = v20129;

    // 0x142c0cf6d: mov rcx, qword ptr [r12 + 0x108]
    rcx = v18527;

    // 0x142c0cf94: mov r9, r10
    r9 = v20406;

    // 0x142c0cf97: xor r9, r8
    r9 = v20410;

    // 0x142c0cf9e: mov rcx, r9
    rcx = v20421;

    // 0x142c0cfa5: mov rax, r9
    rax = v20421;

    // 0x142c0cfac: shr rax, cl
    rax = v20436;

    // 0x142c0cfc0: mov r9, r10
    r9 = v20406;

    // 0x142c0cfc3: mov r14, r10
    r14 = v20406;

    // 0x142c0cfc6: xor r9, r8
    r9 = v20461;

    // 0x142c0cfcd: mov rcx, r9
    rcx = v20474;

    // 0x142c0cfd4: mov r10, r9
    r10 = v20474;

    // 0x142c0cfff: mov r11, r14
    r11 = v20465;

    // 0x142c0d009: xor r11, r10
    r11 = v20530;

    // 0x142c0d010: mov rcx, r11
    rcx = v20552;

    // 0x142c0d017: mov r9, r11
    r9 = v20552;

    // 0x142c0d039: mov r11, r14
    r11 = v20465;

    // 0x142c0d03c: xor r11, r10
    r11 = v20610;

    // 0x142c0d043: mov rcx, r11
    rcx = v20621;

    // 0x142c0d04a: mov r14, r11
    r14 = v20621;

    // 0x142c0d061: or rcx, r8
    rcx = v20523;

    // 0x142c0d07b: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v20025;

    // 0x142c0d0a6: or r8, rcx
    r8 = v20659;

    // 0x142c0d0b7: mov r9, r13
    r9 = v20127;

    // 0x142c0d0ba: xor r9, r8
    r9 = t293;

    // 0x142c0d0bd: imul r9, r8
    r9 = t294;

    // 0x142c0d0c1: mov rcx, r9
    rcx = v20764;

    // 0x142c0d0c4: shr rcx, 0x3c
    rcx = t295;

    // 0x142c0d0c8: mov rax, r9
    rax = v20764;

    // 0x142c0d0cb: shr rax, 0x20
    rax = t296;

    // 0x142c0d0cf: shr rax, cl
    rax = t297;

    // 0x142c0d0d2: xor rax, r9
    rax = t298;

    // 0x142c0d0df: mov r11, r13
    r11 = v20127;

    // 0x142c0d0e2: xor r11, r10
    r11 = t299;

    // 0x142c0d0e5: imul r11, r10
    r11 = t300;

    // 0x142c0d0e9: mov rcx, r11
    rcx = v20811;

    // 0x142c0d0ec: shr rcx, 0x3c
    rcx = t301;

    // 0x142c0d0f0: mov r9, r11
    r9 = v20811;

    // 0x142c0d0f3: shr r9, 0x20
    r9 = t302;

    // 0x142c0d0f7: shr r9, cl
    r9 = t303;

    // 0x142c0d0fa: imul rax, r8
    rax = t304;

    // 0x142c0d0fe: xor r9, r11
    r9 = t305;

    // 0x142c0d101: imul r9, r10
    r9 = t306;

    // 0x142c0d105: xor r9, rax
    r9 = t307;

    // 0x142c0d112: mov r10, r13
    r10 = v20127;

    // 0x142c0d115: xor r10, r8
    r10 = t308;

    // 0x142c0d118: imul r10, r8
    r10 = t309;

    // 0x142c0d11c: mov rcx, r10
    rcx = v20873;

    // 0x142c0d11f: shr rcx, 0x3c
    rcx = t310;

    // 0x142c0d123: mov r11, r10
    r11 = v20873;

    // 0x142c0d126: shr r11, 0x20
    r11 = t311;

    // 0x142c0d12a: shr r11, cl
    r11 = t312;

    // 0x142c0d137: xor rcx, r9
    rcx = t313;

    // 0x142c0d13a: xor r11, r10
    r11 = t314;

    // 0x142c0d13d: imul r11, r8
    r11 = t315;

    // 0x142c0d141: xor r11, rax
    r11 = t316;

    // 0x142c0d155: xor r8, r11
    r8 = t317;

    // 0x142c0d158: or r8, rcx
    r8 = t318;

    // 0x142c0d165: mov r10, r13
    r10 = v20127;

    // 0x142c0d168: xor r10, r9
    r10 = t319;

    // 0x142c0d16b: imul r10, r9
    r10 = t320;

    // 0x142c0d16f: mov rcx, r10
    rcx = v20967;

    // 0x142c0d172: shr rcx, 0x3c
    rcx = t321;

    // 0x142c0d176: mov r11, r10
    r11 = v20967;

    // 0x142c0d179: shr r11, 0x20
    r11 = t322;

    // 0x142c0d17d: shr r11, cl
    r11 = t323;

    // 0x142c0d180: xor r11, r10
    r11 = t324;

    // 0x142c0d183: imul r11, r9
    r11 = t325;

    // 0x142c0d187: xor r11, rax
    r11 = t326;

    // 0x142c0d194: xor rcx, r11
    rcx = t327;

    // 0x142c0d1a1: or rcx, r8
    rcx = t328;

    // 0x142c0d1a9: sete cl
    rcx = t329;

    // 0x142c0d1b5: mov r8, r14
    r8 = v21023;

    // 0x142c0d1b8: or r8, rcx
    r8 = v21052;

    // 0x142c0d1d9: mov r9, r8
    r9 = v21072;

    // 0x142c0d1dc: or r9, rcx
    r9 = v21110;

    // 0x142c0d1fe: add r8, rcx
    r8 = v21154;

    // 0x142c0d201: imul r8, qword ptr [r12 + 0x50]
    r8 = t330;

    // 0x142c0d214: lea ecx, [r8 + r13]
    rcx = t331;

    // 0x142c0d21d: and ecx, eax
    rcx = t332;

    // 0x142c0d225: setb r9b
    r9 = t333;

    // 0x142c0d229: lea r8d, [r9 + rdx]
    r8 = t334;

    // 0x142c0d22d: mov r10, r8
    r10 = v21212;

    // 0x142c0d230: shl r10, 0x19
    r10 = t335;

    // 0x142c0d234: or rcx, r10
    rcx = t336;

    // 0x142c0d241: sete r10b
    r10 = t337;

    // 0x142c0d245: and r10d, r9d
    r10 = t338;

    // 0x142c0d248: mov r14, qword ptr [rbp - 0x18]
    r14 = v20248;

    // 0x142c0d24c: add r10d, r14d
    r10 = t339;

    // 0x142c0d24f: shl r10, 0x32
    r10 = t340;

    // 0x142c0d25d: and rcx, r15
    rcx = t341;

    // 0x142c0d267: sub rcx, r11
    rcx = t342;

    // 0x142c0d26a: add rcx, r10
    rcx = t343;

    // 0x142c0d271: lea r8d, [r13 + 0xc]
    r8 = t344;

    // 0x142c0d275: and r8d, eax
    r8 = t345;

    // 0x142c0d278: mov esi, dword ptr [rbp - 0xe0]
    rsi = t275;

    // 0x142c0d281: mov r9d, edx
    r9 = t346;

    // 0x142c0d288: adc r9d, 0
    r9 = t347;

    // 0x142c0d28c: mov r10d, r9d
    r10 = t347;

    // 0x142c0d28f: shl r9, 0x19
    r9 = t348;

    // 0x142c0d293: or r8, r9
    r8 = t349;

    // 0x142c0d296: and r10d, eax
    r10 = t350;

    // 0x142c0d299: mov edi, dword ptr [rbp - 4]
    rdi = t280;

    // 0x142c0d29f: mov r9d, r14d
    r9 = t351;

    // 0x142c0d2a2: adc r9w, 0
    r9 = t352;

    // 0x142c0d2a7: movzx r9d, r9w
    r9 = t353;

    // 0x142c0d2ab: shl r9, 0x32
    r9 = t354;

    // 0x142c0d2af: and r8, r15
    r8 = t355;

    // 0x142c0d2b2: sub r8, r11
    r8 = t356;

    // 0x142c0d2b5: add r8, r9
    r8 = t357;

    // 0x142c0d2bc: lea r9d, [r13 + 0x10]
    r9 = t358;

    // 0x142c0d2c0: and r9d, eax
    r9 = t359;

    // 0x142c0d2c6: mov esi, edx
    rsi = t360;

    // 0x142c0d2c8: adc esi, 0
    rsi = t361;

    // 0x142c0d2cb: mov r10d, esi
    r10 = t361;

    // 0x142c0d2ce: shl rsi, 0x19
    rsi = t362;

    // 0x142c0d2d2: or r9, rsi
    r9 = t363;

    // 0x142c0d2d5: and r10d, eax
    r10 = t364;

    // 0x142c0d2db: mov esi, r14d
    rsi = t365;

    // 0x142c0d2de: adc si, 0
    rsi = t366;

    // 0x142c0d2e2: movzx esi, si
    rsi = t367;

    // 0x142c0d2e5: shl rsi, 0x32
    rsi = t368;

    // 0x142c0d2e9: and r9, r15
    r9 = t369;

    // 0x142c0d2ec: mov rdx, r11
    rdx = v21281;

    // 0x142c0d2ef: sub r9, r11
    r9 = t370;

    // 0x142c0d2f2: add r9, rsi
    r9 = t371;

    // 0x142c0d2fd: mov rsi, r13
    rsi = v20127;

    // 0x142c0d307: sub rsi, r11
    rsi = t372;

    // 0x142c0d30e: mov r15, qword ptr [r12 + 0x48]
    r15 = v18436;

    // 0x142c0d313: mov rax, r15
    rax = v21580;

    // 0x142c0d316: shr rax, 0x23
    rax = t373;

    // 0x142c0d321: lea r10, [r15 + 0x1c]
    r10 = t374;

    // 0x142c0d336: and r10, r11
    r10 = t375;

    // 0x142c0d33d: mov r11d, eax
    r11 = t376;

    // 0x142c0d340: adc r11d, 0
    r11 = t377;

    // 0x142c0d344: shl r11, 0x23
    r11 = t378;

    // 0x142c0d348: or r11, r10
    r11 = t379;

    // 0x142c0d357: mov rax, qword ptr [rbp - 0x160]
    rax = v20129;

    // 0x142c0d369: sub rdx, r11
    rdx = t380;

    // 0x142c0d36c: imul rdx, rdi
    rdx = v21690;

    // 0x142c0d370: add rdx, r11
    rdx = t381;

    // 0x142c0d377: lea r10d, [r13 + 4]
    r10 = t382;

    // 0x142c0d380: and r10d, edx
    r10 = t383;

    // 0x142c0d389: setb bl
    rbx = t384;

    // 0x142c0d38c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20185;

    // 0x142c0d390: add edx, ebx
    rdx = t385;

    // 0x142c0d392: mov r11, rdx
    r11 = v21754;

    // 0x142c0d395: shl r11, 0x19
    r11 = t386;

    // 0x142c0d399: or r10, r11
    r10 = t387;

    // 0x142c0d3a5: sete r11b
    r11 = t388;

    // 0x142c0d3a9: and r11d, ebx
    r11 = t389;

    // 0x142c0d3ac: add r11d, r14d
    r11 = t390;

    // 0x142c0d3af: shl r11, 0x32
    r11 = t391;

    // 0x142c0d3bd: and r10, rdx
    r10 = t392;

    // 0x142c0d3c0: or r10, r11
    r10 = t393;

    // 0x142c0d3d0: mov rbx, rax
    rbx = v21667;

    // 0x142c0d3e0: mov rdi, qword ptr [r12]
    rdi = v20045;

    // 0x142c0d3eb: mov rax, qword ptr [r12 + 8]
    rax = v18410;

    // 0x142c0d3f7: mov rax, qword ptr [r12 + 0x30]
    rax = v18423;

    // 0x142c0d400: mov rax, qword ptr [r12 + 0xa8]
    rax = v18462;

    // 0x142c0d40c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142c0d41b: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v18475;

    // 0x142c0d42a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v18488;

    // 0x142c0d439: mov rax, qword ptr [r12 + 0xf8]
    rax = v18501;

    // 0x142c0d448: mov rdi, qword ptr [r12 + 0x100]
    rdi = v18514;

    // 0x142c0d466: mov rdi, qword ptr [r12 + 0x150]
    rdi = v18688;

    // 0x142c0d475: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142c0d484: mov rax, qword ptr [r12 + 0x170]
    rax = v19082;

    // 0x142c0d493: mov rax, qword ptr [r12 + 0x198]
    rax = v19988;

    // 0x142c0d4a2: mov rax, qword ptr [r12 + 0x1a0]
    rax = v19987;

    // 0x142c0d4b8: mov rax, qword ptr [rbp - 0x38]
    rax = v20333;

    // 0x142c0d4dc: mov rax, qword ptr [rbp - 0x58]
    rax = v21702;

    // 0x142c0d4e0: sub r10, rax
    r10 = t394;

    // 0x142c0d4e3: mov r14, qword ptr [rbp - 0x60]
    r14 = v20148;

    // 0x142c0d500: imul rcx, r15
    rcx = t395;

    // 0x142c0d504: mov rax, rcx
    rax = v22128;

    // 0x142c0d507: sub rax, r13
    rax = t396;

    // 0x142c0d512: mov edx, ecx
    rdx = t397;

    // 0x142c0d519: and edx, eax
    rdx = t398;

    // 0x142c0d528: lea r12d, [rcx + 8]
    r12 = t399;

    // 0x142c0d52c: and r12d, eax
    r12 = t400;

    // 0x142c0d52f: mov rdx, rcx
    rdx = v22128;

    // 0x142c0d532: mov rsi, rcx
    rsi = v22128;

    // 0x142c0d535: shr rdx, 0x19
    rdx = t401;

    // 0x142c0d539: mov ecx, edx
    rcx = t402;

    // 0x142c0d53b: and ecx, eax
    rcx = t403;

    // 0x142c0d54f: setb al
    rax = t404;

    // 0x142c0d552: lea ecx, [rax + rdx]
    rcx = t405;

    // 0x142c0d555: mov r9, rdx
    r9 = v22203;

    // 0x142c0d558: mov rdx, rcx
    rdx = v22248;

    // 0x142c0d55b: shl rdx, 0x19
    rdx = t406;

    // 0x142c0d55f: or r12, rdx
    r12 = t407;

    // 0x142c0d562: mov r10, rsi
    r10 = v22201;

    // 0x142c0d565: mov r15, rsi
    r15 = v22201;

    // 0x142c0d568: shr r10, 0x32
    r10 = t408;

    // 0x142c0d574: sete dl
    rdx = t409;

    // 0x142c0d577: and edx, eax
    rdx = t410;

    // 0x142c0d579: add edx, r10d
    rdx = t411;

    // 0x142c0d57c: shl rdx, 0x32
    rdx = t412;

    // 0x142c0d58a: and r12, rsi
    r12 = t413;

    // 0x142c0d58d: sub r12, r13
    r12 = t414;

    // 0x142c0d590: add r12, rdx
    r12 = t415;

    // 0x142c0d5a9: lea ebx, [r15 + 0xc]
    rbx = t416;

    // 0x142c0d5ad: and ebx, r11d
    rbx = t417;

    // 0x142c0d5b5: setb al
    rax = t418;

    // 0x142c0d5b8: lea ecx, [rax + r9]
    rcx = t419;

    // 0x142c0d5bc: mov r11, r9
    r11 = v22250;

    // 0x142c0d5c6: mov rdx, rcx
    rdx = v22401;

    // 0x142c0d5c9: shl rdx, 0x19
    rdx = t420;

    // 0x142c0d5cd: or rbx, rdx
    rbx = t421;

    // 0x142c0d5d8: sete dl
    rdx = t422;

    // 0x142c0d5db: and edx, eax
    rdx = t423;

    // 0x142c0d5dd: add edx, r10d
    rdx = t424;

    // 0x142c0d5e4: shl rdx, 0x32
    rdx = t425;

    // 0x142c0d5e8: and rbx, rsi
    rbx = t426;

    // 0x142c0d5eb: sub rbx, r13
    rbx = t427;

    // 0x142c0d5ee: add rbx, rdx
    rbx = t428;

    // 0x142c0d5f1: mov rcx, r8
    rcx = v22069;

    // 0x142c0d5fc: mov r9, rdi
    r9 = v22067;

    // 0x142c0d642: mov rdx, rsi
    rdx = v22549;

    // 0x142c0d6ad: lea edx, [r15 + 0x10]
    rdx = t429;

    // 0x142c0d6b6: and edx, eax
    rdx = t430;

    // 0x142c0d6bd: setb al
    rax = t431;

    // 0x142c0d6c0: lea ecx, [rax + r11]
    rcx = t432;

    // 0x142c0d6c4: mov rsi, rcx
    rsi = v22851;

    // 0x142c0d6c7: shl rsi, 0x19
    rsi = t433;

    // 0x142c0d6cb: or rdx, rsi
    rdx = t434;

    // 0x142c0d6d6: sete sil
    rsi = t435;

    // 0x142c0d6da: and esi, eax
    rsi = t436;

    // 0x142c0d6dc: add esi, r10d
    rsi = t437;

    // 0x142c0d6df: shl rsi, 0x32
    rsi = t438;

    // 0x142c0d6ed: and rdx, rax
    rdx = t439;

    // 0x142c0d6f0: sub rdx, r13
    rdx = t440;

    // 0x142c0d6f3: add rdx, rsi
    rdx = t441;

    // 0x142c0d6f6: mov rdi, rdx
    rdi = v22926;

    // 0x142c0d6f9: mov eax, r15d
    rax = t442;

    // 0x142c0d6fc: shr eax, 2
    rax = t443;

    // 0x142c0d704: and eax, ecx
    rax = t444;

    // 0x142c0d706: imul r11d, eax, 0xbaf
    r11 = t445;

    // 0x142c0d70d: mov esi, eax
    rsi = t444;

    // 0x142c0d715: mov eax, r11d
    rax = t445;

    // 0x142c0d718: shl eax, 0xc
    rax = t446;

    // 0x142c0d71b: mov edx, r15d
    rdx = t447;

    // 0x142c0d71e: shr edx, 0xe
    rdx = t448;

    // 0x142c0d721: and edx, ecx
    rdx = t449;

    // 0x142c0d729: imul r13d, edx, 0xf4d
    r13 = t450;

    // 0x142c0d730: mov ecx, r13d
    rcx = t450;

    // 0x142c0d733: shl ecx, 0xc
    rcx = t451;

    // 0x142c0d736: imul edx, esi, 0xf4d
    rdx = t452;

    // 0x142c0d73f: add ecx, edx
    rcx = t453;

    // 0x142c0d741: mov r8d, ecx
    r8 = t453;

    // 0x142c0d744: add ecx, eax
    rcx = t454;

    // 0x142c0d746: mov rax, rcx
    rax = v23046;

    // 0x142c0d749: mov r14, qword ptr [rbp - 0x18]
    r14 = v22071;

    // 0x142c0d754: lea edx, [r14 + rax]
    rdx = t454;

    // 0x142c0d758: mov esi, edx
    rsi = t454;

    // 0x142c0d75a: sub edx, ecx
    rdx = t454;

    // 0x142c0d76d: and r8d, ecx
    r8 = t455;

    // 0x142c0d777: mov edi, eax
    rdi = t454;

    // 0x142c0d779: and edi, ecx
    rdi = t456;

    // 0x142c0d77b: mov ecx, eax
    rcx = t454;

    // 0x142c0d782: and ecx, eax
    rcx = t457;

    // 0x142c0d784: and esi, eax
    rsi = t458;

    // 0x142c0d786: mov ebx, edx
    rbx = t454;

    // 0x142c0d788: and ebx, eax
    rbx = t459;

    // 0x142c0d796: mov eax, edx
    rax = t454;

    // 0x142c0d79e: and eax, r10d
    rax = t460;

    // 0x142c0d7a1: add eax, eax
    rax = t461;

    // 0x142c0d7a3: lea ebx, [rdx + r10]
    rbx = t462;

    // 0x142c0d7a7: and ebx, r15d
    rbx = t463;

    // 0x142c0d7aa: neg eax
    rax = t464;

    // 0x142c0d7ba: add eax, edx
    rax = t465;

    // 0x142c0d7bc: add eax, 0xec25
    rax = t466;

    // 0x142c0d7c8: imul eax, dword ptr [rbp - 0x16c], 0x2c
    rax = t467;

    // 0x142c0d7cf: imul ecx, dword ptr [rbp - 0x170], 0xbaf
    rcx = t468;

    // 0x142c0d7d9: add ecx, eax
    rcx = t469;

    // 0x142c0d7db: mov r15, qword ptr [rbp - 0xa0]
    r15 = v22270;

    // 0x142c0d7e2: mov rdx, r15
    rdx = v23286;

    // 0x142c0d7e5: shr rdx, 0x1a
    rdx = t470;

    // 0x142c0d7ee: and edx, eax
    rdx = t471;

    // 0x142c0d7f7: imul eax, edx, 0xf4d
    rax = t472;

    // 0x142c0d7fd: add eax, ecx
    rax = t473;

    // 0x142c0d7ff: shr r11d, 0xc
    r11 = t474;

    // 0x142c0d803: shr r13d, 0xc
    r13 = t475;

    // 0x142c0d807: add r13d, r11d
    r13 = t476;

    // 0x142c0d80a: add r13d, eax
    r13 = t477;

    // 0x142c0d80d: mov eax, edi
    rax = t456;

    // 0x142c0d80f: shr eax, 0x12
    rax = t478;

    // 0x142c0d818: seta dl
    rdx = t479;

    // 0x142c0d821: adc edx, r13d
    rdx = t480;

    // 0x142c0d824: mov ecx, edx
    rcx = t480;

    // 0x142c0d829: shl ecx, 6
    rcx = t481;

    // 0x142c0d82c: or ecx, eax
    rcx = t482;

    // 0x142c0d82e: shr edi, 0x11
    rdi = t483;

    // 0x142c0d831: shl edx, 7
    rdx = t484;

    // 0x142c0d834: or edx, edi
    rdx = t485;

    // 0x142c0d83e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v23248;

    // 0x142c0d84a: and edi, eax
    rdi = t486;

    // 0x142c0d857: seta al
    rax = t487;

    // 0x142c0d85d: add r10d, ecx
    r10 = t482;

    // 0x142c0d866: sbb r10w, 0
    r10 = t488;

    // 0x142c0d87c: mov ecx, r10d
    rcx = t489;

    // 0x142c0d87f: and ecx, 0x16ac
    rcx = t490;

    // 0x142c0d88c: lea eax, [rax + rcx*2]
    rax = t491;

    // 0x142c0d88f: adc r10w, 0
    r10 = t492;

    // 0x142c0d894: sub r10d, eax
    r10 = t493;

    // 0x142c0d897: shl r10d, 0x12
    r10 = t494;

    // 0x142c0d89b: lea r13d, [r15 + 0x14]
    r13 = t495;

    // 0x142c0d8a4: and r13d, eax
    r13 = t496;

    // 0x142c0d8ad: setb al
    rax = t497;

    // 0x142c0d8b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v22250;

    // 0x142c0d8b7: add ecx, eax
    rcx = t498;

    // 0x142c0d8b9: mov rdx, rcx
    rdx = v23647;

    // 0x142c0d8bc: shl rdx, 0x19
    rdx = t499;

    // 0x142c0d8c0: or r13, rdx
    r13 = t500;

    // 0x142c0d8cb: sete dl
    rdx = t501;

    // 0x142c0d8ce: and edx, eax
    rdx = t502;

    // 0x142c0d8d0: add edx, dword ptr [rbp - 0x30]
    rdx = t503;

    // 0x142c0d8d3: shl rdx, 0x32
    rdx = t504;

    // 0x142c0d8e1: and r13, rax
    r13 = t505;

    // 0x142c0d8e4: or r13, rdx
    r13 = t506;

    // 0x142c0d8f1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v22113;

    // 0x142c0d905: sub r13, qword ptr [rbp - 0x58]
    r13 = t507;

    // 0x142c0d909: mov r14, qword ptr [rbp - 0x60]
    r14 = v20148;

    // 0x142c0d90d: imul r13, r14
    r13 = 0x0;

    // 0x142c0d92f: shr r12d, 0x12
    r12 = 0x0;

    // 0x142c0d951: mov rcx, qword ptr [rbp - 0x100]
    rcx = v22741;

    // 0x142c0d964: mov rdx, qword ptr [rbp - 0x68]
    rdx = v22607;

    // 0x142c0d973: mov rdx, qword ptr [rbp - 0x70]
    rdx = v22084;

    // 0x142c0d97a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v22054;

    // 0x142c0d984: mov r9, rdx
    r9 = v23932;

    // 0x142c0d987: mov rdx, rcx
    rdx = v23936;

    // 0x142c0d9cd: mov r11d, 0x2a2d7
    r11 = 0x2a2d7;

    // 0x142c0d9d7: and r15d, esi
    r15 = 0x2a2d7;

    // 0x142c0da0d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v23487;

    // 0x142c0da14: lea esi, [r10 + rsi + 0x5ab00000]
    rsi = t508;

    // 0x142c0da27: mov r9, qword ptr [rbp - 0xf8]
    r9 = v23087;

    // 0x142c0da48: mov rax, qword ptr [rbp - 0xe0]
    rax = v21580;

    // 0x142c0da4f: add rax, 0x20
    rax = t509;

    // 0x142c0da5d: and rax, rdx
    rax = t510;

    // 0x142c0da64: mov rdx, qword ptr [rbp - 0x148]
    rdx = v21584;

    // 0x142c0da6b: adc edx, 0
    rdx = t511;

    // 0x142c0da6e: mov rsi, qword ptr [rbp - 0x58]
    rsi = v21702;

    // 0x142c0da77: shl rdx, 0x23
    rdx = t512;

    // 0x142c0da7b: or rdx, rax
    rdx = t513;

    // 0x142c0da7e: mov rax, r8
    rax = v24171;

    // 0x142c0da81: sub rax, rdx
    rax = t514;

    // 0x142c0da84: mov rdi, rdx
    rdi = v24281;

    // 0x142c0da87: imul rax, qword ptr [rbp - 0x10]
    rax = v24290;

    // 0x142c0da8c: mov r8, rax
    r8 = v24300;

    // 0x142c0da96: mov rax, qword ptr [rbp - 0xa0]
    rax = v22270;

    // 0x142c0da9d: lea esi, [rax + 0x18]
    rsi = t515;

    // 0x142c0daa5: and esi, eax
    rsi = t516;

    // 0x142c0daac: setb al
    rax = t517;

    // 0x142c0daaf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v22250;

    // 0x142c0dab6: add ecx, eax
    rcx = t518;

    // 0x142c0dab8: mov rdx, rcx
    rdx = v24352;

    // 0x142c0dabb: shl rdx, 0x19
    rdx = t519;

    // 0x142c0dabf: or rsi, rdx
    rsi = t520;

    // 0x142c0daca: sete dl
    rdx = t521;

    // 0x142c0dacd: and edx, eax
    rdx = t522;

    // 0x142c0dacf: add edx, dword ptr [rbp - 0x30]
    rdx = t523;

    // 0x142c0dad2: shl rdx, 0x32
    rdx = t524;

    // 0x142c0dae0: and rsi, rax
    rsi = t525;

    // 0x142c0dae3: mov rax, rdi
    rax = v24298;

    // 0x142c0daed: sub rsi, rdi
    rsi = t526;

    // 0x142c0daf0: add rsi, rdx
    rsi = t527;

    // 0x142c0daf3: mov rdi, rsi
    rdi = v24446;

    // 0x142c0daf6: mov r10d, dword ptr [r8 + rax]
    r10 = 0x0;

    // 0x142c0dafd: mov rax, qword ptr [rbp - 0x140]
    rax = v21972;

    // 0x142c0db0a: mov r9, rax
    r9 = v24460;

    // 0x142c0db13: sub rdi, r8
    rdi = t528;

    // 0x142c0db29: and edi, eax
    rdi = 0x0;

    // 0x142c0db2b: and esi, eax
    rsi = 0x0;

    // 0x142c0db2d: mov ebx, 0x3ffff
    rbx = 0x3ffff;

    // 0x142c0db35: shr r8d, 0x12
    r8 = 0x0;

    // 0x142c0db42: and ecx, ebx
    rcx = 0x0;

    // 0x142c0db46: adc dx, 0
    rdx = 0x0;

    // 0x142c0db52: shl eax, 0x12
    rax = 0x0;

    // 0x1403db085: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x1403db08a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t529;
    *(uint8_t*)0x7fff001fee4e = t530;
    *(uint8_t*)0x7fff001fee4d = t531;
    *(uint8_t*)0x7fff001fee4c = t532;
    *(uint8_t*)0x7fff001fee4b = t533;
    *(uint8_t*)0x7fff001fee4a = t534;
    *(uint8_t*)0x7fff001fee49 = t535;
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
    *(uint8_t*)0x7fff001fee77 = t536;
    *(uint8_t*)0x7fff001fee76 = t537;
    *(uint8_t*)0x7fff001fee75 = t538;
    *(uint8_t*)0x7fff001fee74 = t539;
    *(uint8_t*)0x7fff001fee73 = t540;
    *(uint8_t*)0x7fff001fee72 = t541;
    *(uint8_t*)0x7fff001fee71 = t542;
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
    *(uint8_t*)0x7fff001fee97 = t543;
    *(uint8_t*)0x7fff001fee96 = t544;
    *(uint8_t*)0x7fff001fee95 = t545;
    *(uint8_t*)0x7fff001fee94 = t546;
    *(uint8_t*)0x7fff001fee93 = t547;
    *(uint8_t*)0x7fff001fee92 = t548;
    *(uint8_t*)0x7fff001fee91 = t549;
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
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t557;
    *(uint8_t*)0x7fff001fee26 = t558;
    *(uint8_t*)0x7fff001fee25 = t559;
    *(uint8_t*)0x7fff001fee24 = t560;
    *(uint8_t*)0x7fff001fee23 = t561;
    *(uint8_t*)0x7fff001fee22 = t562;
    *(uint8_t*)0x7fff001fee21 = t563;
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
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t571;
    *(uint8_t*)0x7fff001fef3e = t572;
    *(uint8_t*)0x7fff001fef3d = t573;
    *(uint8_t*)0x7fff001fef3c = t574;
    *(uint8_t*)0x7fff001fef3b = t575;
    *(uint8_t*)0x7fff001fef3a = t576;
    *(uint8_t*)0x7fff001fef39 = t577;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t578;
    *(uint8_t*)0x7fff001fef46 = t579;
    *(uint8_t*)0x7fff001fef45 = t580;
    *(uint8_t*)0x7fff001fef44 = t581;
    *(uint8_t*)0x7fff001fef43 = t582;
    *(uint8_t*)0x7fff001fef42 = t583;
    *(uint8_t*)0x7fff001fef41 = t584;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t585;
    *(uint8_t*)0x7fff001fef66 = t586;
    *(uint8_t*)0x7fff001fef65 = t587;
    *(uint8_t*)0x7fff001fef64 = t588;
    *(uint8_t*)0x7fff001fef63 = t589;
    *(uint8_t*)0x7fff001fef62 = t590;
    *(uint8_t*)0x7fff001fef61 = t591;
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
    *(uint8_t*)0x7fff001fef97 = t592;
    *(uint8_t*)0x7fff001fef96 = t593;
    *(uint8_t*)0x7fff001fef95 = t594;
    *(uint8_t*)0x7fff001fef94 = t595;
    *(uint8_t*)0x7fff001fef93 = t596;
    *(uint8_t*)0x7fff001fef92 = t597;
    *(uint8_t*)0x7fff001fef91 = t598;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t599;
    *(uint8_t*)0x7fff001fef9e = t600;
    *(uint8_t*)0x7fff001fef9d = t601;
    *(uint8_t*)0x7fff001fef9c = t602;
    *(uint8_t*)0x7fff001fef9b = t603;
    *(uint8_t*)0x7fff001fef9a = t604;
    *(uint8_t*)0x7fff001fef99 = t605;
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
    *(uint8_t*)0x7fff001fefb7 = t606;
    *(uint8_t*)0x7fff001fefb6 = t607;
    *(uint8_t*)0x7fff001fefb5 = t608;
    *(uint8_t*)0x7fff001fefb4 = t609;
    *(uint8_t*)0x7fff001fefb3 = t610;
    *(uint8_t*)0x7fff001fefb2 = t611;
    *(uint8_t*)0x7fff001fefb1 = t612;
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

    // 0x1403db094: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141172e9d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141172eab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141172ebd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141172ecf: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141172ee4: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1428dca0c: push rbp
    *(uint8_t*)0x7fff001fee37 = t585;
    *(uint8_t*)0x7fff001fee36 = t586;
    *(uint8_t*)0x7fff001fee35 = t587;
    *(uint8_t*)0x7fff001fee34 = t588;
    *(uint8_t*)0x7fff001fee33 = t589;
    *(uint8_t*)0x7fff001fee32 = t590;
    *(uint8_t*)0x7fff001fee31 = t591;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428dca2c: mov eax, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1428dca2e: and eax, edx
    *(bytes<0>*)<sym> = t614;

    // 0x1428dca30: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t615;
    *(uint8_t*)0x7fff001feda2 = t616;
    *(uint8_t*)0x7fff001feda1 = t617;
    *(uint32_t*)0x7fff001feda0 = v2840;

    // 0x1428dca3b: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t618;

    // 0x1428dca3f: and r9d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x1428dca48: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t620;
    *(uint8_t*)0x7fff001feca6 = t621;
    *(uint8_t*)0x7fff001feca5 = t622;
    *(uint8_t*)0x7fff001feca4 = t623;
    *(uint8_t*)0x7fff001feca3 = t624;
    *(uint8_t*)0x7fff001feca2 = t625;
    *(uint8_t*)0x7fff001feca1 = t626;
    *(uint64_t*)0x7fff001feca0 = v2831;

    // 0x1428dca53: mov esi, eax
    *(bytes<0>*)<sym> = t627;

    // 0x1428dca58: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t628;
    *(uint8_t*)0x7fff001fedae = t629;
    *(uint8_t*)0x7fff001fedad = t630;
    *(uint8_t*)0x7fff001fedac = t631;
    *(uint8_t*)0x7fff001fedab = t632;
    *(uint8_t*)0x7fff001fedaa = t633;
    *(uint8_t*)0x7fff001feda9 = t634;
    *(uint64_t*)0x7fff001feda8 = v2883;

    // 0x1428dca5f: and esi, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1428dca61: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = t636;
    *(uint8_t*)0x7fff001fed4a = t637;
    *(uint8_t*)0x7fff001fed49 = t638;
    *(uint32_t*)0x7fff001fed48 = v2906;

    // 0x1428dca6f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1428dca75: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t640;

    // 0x1428dca7b: and edx, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x1428dca92: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v2971;

    // 0x1428dca9e: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0xed;
    *(uint8_t*)0x7fff001fec3a = 0x7a;
    *(uint8_t*)0x7fff001fec39 = 0x28;
    *(uint64_t*)0x7fff001fec38 = v2993;

    // 0x1428dcab5: cmp ebx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1428dcaba: sub ecx, esi
    *(bytes<0>*)<sym> = t650;

    // 0x1428dcabc: and ecx, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x1428dcabf: cmp ecx, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x1428dcacc: movzx eax, al
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x1428dcae3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t655;
    *(uint8_t*)0x7fff001fede6 = t656;
    *(uint8_t*)0x7fff001fede5 = t657;
    *(uint8_t*)0x7fff001fede4 = t658;
    *(uint8_t*)0x7fff001fede3 = t659;
    *(uint8_t*)0x7fff001fede2 = t660;
    *(uint8_t*)0x7fff001fede1 = t661;
    *(uint64_t*)0x7fff001fede0 = v3108;

    // 0x1428dcaf3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x68dbb2a9159d7256;

    // 0x1428dcafc: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3143;

    // 0x1428dcb10: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb4decf429b3cf654;

    // 0x1428dcb23: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb4decf429b3cf653;

    // 0x1428dcb5d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3245;

    // 0x1428dcb65: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t666;
    *(uint8_t*)0x7fff001fedfa = t667;
    *(uint8_t*)0x7fff001fedf9 = t668;
    *(uint64_t*)0x7fff001fedf8 = v3258;

    // 0x1428dcb71: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3273;

    // 0x1428dcb96: mov qword ptr [rbp - 0x198], r8
    *(uint64_t*)0x7fff001fec98 = v3301;

    // 0x1428dcbb5: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1428dcbda: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1428dcbdf: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1428dcc77: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v3622;

    // 0x1428dcc81: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3640;

    // 0x1428dcc92: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3504;

    // 0x1428dccbb: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v3591;

    // 0x1428dccd4: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v3742;

    // 0x1428dccde: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3760;

    // 0x1428dcd1f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf766e8f67765499;

    // 0x1428dcd25: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3855;

    // 0x1428dcd2f: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3868;

    // 0x1428dcd42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe8fc831f61ebd688;

    // 0x1428dcde7: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t669;
    *(uint8_t*)0x7fff001fed46 = t670;
    *(uint8_t*)0x7fff001fed45 = t671;
    *(uint8_t*)0x7fff001fed44 = t672;
    *(uint8_t*)0x7fff001fed43 = t673;
    *(uint8_t*)0x7fff001fed42 = t674;
    *(uint8_t*)0x7fff001fed41 = t675;
    *(uint64_t*)0x7fff001fed40 = v3989;

    // 0x1428dce3d: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v3214;

    // 0x1428dce46: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4185;

    // 0x1428dce5a: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4214;

    // 0x1428dce69: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v4232;

    // 0x1428dcef8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dcf10: mov qword ptr [rbp - 0x1c0], r10
    *(uint64_t*)0x7fff001fec70 = v4262;

    // 0x1428dcf39: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4347;

    // 0x1428dcf4d: mov qword ptr [rbp - 0x1a0], r12
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1428dcf56: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dcfa1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dcfab: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4613;

    // 0x1428dd02c: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = t676;
    *(uint8_t*)0x7fff001febee = t677;
    *(uint8_t*)0x7fff001febed = t678;
    *(uint8_t*)0x7fff001febec = t679;
    *(uint8_t*)0x7fff001febeb = t680;
    *(uint8_t*)0x7fff001febea = t681;
    *(uint8_t*)0x7fff001febe9 = t682;
    *(uint64_t*)0x7fff001febe8 = v3900;

    // 0x1428dd0ed: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4981;

    // 0x1428dd147: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = t683;
    *(uint8_t*)0x7fff001fec06 = t684;
    *(uint8_t*)0x7fff001fec05 = t685;
    *(uint8_t*)0x7fff001fec04 = t686;
    *(uint8_t*)0x7fff001fec03 = t687;
    *(uint8_t*)0x7fff001fec02 = t688;
    *(uint8_t*)0x7fff001fec01 = t689;
    *(uint64_t*)0x7fff001fec00 = v4941;

    // 0x1428dd170: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t690;
    *(uint8_t*)0x7fff001fec66 = t691;
    *(uint8_t*)0x7fff001fec65 = t692;
    *(uint8_t*)0x7fff001fec64 = t693;
    *(uint8_t*)0x7fff001fec63 = t694;
    *(uint8_t*)0x7fff001fec62 = t695;
    *(uint8_t*)0x7fff001fec61 = t696;
    *(uint64_t*)0x7fff001fec60 = v5006;

    // 0x1428dd1e5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5273;

    // 0x1428dd1f8: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5295;

    // 0x1428dd203: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v5308;

    // 0x1428dd224: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5321;

    // 0x1428dd22e: mov qword ptr [rbp - 0x1c8], r9
    *(uint64_t*)0x7fff001fec68 = v5364;

    // 0x1428dd242: and ebx, edx
    *(bytes<0>*)<sym> = t697;

    // 0x1428dd244: or eax, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x1428dd253: and edx, r15d
    *(bytes<0>*)<sym> = t699;

    // 0x1428dd26e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5472;

    // 0x1428dd290: and edx, 1
    *(bytes<0>*)<sym> = t700;

    // 0x1428dd296: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t701;
    *(uint8_t*)0x7fff001fec7e = t702;
    *(uint8_t*)0x7fff001fec7d = t703;
    *(uint8_t*)0x7fff001fec7c = t704;
    *(uint8_t*)0x7fff001fec7b = t705;
    *(uint8_t*)0x7fff001fec7a = t706;
    *(uint8_t*)0x7fff001fec79 = t707;
    *(uint64_t*)0x7fff001fec78 = v5514;

    // 0x1428dd2c4: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = t708;
    *(uint8_t*)0x7fff001feace = t709;
    *(uint8_t*)0x7fff001feacd = t710;
    *(uint8_t*)0x7fff001feacc = t711;
    *(uint8_t*)0x7fff001feacb = t712;
    *(uint8_t*)0x7fff001feaca = t713;
    *(uint8_t*)0x7fff001feac9 = t714;
    *(uint64_t*)0x7fff001feac8 = v5550;

    // 0x1428dd2d3: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = t715;
    *(uint8_t*)0x7fff001fead6 = t716;
    *(uint8_t*)0x7fff001fead5 = t717;
    *(uint8_t*)0x7fff001fead4 = t718;
    *(uint8_t*)0x7fff001fead3 = t719;
    *(uint8_t*)0x7fff001fead2 = t720;
    *(uint8_t*)0x7fff001fead1 = t721;
    *(uint64_t*)0x7fff001fead0 = v5565;

    // 0x1428dd2e1: lea eax, [r10 + 0x2bc]
    *(bytes<0>*)<sym> = t722;

    // 0x1428dd2ed: and eax, edx
    *(bytes<0>*)<sym> = t723;

    // 0x1428dd2f6: cmp eax, r11d
    *(bytes<0>*)<sym> = t724;

    // 0x1428dd300: mov r14d, r15d
    *(bytes<0>*)<sym> = t725;

    // 0x1428dd303: adc r14d, 0
    *(bytes<0>*)<sym> = t726;

    // 0x1428dd311: and ecx, edx
    *(bytes<0>*)<sym> = t727;

    // 0x1428dd31f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x1428dd325: mov eax, edi
    *(bytes<0>*)<sym> = t729;

    // 0x1428dd329: movzx eax, al
    *(bytes<0>*)<sym> = t730;
    *(bytes<0>*)<sym> = t731;

    // 0x1428dd355: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t732;
    *(uint8_t*)0x7fff001fed2e = t733;
    *(uint8_t*)0x7fff001fed2d = t734;
    *(uint8_t*)0x7fff001fed2c = t735;
    *(uint8_t*)0x7fff001fed2b = t736;
    *(uint8_t*)0x7fff001fed2a = t737;
    *(uint8_t*)0x7fff001fed29 = t738;
    *(uint64_t*)0x7fff001fed28 = v5709;

    // 0x1428dd35c: lea ecx, [r10 + 0xc]
    *(bytes<0>*)<sym> = t739;

    // 0x1428dd360: and ecx, r9d
    *(bytes<0>*)<sym> = t740;

    // 0x1428dd363: cmp ecx, r11d
    *(bytes<0>*)<sym> = t741;

    // 0x1428dd366: mov eax, r15d
    *(bytes<0>*)<sym> = t725;

    // 0x1428dd369: adc eax, 0
    *(bytes<0>*)<sym> = t742;

    // 0x1428dd375: and edx, r9d
    *(bytes<0>*)<sym> = t743;

    // 0x1428dd378: cmp edx, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x1428dd37a: mov ecx, edi
    *(bytes<0>*)<sym> = t729;

    // 0x1428dd37f: movzx ecx, cl
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x1428dd393: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v5831;

    // 0x1428dd397: lea ecx, [r10 + 0x10]
    *(bytes<0>*)<sym> = t754;

    // 0x1428dd39b: and ecx, r9d
    *(bytes<0>*)<sym> = t755;

    // 0x1428dd39e: cmp ecx, r11d
    *(bytes<0>*)<sym> = t756;

    // 0x1428dd3a1: mov r13d, r15d
    *(bytes<0>*)<sym> = t725;

    // 0x1428dd3a4: adc r13d, 0
    *(bytes<0>*)<sym> = t757;

    // 0x1428dd3b2: and edx, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x1428dd3b5: cmp edx, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x1428dd3b7: mov ecx, edi
    *(bytes<0>*)<sym> = t729;

    // 0x1428dd3bc: movzx ecx, cl
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x1428dd3cc: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t762;
    *(uint8_t*)0x7fff001fed7e = t763;
    *(uint8_t*)0x7fff001fed7d = t764;
    *(uint8_t*)0x7fff001fed7c = t765;
    *(uint8_t*)0x7fff001fed7b = t766;
    *(uint8_t*)0x7fff001fed7a = t767;
    *(uint8_t*)0x7fff001fed79 = t768;
    *(uint64_t*)0x7fff001fed78 = v5940;

    // 0x1428dd3e7: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t769;
    *(uint8_t*)0x7fff001fed36 = t770;
    *(uint8_t*)0x7fff001fed35 = t771;
    *(uint8_t*)0x7fff001fed34 = t772;
    *(uint8_t*)0x7fff001fed33 = t773;
    *(uint8_t*)0x7fff001fed32 = t774;
    *(uint8_t*)0x7fff001fed31 = t775;
    *(uint64_t*)0x7fff001fed30 = v5972;

    // 0x1428dd3fe: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t776;
    *(uint8_t*)0x7fff001fee0e = t777;
    *(uint8_t*)0x7fff001fee0d = t778;
    *(uint8_t*)0x7fff001fee0c = t779;
    *(uint8_t*)0x7fff001fee0b = t780;
    *(uint8_t*)0x7fff001fee0a = t781;
    *(uint8_t*)0x7fff001fee09 = t782;
    *(uint64_t*)0x7fff001fee08 = v6001;

    // 0x1428dd405: add ecx, 4
    *(bytes<0>*)<sym> = t783;

    // 0x1428dd408: and ecx, r9d
    *(bytes<0>*)<sym> = t784;

    // 0x1428dd40b: cmp ecx, r11d
    *(bytes<0>*)<sym> = t785;

    // 0x1428dd40e: adc r15d, 0
    *(bytes<0>*)<sym> = t786;

    // 0x1428dd41c: and edx, r9d
    *(bytes<0>*)<sym> = t787;

    // 0x1428dd41f: cmp edx, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x1428dd42b: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x2e;
    *(uint8_t*)0x7fff001febde = 0x23;
    *(uint8_t*)0x7fff001febdd = 0xf4;
    *(uint8_t*)0x7fff001febdc = 0x55;
    *(uint8_t*)0x7fff001febdb = 0xc3;
    *(uint8_t*)0x7fff001febda = 0xda;
    *(uint8_t*)0x7fff001febd9 = 0x6b;
    *(uint64_t*)0x7fff001febd8 = v6086;

    // 0x1428dd436: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t789;
    *(uint8_t*)0x7fff001fec86 = t790;
    *(uint8_t*)0x7fff001fec85 = t791;
    *(uint8_t*)0x7fff001fec84 = t792;
    *(uint8_t*)0x7fff001fec83 = t793;
    *(uint8_t*)0x7fff001fec82 = t794;
    *(uint8_t*)0x7fff001fec81 = t795;
    *(uint64_t*)0x7fff001fec80 = v6099;

    // 0x1428dd444: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x40;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x3d;
    *(uint64_t*)0x7fff001fec50 = v6112;

    // 0x1428dd452: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6125;

    // 0x1428dd460: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = t796;
    *(uint8_t*)0x7fff001febf6 = t797;
    *(uint8_t*)0x7fff001febf5 = t798;
    *(uint8_t*)0x7fff001febf4 = t799;
    *(uint8_t*)0x7fff001febf3 = t800;
    *(uint8_t*)0x7fff001febf2 = t801;
    *(uint8_t*)0x7fff001febf1 = t802;
    *(uint64_t*)0x7fff001febf0 = v6138;

    // 0x1428dd46e: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6151;

    // 0x1428dd47c: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t803;
    *(uint8_t*)0x7fff001fec4e = t804;
    *(uint8_t*)0x7fff001fec4d = t805;
    *(uint8_t*)0x7fff001fec4c = t806;
    *(uint8_t*)0x7fff001fec4b = t807;
    *(uint8_t*)0x7fff001fec4a = t808;
    *(uint8_t*)0x7fff001fec49 = t809;
    *(uint64_t*)0x7fff001fec48 = v6164;

    // 0x1428dd48a: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t810;
    *(uint8_t*)0x7fff001feade = t811;
    *(uint8_t*)0x7fff001feadd = t812;
    *(uint8_t*)0x7fff001feadc = t813;
    *(uint8_t*)0x7fff001feadb = t814;
    *(uint8_t*)0x7fff001feada = t815;
    *(uint8_t*)0x7fff001fead9 = t816;
    *(uint64_t*)0x7fff001fead8 = v6177;

    // 0x1428dd498: mov qword ptr [rbp - 0x238], rdx
    *(uint64_t*)0x7fff001febf8 = v6190;

    // 0x1428dd4a6: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x4e;
    *(uint8_t*)0x7fff001febe6 = 0x8e;
    *(uint8_t*)0x7fff001febe5 = 0xdc;
    *(uint8_t*)0x7fff001febe4 = 0x8a;
    *(uint8_t*)0x7fff001febe3 = 0x92;
    *(uint8_t*)0x7fff001febe2 = 0x36;
    *(uint8_t*)0x7fff001febe1 = 0x84;
    *(uint64_t*)0x7fff001febe0 = v6203;

    // 0x1428dd4b4: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x7e;
    *(uint8_t*)0x7fff001febd6 = 0x93;
    *(uint8_t*)0x7fff001febd5 = 0x2f;
    *(uint8_t*)0x7fff001febd4 = 0x5b;
    *(uint8_t*)0x7fff001febd3 = 0xee;
    *(uint8_t*)0x7fff001febd2 = 0x8a;
    *(uint8_t*)0x7fff001febd1 = 0x99;
    *(uint64_t*)0x7fff001febd0 = v6216;

    // 0x1428dd4c6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6233;

    // 0x1428dd4ce: movzx ecx, dil
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x1428dd4dc: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t819;
    *(uint8_t*)0x7fff001fedae = t820;
    *(uint8_t*)0x7fff001fedad = t821;
    *(uint8_t*)0x7fff001fedac = t822;
    *(uint8_t*)0x7fff001fedab = t823;
    *(uint8_t*)0x7fff001fedaa = t824;
    *(uint8_t*)0x7fff001feda9 = t825;
    *(uint64_t*)0x7fff001feda8 = v6272;

    // 0x1428dd504: mov qword ptr [rbp - 0x310], rdx
    *(uint64_t*)0x7fff001feb20 = v6303;

    // 0x1428dd515: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t826;
    *(uint8_t*)0x7fff001fedc6 = t827;
    *(uint8_t*)0x7fff001fedc5 = t828;
    *(uint8_t*)0x7fff001fedc4 = t829;
    *(uint8_t*)0x7fff001fedc3 = t830;
    *(uint8_t*)0x7fff001fedc2 = t831;
    *(uint8_t*)0x7fff001fedc1 = t832;
    *(uint64_t*)0x7fff001fedc0 = v6332;

    // 0x1428dd549: mov qword ptr [rbp - 0x300], rcx
    *(uint64_t*)0x7fff001feb30 = v6371;

    // 0x1428dd57d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1428dd592: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6419;

    // 0x1428dd59d: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd5a5: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6502;

    // 0x1428dd5c4: mov qword ptr [rbp - 0x2f8], r10
    *(uint64_t*)0x7fff001feb38 = v6560;

    // 0x1428dd5d5: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x8e;
    *(uint8_t*)0x7fff001feb46 = 0x49;
    *(uint8_t*)0x7fff001feb45 = 0xcf;
    *(uint8_t*)0x7fff001feb44 = 0x97;
    *(uint8_t*)0x7fff001feb43 = 0x76;
    *(uint8_t*)0x7fff001feb42 = 0xb7;
    *(uint8_t*)0x7fff001feb41 = 0x40;
    *(uint64_t*)0x7fff001feb40 = v6588;

    // 0x1428dd5eb: mov dword ptr [rbp - 0x218], ecx
    *(uint32_t*)0x7fff001fec18 = 0x50bfe817;

    // 0x1428dd600: cmp edx, 0xc
    *(bytes<0>*)<sym> = 0x968ac00;

    // 0x1428dd606: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6421;

    // 0x1428dd61e: cmp dword ptr [rbp - 0x20], esi
    *(bytes<0>*)<sym> = 0xc4a069ef;

    // 0x1428dd635: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6707;

    // 0x1428dd643: cmp eax, esi
    *(bytes<0>*)<sym> = 0x3b5f9611;

    // 0x1428dd65c: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x71;
    *(uint8_t*)0x7fff001feb0e = 0xb6;
    *(uint8_t*)0x7fff001feb0d = 0xb0;
    *(uint8_t*)0x7fff001feb0c = 0x67;
    *(uint8_t*)0x7fff001feb0b = 0x89;
    *(uint8_t*)0x7fff001feb0a = 0x68;
    *(uint8_t*)0x7fff001feb09 = 0xac;
    *(uint64_t*)0x7fff001feb08 = v6791;

    // 0x1428dd676: mov dword ptr [rbp - 0x21c], ecx
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1428dd67c: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v6542;

    // 0x1428dd695: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x8e;
    *(uint8_t*)0x7fff001feb16 = 0x49;
    *(uint8_t*)0x7fff001feb15 = 0xcf;
    *(uint8_t*)0x7fff001feb14 = 0x97;
    *(uint8_t*)0x7fff001feb13 = 0x76;
    *(uint8_t*)0x7fff001feb12 = 0xb7;
    *(uint8_t*)0x7fff001feb11 = 0x40;
    *(uint64_t*)0x7fff001feb10 = v6872;

    // 0x1428dd6a3: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6703;

    // 0x1428dd6af: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v6854;

    // 0x1428dd702: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd719: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd723: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd74a: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7a6: cmp word ptr [rbp - 0x78], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7b2: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7c6: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7d8: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7e1: cmp word ptr [rbp - 0x60], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd7ef: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd80f: cmp word ptr [rbp - 0xa0], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd830: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd862: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0xcec36f3a;

    // 0x1428dd879: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x968ac00;

    // 0x1428dd89c: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0xc4a069ef;

    // 0x1428dd8af: cmp edx, esi
    *(bytes<0>*)<sym> = 0x3b5f9611;

    // 0x1428dd8d2: mov qword ptr [rbp - 0x2e8], rdi
    *(uint64_t*)0x7fff001feb48 = v7738;

    // 0x1428dd8f9: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x52b571c;

    // 0x1428dd94e: mov qword ptr [rbp - 0x2e0], rcx
    *(uint64_t*)0x7fff001feb50 = v7909;

    // 0x1428dd970: mov qword ptr [rbp - 0x1a8], rsi
    *(uint64_t*)0x7fff001fec88 = v7875;

    // 0x1428dd9c8: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v8088;

    // 0x1428dd9d2: cmp di, ax
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1428dd9dc: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dd9fd: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x2647;

    // 0x1428dda1e: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dda55: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7877;

    // 0x1428dda84: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8394;

    // 0x1428ddaa2: cmp dword ptr [rbp - 0xa0], edi
    *(bytes<0>*)<sym> = 0x2000000;

    // 0x1428ddab2: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x2b8e0000;

    // 0x1428ddac9: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v8483;

    // 0x1428ddad9: cmp word ptr [rbp - 0x5c], di
    *(bytes<0>*)<sym> = 0xccd7;

    // 0x1428ddae3: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x3329;

    // 0x1428ddb14: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddb26: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddb49: cmp word ptr [rbp - 0x140], di
    *(bytes<0>*)<sym> = 0xf9fe;

    // 0x1428ddb67: cmp di, dx
    *(bytes<0>*)<sym> = 0xe3c1;

    // 0x1428ddb8b: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x943a2747;

    // 0x1428ddb9f: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x14;

    // 0x1428ddbb7: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddbd7: mov qword ptr [rbp - 0x2d8], rdx
    *(uint64_t*)0x7fff001feb58 = v8906;

    // 0x1428ddc15: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x8e;
    *(uint8_t*)0x7fff001feb66 = 0x49;
    *(uint8_t*)0x7fff001feb65 = 0xcf;
    *(uint8_t*)0x7fff001feb64 = 0x97;
    *(uint8_t*)0x7fff001feb63 = 0x76;
    *(uint8_t*)0x7fff001feb62 = 0xb7;
    *(uint8_t*)0x7fff001feb61 = 0x40;
    *(uint64_t*)0x7fff001feb60 = v8973;

    // 0x1428ddc22: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8928;

    // 0x1428ddc7c: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddc84: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddca4: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddcba: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd0f: cmp word ptr [rbp - 0xa0], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd1e: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd36: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd3c: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd4d: cmp word ptr [rbp - 0x150], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd5c: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd73: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddd7f: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dddc3: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x18;

    // 0x1428ddddb: cmp ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dde0c: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x71;
    *(uint8_t*)0x7fff001feaf6 = 0xb6;
    *(uint8_t*)0x7fff001feaf5 = 0xb0;
    *(uint8_t*)0x7fff001feaf4 = 0x67;
    *(uint8_t*)0x7fff001feaf3 = 0x89;
    *(uint8_t*)0x7fff001feaf2 = 0x68;
    *(uint8_t*)0x7fff001feaf1 = 0xac;
    *(uint64_t*)0x7fff001feaf0 = v9743;

    // 0x1428dde26: mov dword ptr [rbp - 0xc4], edx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1428dde31: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1428dde3d: mov dword ptr [rbp - 0xa0], edi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1428dde74: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v9713;

    // 0x1428dde92: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x8e;
    *(uint8_t*)0x7fff001feafe = 0x49;
    *(uint8_t*)0x7fff001feafd = 0xcf;
    *(uint8_t*)0x7fff001feafc = 0x97;
    *(uint8_t*)0x7fff001feafb = 0x76;
    *(uint8_t*)0x7fff001feafa = 0xb7;
    *(uint8_t*)0x7fff001feaf9 = 0x40;
    *(uint64_t*)0x7fff001feaf8 = v9925;

    // 0x1428ddeab: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v9863;

    // 0x1428ddf01: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddf0b: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddf2f: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x938;

    // 0x1428ddf47: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddf64: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x4b9;

    // 0x1428ddf82: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddf8c: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddfcf: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v10421;

    // 0x1428ddfe6: cmp dword ptr [rbp - 0x70], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddff3: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ddffc: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10501;

    // 0x1428de02c: cmp di, word ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de039: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de055: cmp word ptr [rbp - 0x140], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de073: cmp bx, di
    *(bytes<0>*)<sym> = 0x4b9;

    // 0x1428de08f: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x112e4938;

    // 0x1428de0a2: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x968ac00;

    // 0x1428de0c1: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0xc4a069ef;

    // 0x1428de0d4: cmp edi, edx
    *(bytes<0>*)<sym> = 0x3b5f9611;

    // 0x1428de0f7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x71;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0xb0;
    *(uint8_t*)0x7fff001fed4c = 0x67;
    *(uint64_t*)0x7fff001fed48 = v10908;

    // 0x1428de10d: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x8e;
    *(uint8_t*)0x7fff001feb6e = 0x49;
    *(uint8_t*)0x7fff001feb6d = 0xcf;
    *(uint8_t*)0x7fff001feb6c = 0x97;
    *(uint8_t*)0x7fff001feb6b = 0x76;
    *(uint8_t*)0x7fff001feb6a = 0xb7;
    *(uint8_t*)0x7fff001feb69 = 0x40;
    *(uint64_t*)0x7fff001feb68 = v10936;

    // 0x1428de135: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x29;
    *(uint8_t*)0x7fff001feb76 = 0x80;
    *(uint8_t*)0x7fff001feb75 = 0xd2;
    *(uint8_t*)0x7fff001feb74 = 0x77;
    *(uint8_t*)0x7fff001feb73 = 0xf4;
    *(uint8_t*)0x7fff001feb72 = 0x5e;
    *(uint8_t*)0x7fff001feb71 = 0x58;
    *(uint64_t*)0x7fff001feb70 = v10964;

    // 0x1428de173: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x96;
    *(uint8_t*)0x7fff001feaee = 0x8c;
    *(uint8_t*)0x7fff001feaed = 0xd;
    *(uint8_t*)0x7fff001feaec = 0x82;
    *(uint8_t*)0x7fff001feaeb = 0x3f;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0x36;
    *(uint64_t*)0x7fff001feae8 = v11034;

    // 0x1428de1dd: mov qword ptr [rbp - 0x318], r8
    *(uint8_t*)0x7fff001feb1f = t833;
    *(uint8_t*)0x7fff001feb1e = t834;
    *(uint8_t*)0x7fff001feb1d = t835;
    *(uint8_t*)0x7fff001feb1c = t836;
    *(uint8_t*)0x7fff001feb1b = t837;
    *(uint8_t*)0x7fff001feb1a = t838;
    *(uint8_t*)0x7fff001feb19 = t839;
    *(uint64_t*)0x7fff001feb18 = v11140;

    // 0x1428de1eb: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v11082;

    // 0x1428de25f: mov qword ptr [rbp - 0x308], r8
    *(uint64_t*)0x7fff001feb28 = v11282;

    // 0x1428de2ce: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = t840;
    *(uint8_t*)0x7fff001feb06 = t841;
    *(uint8_t*)0x7fff001feb05 = t842;
    *(uint8_t*)0x7fff001feb04 = t843;
    *(uint8_t*)0x7fff001feb03 = t844;
    *(uint8_t*)0x7fff001feb02 = t845;
    *(uint8_t*)0x7fff001feb01 = t846;
    *(uint64_t*)0x7fff001feb00 = v11397;

    // 0x1428de33a: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v11519;

    // 0x1428de395: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v11601;

    // 0x1428de3a2: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11628;

    // 0x1428de404: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x5c;
    *(uint8_t*)0x7fff001fedb6 = 0x38;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xc9;
    *(uint64_t*)0x7fff001fedb0 = v11749;

    // 0x1428de471: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = t847;
    *(uint8_t*)0x7fff001feb8e = t848;
    *(uint8_t*)0x7fff001feb8d = t849;
    *(uint8_t*)0x7fff001feb8c = t850;
    *(uint8_t*)0x7fff001feb8b = t851;
    *(uint8_t*)0x7fff001feb8a = t852;
    *(uint8_t*)0x7fff001feb89 = t853;
    *(uint64_t*)0x7fff001feb88 = v11858;

    // 0x1428de495: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t854;
    *(uint8_t*)0x7fff001fecae = t855;
    *(uint8_t*)0x7fff001fecad = t856;
    *(uint8_t*)0x7fff001fecac = t857;
    *(uint8_t*)0x7fff001fecab = t858;
    *(uint8_t*)0x7fff001fecaa = t859;
    *(uint8_t*)0x7fff001feca9 = t860;
    *(uint64_t*)0x7fff001feca8 = v11890;

    // 0x1428de4c3: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x7f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xf0;
    *(uint64_t*)0x7fff001feb90 = v11921;

    // 0x1428de4d9: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11947;

    // 0x1428de4f9: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x2f;
    *(uint8_t*)0x7fff001fec76 = 0x30;
    *(uint8_t*)0x7fff001fec75 = 0xe5;
    *(uint8_t*)0x7fff001fec74 = 0xe8;
    *(uint8_t*)0x7fff001fec73 = 0x4d;
    *(uint8_t*)0x7fff001fec72 = 0xb4;
    *(uint8_t*)0x7fff001fec71 = 0xdf;
    *(uint64_t*)0x7fff001fec70 = v11981;

    // 0x1428de51e: mov dword ptr [rbp - 0x48], r9d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1428de56c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12132;

    // 0x1428de586: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v12191;

    // 0x1428de5a1: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1428de5b7: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12268;

    // 0x1428de5d3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12321;

    // 0x1428de5e3: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1428de5ec: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1428de640: mov qword ptr [rbp - 0x290], r12
    *(uint8_t*)0x7fff001feba7 = 0x59;
    *(uint8_t*)0x7fff001feba6 = 0x5;
    *(uint8_t*)0x7fff001feba5 = 0x41;
    *(uint8_t*)0x7fff001feba4 = 0x31;
    *(uint8_t*)0x7fff001feba3 = 0x11;
    *(uint8_t*)0x7fff001feba2 = 0x91;
    *(uint8_t*)0x7fff001feba1 = 0x52;
    *(uint64_t*)0x7fff001feba0 = v12509;

    // 0x1428de652: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t861;
    *(uint8_t*)0x7fff001fecae = t862;
    *(uint8_t*)0x7fff001fecad = t863;
    *(uint8_t*)0x7fff001fecac = t864;
    *(uint8_t*)0x7fff001fecab = t865;
    *(uint8_t*)0x7fff001fecaa = t866;
    *(uint8_t*)0x7fff001feca9 = t867;
    *(uint64_t*)0x7fff001feca8 = v12532;

    // 0x1428de659: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v12002;

    // 0x1428de66b: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12564;

    // 0x1428de67d: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v12579;

    // 0x1428de6a4: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v12616;

    // 0x1428de6b9: mov qword ptr [rbp - 0x288], r14
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12647;

    // 0x1428de6c9: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v12678;

    // 0x1428de6e1: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1428de70a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12757;

    // 0x1428de71b: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12789;

    // 0x1428de722: and dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x2cca4100;

    // 0x1428de73d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v12837;

    // 0x1428de74e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v12869;

    // 0x1428de752: and dword ptr [rbp - 0xd8], edx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1428de760: mov dword ptr [rbp - 0x148], ecx
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1428de769: mov dword ptr [rbp - 0x54], r11d
    *(uint32_t*)0x7fff001feddc = 0x2cca4100;

    // 0x1428de776: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v12941;

    // 0x1428de780: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x2cca4100;

    // 0x1428de786: mov dword ptr [rbp - 0x200], esi
    *(uint8_t*)0x7fff001fec33 = 0x55;
    *(uint8_t*)0x7fff001fec32 = 0x8d;
    *(uint8_t*)0x7fff001fec31 = 0xfc;
    *(uint8_t*)0x7fff001fec30 = 0x23;
    *(uint32_t*)0x7fff001fec30 = 0x558dfc23;

    // 0x1428de798: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12998;

    // 0x1428de7b7: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v13038;

    // 0x1428de7ca: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v13067;

    // 0x1428de7d9: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v13094;

    // 0x1428de7e6: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v13112;

    // 0x1428de7f0: cmp dword ptr [rbp - 0x1b0], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de7fe: mov dword ptr [rbp - 0x1fc], r9d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1428de80c: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de823: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de84a: mov dword ptr [rbp - 0x208], r14d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x1428de854: cmp dword ptr [rbp - 0x14], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de85c: mov dword ptr [rbp - 0x14], r12d
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1428de860: mov qword ptr [rbp - 0x1a8], r15
    *(uint64_t*)0x7fff001fec88 = v13058;

    // 0x1428de88e: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de8a1: mov qword ptr [rbp - 0x228], rdi
    *(uint64_t*)0x7fff001fec08 = v13407;

    // 0x1428de8be: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de8c5: mov dword ptr [rbp - 0x78], edi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1428de8ca: cmp r9d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de907: mov dword ptr [rbp - 0x214], eax
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1428de916: cmp r11d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de920: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1428de925: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de92b: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1428de969: mov qword ptr [rbp - 0x268], r15
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13387;

    // 0x1428de973: mov qword ptr [rbp - 0x270], r14
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13537;

    // 0x1428de98a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13763;

    // 0x1428de990: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1428de99b: cmp edx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de9a4: mov dword ptr [rbp - 0x94], eax
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1428de9ac: cmp edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428de9b5: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v13836;

    // 0x1428de9c6: mov dword ptr [rbp - 0x1d8], eax
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1428de9fa: mov dword ptr [rbp - 0xd0], r10d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1428dea1d: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14011;

    // 0x1428dea29: cmp dword ptr [rbp - 0x140], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dea77: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1428dea92: cmp dword ptr [rbp - 0x58], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428deaf1: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x51840200;

    // 0x1428deb08: mov qword ptr [r11 + rbx], r9
    *(uint64_t*)0x7fff001fecc0 = v14339;

    // 0x1428deb39: cmp ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428deb5d: cmp eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x28c3bb23;

    // 0x1428deb7d: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v14525;

    // 0x1428debb6: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v14569;

    // 0x1428dec73: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v14782;

    // 0x1428dec80: mov dword ptr [rbp - 0x64], edi
    *(uint32_t*)0x7fff001fedcc = 0x28c3bb23;

    // 0x1428dec92: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x6cca4100;

    // 0x1428deca1: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x2000000;

    // 0x1428deca7: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x2b8e0000;

    // 0x1428decac: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1fcab07a;

    // 0x1428ded1a: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v15044;

    // 0x1428ded37: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ded56: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428ded8a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15160;

    // 0x1428dee00: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x409fa23;

    // 0x1428dee10: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15432;

    // 0x1428dee28: cmp dword ptr [rbp - 0x148], eax
    *(bytes<0>*)<sym> = 0xd73c44dd;

    // 0x1428dee35: cmp dword ptr [rbp - 0x158], r15d
    *(bytes<0>*)<sym> = 0xd73c44dd;

    // 0x1428dee42: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428dee6a: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xae7bfe00;

    // 0x1428deed9: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428deee6: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428defad: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v16049;

    // 0x1428defdb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t868;
    *(uint8_t*)0x7fff001fee16 = t869;
    *(uint8_t*)0x7fff001fee15 = t870;
    *(uint8_t*)0x7fff001fee14 = t871;
    *(uint8_t*)0x7fff001fee13 = t872;
    *(uint8_t*)0x7fff001fee12 = t873;
    *(uint8_t*)0x7fff001fee11 = t874;
    *(uint64_t*)0x7fff001fee10 = v16084;

    // 0x1428defff: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v16109;

    // 0x1428df03f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t875;
    *(uint8_t*)0x7fff001fee2e = t876;
    *(uint8_t*)0x7fff001fee2d = t877;
    *(uint8_t*)0x7fff001fee2c = t878;
    *(uint8_t*)0x7fff001fee2b = t879;
    *(uint8_t*)0x7fff001fee2a = t880;
    *(uint8_t*)0x7fff001fee29 = t881;
    *(uint64_t*)0x7fff001fee28 = v16150;

    // 0x1428df065: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16179;

    // 0x1428df0b4: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v16289;

    // 0x1428df0c0: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v16307;

    // 0x1428df0cd: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v16330;

    // 0x1428df0dc: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v16349;

    // 0x1428df102: cmp dword ptr [rbp - 0x1b0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df10e: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df163: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df16b: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df18a: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1428df191: mov dword ptr [rbp - 0xb8], r11d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1428df19b: cmp dword ptr [rbp - 0x1a8], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df1c2: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xd7f23542;

    // 0x1428df1d6: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df1f8: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x280dcabe;

    // 0x1428df209: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df226: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xd7f23542;

    // 0x1428df247: cmp dword ptr [rbp - 0xb8], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df265: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x280dcabe;

    // 0x1428df338: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t882;
    *(uint8_t*)0x7fff001fee0e = t883;
    *(uint8_t*)0x7fff001fee0d = t884;
    *(uint8_t*)0x7fff001fee0c = t885;
    *(uint8_t*)0x7fff001fee0b = t886;
    *(uint8_t*)0x7fff001fee0a = t887;
    *(uint8_t*)0x7fff001fee09 = t888;
    *(uint64_t*)0x7fff001fee08 = v17167;

    // 0x1428df351: mov esi, r10d
    *(bytes<0>*)<sym> = t889;

    // 0x1428df359: and esi, edi
    *(bytes<0>*)<sym> = t890;

    // 0x1428df35b: shl esi, 3
    *(bytes<0>*)<sym> = t891;

    // 0x1428df35e: mov eax, r10d
    *(bytes<0>*)<sym> = t889;

    // 0x1428df361: and eax, 0x7ff8000
    *(bytes<0>*)<sym> = t892;

    // 0x1428df366: lea eax, [rsi + rax*8]
    *(bytes<0>*)<sym> = t893;

    // 0x1428df370: and edi, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x1428df372: shl edi, 3
    *(bytes<0>*)<sym> = t895;

    // 0x1428df375: mov edx, ecx
    *(bytes<0>*)<sym> = t896;

    // 0x1428df377: and edx, 0x7ff8000
    *(bytes<0>*)<sym> = t897;

    // 0x1428df37d: lea edx, [rdi + rdx*8]
    *(bytes<0>*)<sym> = t898;

    // 0x1428df383: mov edi, r10d
    *(bytes<0>*)<sym> = t889;

    // 0x1428df386: shr edi, 0x1b
    *(bytes<0>*)<sym> = t899;

    // 0x1428df389: and edi, 7
    *(bytes<0>*)<sym> = t900;

    // 0x1428df38c: or edi, edx
    *(bytes<0>*)<sym> = t901;

    // 0x1428df38e: cmp eax, esi
    *(bytes<0>*)<sym> = t902;

    // 0x1428df390: adc edi, 0
    *(bytes<0>*)<sym> = t903;

    // 0x1428df398: and ebx, edi
    *(bytes<0>*)<sym> = t904;

    // 0x1428df3a5: shr ecx, 0x1b
    *(bytes<0>*)<sym> = t905;

    // 0x1428df3a8: and ecx, 7
    *(bytes<0>*)<sym> = t906;

    // 0x1428df3ad: cmp r9d, edx
    *(bytes<0>*)<sym> = t907;

    // 0x1428df3b4: lea ecx, [rcx + r10*8]
    *(bytes<0>*)<sym> = t908;

    // 0x1428df3b8: add esi, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x1428df3bc: cmp edx, ebx
    *(bytes<0>*)<sym> = t910;

    // 0x1428df3c1: add ecx, esi
    *(bytes<0>*)<sym> = t911;

    // 0x1428df423: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v17512;

    // 0x1428df451: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t912;
    *(uint8_t*)0x7fff001fee2e = t913;
    *(uint8_t*)0x7fff001fee2d = t914;
    *(uint8_t*)0x7fff001fee2c = t915;
    *(uint8_t*)0x7fff001fee2b = t916;
    *(uint8_t*)0x7fff001fee2a = t917;
    *(uint8_t*)0x7fff001fee29 = t918;
    *(uint64_t*)0x7fff001fee28 = v17547;

    // 0x1428df466: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t919;
    *(uint8_t*)0x7fff001fec4e = t920;
    *(uint8_t*)0x7fff001fec4d = t921;
    *(uint8_t*)0x7fff001fec4c = t922;
    *(uint8_t*)0x7fff001fec4b = t923;
    *(uint8_t*)0x7fff001fec4a = t924;
    *(uint8_t*)0x7fff001fec49 = t925;
    *(uint64_t*)0x7fff001fec48 = v17566;

    // 0x1428df486: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17601;

    // 0x1428df506: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v17746;

    // 0x1428df510: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v17761;

    // 0x1428df51d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v17683;

    // 0x1428df544: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1428df54f: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df557: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df584: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1428df590: cmp dword ptr [rbp - 0xa8], r9d
    *(bytes<0>*)<sym> = 0xeed1b6c8;

    // 0x1428df59d: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df5c4: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1428df5cd: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1428df5dc: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df608: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v18155;

    // 0x1428df61c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xd7f23542;

    // 0x1428df629: cmp dword ptr [rbp - 0x190], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df649: mov qword ptr [r8 + rdi], r10
    *(uint64_t*)0x7fff001fecc0 = v18225;

    // 0x1428df665: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xd7f23542;

    // 0x1428df679: cmp dword ptr [rbp - 0x38], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df68d: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0xd7f23542;

    // 0x1428df69a: cmp dword ptr [rbp - 0x30], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428df6ae: cmp esi, edi
    *(bytes<0>*)<sym> = 0x280dcabe;

    // 0x1428df6be: mov qword ptr [rdi], rsi
    *(uint64_t*)0x7fff001fee40 = v18397;

    // 0x1428df6c8: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v18410;

    // 0x1428df6d3: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t926;
    *(uint8_t*)0x7fff001fee76 = t927;
    *(uint8_t*)0x7fff001fee75 = t928;
    *(uint8_t*)0x7fff001fee74 = t929;
    *(uint8_t*)0x7fff001fee73 = t930;
    *(uint8_t*)0x7fff001fee72 = t931;
    *(uint8_t*)0x7fff001fee71 = t932;
    *(uint64_t*)0x7fff001fee70 = v18423;

    // 0x1428df6de: mov qword ptr [rdi + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t933;
    *(uint8_t*)0x7fff001fee8e = t934;
    *(uint8_t*)0x7fff001fee8d = t935;
    *(uint8_t*)0x7fff001fee8c = t936;
    *(uint8_t*)0x7fff001fee8b = t937;
    *(uint8_t*)0x7fff001fee8a = t938;
    *(uint8_t*)0x7fff001fee89 = t939;
    *(uint64_t*)0x7fff001fee88 = v18436;

    // 0x1428df6e9: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t940;
    *(uint8_t*)0x7fff001fee96 = t941;
    *(uint8_t*)0x7fff001fee95 = t942;
    *(uint8_t*)0x7fff001fee94 = t943;
    *(uint8_t*)0x7fff001fee93 = t944;
    *(uint8_t*)0x7fff001fee92 = t945;
    *(uint8_t*)0x7fff001fee91 = t946;
    *(uint64_t*)0x7fff001fee90 = v18449;

    // 0x1428df6f4: mov qword ptr [rdi + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v18462;

    // 0x1428df702: mov qword ptr [rdi + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t947;
    *(uint8_t*)0x7fff001fef2e = t948;
    *(uint8_t*)0x7fff001fef2d = t949;
    *(uint8_t*)0x7fff001fef2c = t950;
    *(uint8_t*)0x7fff001fef2b = t951;
    *(uint8_t*)0x7fff001fef2a = t952;
    *(uint8_t*)0x7fff001fef29 = t953;
    *(uint64_t*)0x7fff001fef28 = v18475;

    // 0x1428df710: mov qword ptr [rdi + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18488;

    // 0x1428df71b: mov qword ptr [rdi + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t954;
    *(uint8_t*)0x7fff001fef3e = t955;
    *(uint8_t*)0x7fff001fef3d = t956;
    *(uint8_t*)0x7fff001fef3c = t957;
    *(uint8_t*)0x7fff001fef3b = t958;
    *(uint8_t*)0x7fff001fef3a = t959;
    *(uint8_t*)0x7fff001fef39 = t960;
    *(uint64_t*)0x7fff001fef38 = v18501;

    // 0x1428df726: mov qword ptr [rdi + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t961;
    *(uint8_t*)0x7fff001fef46 = t962;
    *(uint8_t*)0x7fff001fef45 = t963;
    *(uint8_t*)0x7fff001fef44 = t964;
    *(uint8_t*)0x7fff001fef43 = t965;
    *(uint8_t*)0x7fff001fef42 = t966;
    *(uint8_t*)0x7fff001fef41 = t967;
    *(uint64_t*)0x7fff001fef40 = v18514;

    // 0x1428df734: mov qword ptr [rdi + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18527;

    // 0x1428df73f: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t968;
    *(uint8_t*)0x7fff001fef66 = t969;
    *(uint8_t*)0x7fff001fef65 = t970;
    *(uint8_t*)0x7fff001fef64 = t971;
    *(uint8_t*)0x7fff001fef63 = t972;
    *(uint8_t*)0x7fff001fef62 = t973;
    *(uint8_t*)0x7fff001fef61 = t974;
    *(uint64_t*)0x7fff001fef60 = v18540;

    // 0x1428df7bd: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x60;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x4;
    *(uint64_t*)0x7fff001fef90 = v18688;

    // 0x1428df909: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19082;

    // 0x1428dfa28: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19422;

    // 0x1428dfaa0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v19565;

    // 0x1428dfaec: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v19628;

    // 0x1428dfb43: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v19723;

    // 0x1403fa04b: lock cmpxchg16b xmmword ptr [rsi]
    *(bytes<0>*)<sym> = 0x0;
    *(uint8_t*)0x140337c4f = 0x0;
    *(uint8_t*)0x140337c4e = 0x0;
    *(uint8_t*)0x140337c4d = 0x0;
    *(uint8_t*)0x140337c4c = 0x0;
    *(uint8_t*)0x140337c4b = 0x0;
    *(uint8_t*)0x140337c4a = 0x0;
    *(uint8_t*)0x140337c49 = 0x0;
    *(uint8_t*)0x140337c48 = 0x0;
    *(uint8_t*)0x140337c47 = 0x0;
    *(uint8_t*)0x140337c46 = 0x0;
    *(uint8_t*)0x140337c45 = 0x60;
    *(uint8_t*)0x140337c44 = 0x0;
    *(uint8_t*)0x140337c43 = 0x0;
    *(uint8_t*)0x140337c42 = 0x0;
    *(uint8_t*)0x140337c41 = 0x4;
    *(uint128_t*)0x140337c40 = 0x600000000400;

    // 0x1403fa050: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v19988;

    // 0x1403fa058: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v19987;

    // 0x1403fa062: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v20025;

    // 0x14016d0d8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9e;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0x88;
    *(uint8_t*)0x7fff001fee43 = 0x16;
    *(uint8_t*)0x7fff001fee42 = 0xe4;
    *(uint8_t*)0x7fff001fee41 = 0x30;
    *(uint64_t*)0x7fff001fee40 = v20045;

    // 0x14016d0e9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x79;
    *(uint8_t*)0x7fff001feff6 = 0x91;
    *(uint8_t*)0x7fff001feff5 = 0x32;
    *(uint8_t*)0x7fff001feff4 = 0x77;
    *(uint8_t*)0x7fff001feff3 = 0x75;
    *(uint8_t*)0x7fff001feff2 = 0x16;
    *(uint8_t*)0x7fff001feff1 = 0x3c;
    *(uint64_t*)0x7fff001feff0 = v20066;

    // 0x142c0ce97: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3b;
    *(uint8_t*)0x7fff001fee31 = 0x90;
    *(uint64_t*)0x7fff001fee30 = v19956;

    // 0x142c0cebe: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc5bb43013f7691e4;

    // 0x142c0cec9: mov eax, r13d
    *(bytes<0>*)<sym> = t975;

    // 0x142c0cecc: and eax, esi
    *(bytes<0>*)<sym> = t976;

    // 0x142c0cece: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = t977;
    *(uint8_t*)0x7fff001fed52 = t978;
    *(uint8_t*)0x7fff001fed51 = t979;
    *(uint32_t*)0x7fff001fed50 = v20155;

    // 0x142c0ced9: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t980;

    // 0x142c0cedd: and eax, esi
    *(bytes<0>*)<sym> = t981;

    // 0x142c0cee6: mov edi, edx
    *(bytes<0>*)<sym> = t982;

    // 0x142c0cee8: and edi, esi
    *(bytes<0>*)<sym> = t983;

    // 0x142c0ceea: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = t984;
    *(uint8_t*)0x7fff001fee2e = t985;
    *(uint8_t*)0x7fff001fee2d = t986;
    *(uint8_t*)0x7fff001fee2c = t987;
    *(uint32_t*)0x7fff001fee2c = v20195;

    // 0x142c0cef0: cmp eax, ecx
    *(bytes<0>*)<sym> = t988;

    // 0x142c0cef6: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t989;

    // 0x142c0cf0b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t990;
    *(uint8_t*)0x7fff001fee1e = t991;
    *(uint8_t*)0x7fff001fee1d = t992;
    *(uint8_t*)0x7fff001fee1c = t993;
    *(uint8_t*)0x7fff001fee1b = t994;
    *(uint8_t*)0x7fff001fee1a = t995;
    *(uint8_t*)0x7fff001fee19 = t996;
    *(uint64_t*)0x7fff001fee18 = v20248;

    // 0x142c0cf12: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t997;

    // 0x142c0cf1c: and r9d, r8d
    *(bytes<0>*)<sym> = t998;

    // 0x142c0cf1f: add r9d, esi
    *(bytes<0>*)<sym> = t999;

    // 0x142c0cf44: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v20333;

    // 0x142c0cf55: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1551194f719a7ccd;

    // 0x142c0cf5b: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x79;
    *(uint8_t*)0x7fff001fecd6 = 0x91;
    *(uint8_t*)0x7fff001fecd5 = 0x32;
    *(uint8_t*)0x7fff001fecd4 = 0x77;
    *(uint8_t*)0x7fff001fecd3 = 0x75;
    *(uint8_t*)0x7fff001fecd2 = 0x16;
    *(uint8_t*)0x7fff001fecd1 = 0x3c;
    *(uint64_t*)0x7fff001fecd0 = v20129;

    // 0x142c0cf66: mov qword ptr [rbp - 0x300], r15
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v20378;

    // 0x142c0cf75: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v20391;

    // 0x142c0d002: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20465;

    // 0x142c0d02b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8d;
    *(uint8_t*)0x7fff001fedee = 0xc7;
    *(uint8_t*)0x7fff001feded = 0x73;
    *(uint8_t*)0x7fff001fedec = 0xbc;
    *(uint8_t*)0x7fff001fedeb = 0x56;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0x22;
    *(uint64_t*)0x7fff001fede8 = v20457;

    // 0x142c0d083: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v20693;

    // 0x142c0d090: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x142c0d144: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t1000;
    *(uint8_t*)0x7fff001fecae = t1001;
    *(uint8_t*)0x7fff001fecad = t1002;
    *(uint8_t*)0x7fff001fecac = t1003;
    *(uint8_t*)0x7fff001fecab = t1004;
    *(uint8_t*)0x7fff001fecaa = t1005;
    *(uint8_t*)0x7fff001feca9 = t1006;
    *(uint64_t*)0x7fff001feca8 = v20840;

    // 0x142c0d19a: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v21023;

    // 0x142c0d1ae: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21052;

    // 0x142c0d1bb: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v21072;

    // 0x142c0d1d2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21110;

    // 0x142c0d1df: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21130;

    // 0x142c0d207: mov qword ptr [rbp - 0x308], r8
    *(uint8_t*)0x7fff001feb2f = t1007;
    *(uint8_t*)0x7fff001feb2e = t1008;
    *(uint8_t*)0x7fff001feb2d = t1009;
    *(uint8_t*)0x7fff001feb2c = t1010;
    *(uint8_t*)0x7fff001feb2b = t1011;
    *(uint8_t*)0x7fff001feb2a = t1012;
    *(uint8_t*)0x7fff001feb29 = t1013;
    *(uint64_t*)0x7fff001feb28 = v21164;

    // 0x142c0d214: lea ecx, [r8 + r13]
    *(bytes<0>*)<sym> = t1014;

    // 0x142c0d21d: and ecx, eax
    *(bytes<0>*)<sym> = t1015;

    // 0x142c0d222: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1016;

    // 0x142c0d229: lea r8d, [r9 + rdx]
    *(bytes<0>*)<sym> = t1017;

    // 0x142c0d23a: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t1018;

    // 0x142c0d245: and r10d, r9d
    *(bytes<0>*)<sym> = t1019;

    // 0x142c0d24c: add r10d, r14d
    *(bytes<0>*)<sym> = t1020;

    // 0x142c0d271: lea r8d, [r13 + 0xc]
    *(bytes<0>*)<sym> = t1021;

    // 0x142c0d275: and r8d, eax
    *(bytes<0>*)<sym> = t1022;

    // 0x142c0d27e: cmp r8d, esi
    *(bytes<0>*)<sym> = t1023;

    // 0x142c0d281: mov r9d, edx
    *(bytes<0>*)<sym> = t982;

    // 0x142c0d284: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t1024;
    *(uint8_t*)0x7fff001fee0e = t1025;
    *(uint8_t*)0x7fff001fee0d = t1026;
    *(uint8_t*)0x7fff001fee0c = t1027;
    *(uint8_t*)0x7fff001fee0b = t1028;
    *(uint8_t*)0x7fff001fee0a = t1029;
    *(uint8_t*)0x7fff001fee09 = t1030;
    *(uint64_t*)0x7fff001fee08 = v20185;

    // 0x142c0d288: adc r9d, 0
    *(bytes<0>*)<sym> = t1031;

    // 0x142c0d296: and r10d, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x142c0d29c: cmp r10d, edi
    *(bytes<0>*)<sym> = t1033;

    // 0x142c0d29f: mov r9d, r14d
    *(bytes<0>*)<sym> = t1034;

    // 0x142c0d2a7: movzx r9d, r9w
    *(bytes<0>*)<sym> = t1035;
    *(bytes<0>*)<sym> = t1036;

    // 0x142c0d2bc: lea r9d, [r13 + 0x10]
    *(bytes<0>*)<sym> = t1037;

    // 0x142c0d2c0: and r9d, eax
    *(bytes<0>*)<sym> = t1038;

    // 0x142c0d2c3: cmp r9d, esi
    *(bytes<0>*)<sym> = t1039;

    // 0x142c0d2c6: mov esi, edx
    *(bytes<0>*)<sym> = t982;

    // 0x142c0d2c8: adc esi, 0
    *(bytes<0>*)<sym> = t1040;

    // 0x142c0d2d5: and r10d, eax
    *(bytes<0>*)<sym> = t1041;

    // 0x142c0d2d8: cmp r10d, edi
    *(bytes<0>*)<sym> = t1042;

    // 0x142c0d2db: mov esi, r14d
    *(bytes<0>*)<sym> = t1034;

    // 0x142c0d2e2: movzx esi, si
    *(bytes<0>*)<sym> = t1043;
    *(bytes<0>*)<sym> = t1044;

    // 0x142c0d2f5: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20148;

    // 0x142c0d300: mov qword ptr [rbp - 0x218], r13
    *(uint8_t*)0x7fff001fec1f = t1045;
    *(uint8_t*)0x7fff001fec1e = t1046;
    *(uint8_t*)0x7fff001fec1d = t1047;
    *(uint8_t*)0x7fff001fec1c = t1048;
    *(uint8_t*)0x7fff001fec1b = t1049;
    *(uint8_t*)0x7fff001fec1a = t1050;
    *(uint8_t*)0x7fff001fec19 = t1051;
    *(uint64_t*)0x7fff001fec18 = v20127;

    // 0x142c0d31a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t1052;
    *(uint8_t*)0x7fff001fecee = t1053;
    *(uint8_t*)0x7fff001feced = t1054;
    *(uint8_t*)0x7fff001fecec = t1055;
    *(uint8_t*)0x7fff001feceb = t1056;
    *(uint8_t*)0x7fff001fecea = t1057;
    *(uint8_t*)0x7fff001fece9 = t1058;
    *(uint64_t*)0x7fff001fece8 = v21584;

    // 0x142c0d325: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t1059;
    *(uint8_t*)0x7fff001fed56 = t1060;
    *(uint8_t*)0x7fff001fed55 = t1061;
    *(uint8_t*)0x7fff001fed54 = t1062;
    *(uint8_t*)0x7fff001fed53 = t1063;
    *(uint8_t*)0x7fff001fed52 = t1064;
    *(uint8_t*)0x7fff001fed51 = t1065;
    *(uint64_t*)0x7fff001fed50 = v21580;

    // 0x142c0d339: cmp r10, 0x1c
    *(bytes<0>*)<sym> = t1066;

    // 0x142c0d33d: mov r11d, eax
    *(bytes<0>*)<sym> = t1067;

    // 0x142c0d340: adc r11d, 0
    *(bytes<0>*)<sym> = t1068;

    // 0x142c0d35e: cmp rax, r10
    *(bytes<0>*)<sym> = 0x1551194f719a7cce;

    // 0x142c0d365: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21677;

    // 0x142c0d373: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t1069;
    *(uint8_t*)0x7fff001fedde = t1070;
    *(uint8_t*)0x7fff001feddd = t1071;
    *(uint8_t*)0x7fff001feddc = t1072;
    *(uint8_t*)0x7fff001feddb = t1073;
    *(uint8_t*)0x7fff001fedda = t1074;
    *(uint8_t*)0x7fff001fedd9 = t1075;
    *(uint64_t*)0x7fff001fedd8 = v21702;

    // 0x142c0d377: lea r10d, [r13 + 4]
    *(bytes<0>*)<sym> = t1076;

    // 0x142c0d380: and r10d, edx
    *(bytes<0>*)<sym> = t1077;

    // 0x142c0d385: cmp r10d, 4
    *(bytes<0>*)<sym> = t1078;

    // 0x142c0d390: add edx, ebx
    *(bytes<0>*)<sym> = t1079;

    // 0x142c0d39f: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t1080;

    // 0x142c0d3a9: and r11d, ebx
    *(bytes<0>*)<sym> = t1081;

    // 0x142c0d3ac: add r11d, r14d
    *(bytes<0>*)<sym> = t1082;

    // 0x142c0d3e4: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x9e;
    *(uint8_t*)0x7fff001febfe = 0x4e;
    *(uint8_t*)0x7fff001febfd = 0xa4;
    *(uint8_t*)0x7fff001febfc = 0x88;
    *(uint8_t*)0x7fff001febfb = 0x16;
    *(uint8_t*)0x7fff001febfa = 0xe4;
    *(uint8_t*)0x7fff001febf9 = 0x30;
    *(uint64_t*)0x7fff001febf8 = v21855;

    // 0x142c0d3f0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21868;

    // 0x142c0d3fc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1083;
    *(uint8_t*)0x7fff001fee16 = t1084;
    *(uint8_t*)0x7fff001fee15 = t1085;
    *(uint8_t*)0x7fff001fee14 = t1086;
    *(uint8_t*)0x7fff001fee13 = t1087;
    *(uint8_t*)0x7fff001fee12 = t1088;
    *(uint8_t*)0x7fff001fee11 = t1089;
    *(uint64_t*)0x7fff001fee10 = v21881;

    // 0x142c0d408: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v21894;

    // 0x142c0d414: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x1;
    *(uint8_t*)0x7fff001fec03 = 0x40;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x3d;
    *(uint64_t*)0x7fff001fec00 = v21907;

    // 0x142c0d423: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t1090;
    *(uint8_t*)0x7fff001fed16 = t1091;
    *(uint8_t*)0x7fff001fed15 = t1092;
    *(uint8_t*)0x7fff001fed14 = t1093;
    *(uint8_t*)0x7fff001fed13 = t1094;
    *(uint8_t*)0x7fff001fed12 = t1095;
    *(uint8_t*)0x7fff001fed11 = t1096;
    *(uint64_t*)0x7fff001fed10 = v21920;

    // 0x142c0d432: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21933;

    // 0x142c0d441: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1097;
    *(uint8_t*)0x7fff001fed06 = t1098;
    *(uint8_t*)0x7fff001fed05 = t1099;
    *(uint8_t*)0x7fff001fed04 = t1100;
    *(uint8_t*)0x7fff001fed03 = t1101;
    *(uint8_t*)0x7fff001fed02 = t1102;
    *(uint8_t*)0x7fff001fed01 = t1103;
    *(uint64_t*)0x7fff001fed00 = v21946;

    // 0x142c0d450: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t1104;
    *(uint8_t*)0x7fff001fec96 = t1105;
    *(uint8_t*)0x7fff001fec95 = t1106;
    *(uint8_t*)0x7fff001fec94 = t1107;
    *(uint8_t*)0x7fff001fec93 = t1108;
    *(uint8_t*)0x7fff001fec92 = t1109;
    *(uint8_t*)0x7fff001fec91 = t1110;
    *(uint64_t*)0x7fff001fec90 = v21959;

    // 0x142c0d45f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21972;

    // 0x142c0d46e: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x60;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v21985;

    // 0x142c0d47d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1111;
    *(uint8_t*)0x7fff001fedae = t1112;
    *(uint8_t*)0x7fff001fedad = t1113;
    *(uint8_t*)0x7fff001fedac = t1114;
    *(uint8_t*)0x7fff001fedab = t1115;
    *(uint8_t*)0x7fff001fedaa = t1116;
    *(uint8_t*)0x7fff001feda9 = t1117;
    *(uint64_t*)0x7fff001feda8 = v21998;

    // 0x142c0d48c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v22011;

    // 0x142c0d49b: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22024;

    // 0x142c0d4aa: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v22037;

    // 0x142c0d4c0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22054;

    // 0x142c0d4d0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22071;

    // 0x142c0d4d8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22084;

    // 0x142c0d4ef: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v22113;

    // 0x142c0d50e: mov qword ptr [rax + r13], rdx
    *(uint8_t*)0x7fff001fec8f = 0xc1;
    *(uint8_t*)0x7fff001fec8e = 0x48;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xed;
    *(uint64_t*)0x7fff001fec88 = v21847;

    // 0x142c0d512: mov edx, ecx
    *(bytes<0>*)<sym> = t1118;

    // 0x142c0d519: and edx, eax
    *(bytes<0>*)<sym> = t1119;

    // 0x142c0d51b: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t1120;
    *(uint8_t*)0x7fff001fed4a = t1121;
    *(uint8_t*)0x7fff001fed49 = t1122;
    *(uint32_t*)0x7fff001fed48 = v22162;

    // 0x142c0d521: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x1f;
    *(uint8_t*)0x7fff001fec09 = 0xee;
    *(uint64_t*)0x7fff001fec08 = v19430;

    // 0x142c0d528: lea r12d, [rcx + 8]
    *(bytes<0>*)<sym> = t1123;

    // 0x142c0d52c: and r12d, eax
    *(bytes<0>*)<sym> = t1124;

    // 0x142c0d539: mov ecx, edx
    *(bytes<0>*)<sym> = t1125;

    // 0x142c0d53b: and ecx, eax
    *(bytes<0>*)<sym> = t1126;

    // 0x142c0d53d: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = t1127;
    *(uint8_t*)0x7fff001fecfa = t1128;
    *(uint8_t*)0x7fff001fecf9 = t1129;
    *(uint32_t*)0x7fff001fecf8 = v22213;

    // 0x142c0d54b: cmp r12d, 8
    *(bytes<0>*)<sym> = t1130;

    // 0x142c0d552: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t1131;

    // 0x142c0d56e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1132;

    // 0x142c0d577: and edx, eax
    *(bytes<0>*)<sym> = t1133;

    // 0x142c0d579: add edx, r10d
    *(bytes<0>*)<sym> = t1134;

    // 0x142c0d5a9: lea ebx, [r15 + 0xc]
    *(bytes<0>*)<sym> = t1135;

    // 0x142c0d5ad: and ebx, r11d
    *(bytes<0>*)<sym> = t1136;

    // 0x142c0d5b2: cmp ebx, 0xc
    *(bytes<0>*)<sym> = t1137;

    // 0x142c0d5b8: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t1138;

    // 0x142c0d5bf: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t1139;
    *(uint8_t*)0x7fff001fed66 = t1140;
    *(uint8_t*)0x7fff001fed65 = t1141;
    *(uint8_t*)0x7fff001fed64 = t1142;
    *(uint8_t*)0x7fff001fed63 = t1143;
    *(uint8_t*)0x7fff001fed62 = t1144;
    *(uint8_t*)0x7fff001fed61 = t1145;
    *(uint64_t*)0x7fff001fed60 = v22250;

    // 0x142c0d5d2: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1146;

    // 0x142c0d5db: and edx, eax
    *(bytes<0>*)<sym> = t1147;

    // 0x142c0d5dd: add edx, r10d
    *(bytes<0>*)<sym> = t1148;

    // 0x142c0d5e0: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t1149;
    *(uint8_t*)0x7fff001fee06 = t1150;
    *(uint8_t*)0x7fff001fee05 = t1151;
    *(uint8_t*)0x7fff001fee04 = t1152;
    *(uint8_t*)0x7fff001fee03 = t1153;
    *(uint8_t*)0x7fff001fee02 = t1154;
    *(uint8_t*)0x7fff001fee01 = t1155;
    *(uint64_t*)0x7fff001fee00 = v22272;

    // 0x142c0d5ff: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22067;

    // 0x142c0d608: mov dword ptr [rbp - 0x20c], edx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x142c0d612: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22069;

    // 0x142c0d62d: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22607;

    // 0x142c0d659: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v22642;

    // 0x142c0d666: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d66d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d687: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x64;
    *(uint64_t*)0x7fff001fed30 = v22741;

    // 0x142c0d690: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d695: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d6a6: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t1156;
    *(uint8_t*)0x7fff001fed96 = t1157;
    *(uint8_t*)0x7fff001fed95 = t1158;
    *(uint8_t*)0x7fff001fed94 = t1159;
    *(uint8_t*)0x7fff001fed93 = t1160;
    *(uint8_t*)0x7fff001fed92 = t1161;
    *(uint8_t*)0x7fff001fed91 = t1162;
    *(uint64_t*)0x7fff001fed90 = v22270;

    // 0x142c0d6ad: lea edx, [r15 + 0x10]
    *(bytes<0>*)<sym> = t1163;

    // 0x142c0d6b6: and edx, eax
    *(bytes<0>*)<sym> = t1164;

    // 0x142c0d6ba: cmp edx, 0x10
    *(bytes<0>*)<sym> = t1165;

    // 0x142c0d6c0: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t1166;

    // 0x142c0d6d0: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1167;

    // 0x142c0d6da: and esi, eax
    *(bytes<0>*)<sym> = t1168;

    // 0x142c0d6dc: add esi, r10d
    *(bytes<0>*)<sym> = t1169;

    // 0x142c0d6f9: mov eax, r15d
    *(bytes<0>*)<sym> = t1170;

    // 0x142c0d6fc: shr eax, 2
    *(bytes<0>*)<sym> = t1171;

    // 0x142c0d704: and eax, ecx
    *(bytes<0>*)<sym> = t1172;

    // 0x142c0d706: imul r11d, eax, 0xbaf
    *(bytes<0>*)<sym> = t1173;

    // 0x142c0d70f: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = t1174;
    *(uint8_t*)0x7fff001fecc6 = t1175;
    *(uint8_t*)0x7fff001fecc5 = t1176;
    *(uint8_t*)0x7fff001fecc4 = t1177;
    *(uint32_t*)0x7fff001fecc4 = v22949;

    // 0x142c0d718: shl eax, 0xc
    *(bytes<0>*)<sym> = t1178;

    // 0x142c0d71b: mov edx, r15d
    *(bytes<0>*)<sym> = t1170;

    // 0x142c0d71e: shr edx, 0xe
    *(bytes<0>*)<sym> = t1179;

    // 0x142c0d721: and edx, ecx
    *(bytes<0>*)<sym> = t1180;

    // 0x142c0d723: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = t1181;
    *(uint8_t*)0x7fff001fecc2 = t1182;
    *(uint8_t*)0x7fff001fecc1 = t1183;
    *(uint32_t*)0x7fff001fecc0 = v22992;

    // 0x142c0d729: imul r13d, edx, 0xf4d
    *(bytes<0>*)<sym> = t1184;

    // 0x142c0d733: shl ecx, 0xc
    *(bytes<0>*)<sym> = t1185;

    // 0x142c0d736: imul edx, esi, 0xf4d
    *(bytes<0>*)<sym> = t1186;

    // 0x142c0d73c: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = t1187;
    *(uint8_t*)0x7fff001fee2e = t1188;
    *(uint8_t*)0x7fff001fee2d = t1189;
    *(uint8_t*)0x7fff001fee2c = t1190;
    *(uint32_t*)0x7fff001fee2c = v23022;

    // 0x142c0d73f: add ecx, edx
    *(bytes<0>*)<sym> = t1191;

    // 0x142c0d744: add ecx, eax
    *(bytes<0>*)<sym> = t1192;

    // 0x142c0d761: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v23087;

    // 0x142c0d76d: and r8d, ecx
    *(bytes<0>*)<sym> = t1193;

    // 0x142c0d770: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1194;
    *(uint8_t*)0x7fff001fed76 = t1195;
    *(uint8_t*)0x7fff001fed75 = t1196;
    *(uint8_t*)0x7fff001fed74 = t1197;
    *(uint8_t*)0x7fff001fed73 = t1198;
    *(uint8_t*)0x7fff001fed72 = t1199;
    *(uint8_t*)0x7fff001fed71 = t1200;
    *(uint64_t*)0x7fff001fed70 = v23054;

    // 0x142c0d779: and edi, ecx
    *(bytes<0>*)<sym> = t1201;

    // 0x142c0d782: and ecx, eax
    *(bytes<0>*)<sym> = t1202;

    // 0x142c0d784: and esi, eax
    *(bytes<0>*)<sym> = t1202;

    // 0x142c0d788: and ebx, eax
    *(bytes<0>*)<sym> = t1202;

    // 0x142c0d78a: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fed23 = t1203;
    *(uint8_t*)0x7fff001fed22 = t1204;
    *(uint8_t*)0x7fff001fed21 = t1205;
    *(uint32_t*)0x7fff001fed20 = v23155;

    // 0x142c0d79e: and eax, r10d
    *(bytes<0>*)<sym> = t1206;

    // 0x142c0d7a1: add eax, eax
    *(bytes<0>*)<sym> = t1207;

    // 0x142c0d7a3: lea ebx, [rdx + r10]
    *(bytes<0>*)<sym> = t1208;

    // 0x142c0d7a7: and ebx, r15d
    *(bytes<0>*)<sym> = t1209;

    // 0x142c0d7aa: neg eax
    *(bytes<0>*)<sym> = t1210;

    // 0x142c0d7b3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d7ba: add eax, edx
    *(bytes<0>*)<sym> = t1211;

    // 0x142c0d7bc: add eax, 0xec25
    *(bytes<0>*)<sym> = t1212;

    // 0x142c0d7c1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1213;
    *(uint8_t*)0x7fff001fed6e = t1214;
    *(uint8_t*)0x7fff001fed6d = t1215;
    *(uint8_t*)0x7fff001fed6c = t1216;
    *(uint8_t*)0x7fff001fed6b = t1217;
    *(uint8_t*)0x7fff001fed6a = t1218;
    *(uint8_t*)0x7fff001fed69 = t1219;
    *(uint64_t*)0x7fff001fed68 = v23248;

    // 0x142c0d7c8: imul eax, dword ptr [rbp - 0x16c], 0x2c
    *(bytes<0>*)<sym> = t1220;

    // 0x142c0d7cf: imul ecx, dword ptr [rbp - 0x170], 0xbaf
    *(bytes<0>*)<sym> = t1221;

    // 0x142c0d7d9: add ecx, eax
    *(bytes<0>*)<sym> = t1222;

    // 0x142c0d7ee: and edx, eax
    *(bytes<0>*)<sym> = t1223;

    // 0x142c0d7f0: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = t1224;
    *(uint8_t*)0x7fff001feb8e = t1225;
    *(uint8_t*)0x7fff001feb8d = t1226;
    *(uint8_t*)0x7fff001feb8c = t1227;
    *(uint8_t*)0x7fff001feb8b = t1228;
    *(uint8_t*)0x7fff001feb8a = t1229;
    *(uint8_t*)0x7fff001feb89 = t1230;
    *(uint64_t*)0x7fff001feb88 = v23300;

    // 0x142c0d7f7: imul eax, edx, 0xf4d
    *(bytes<0>*)<sym> = t1231;

    // 0x142c0d7fd: add eax, ecx
    *(bytes<0>*)<sym> = t1232;

    // 0x142c0d7ff: shr r11d, 0xc
    *(bytes<0>*)<sym> = t1233;

    // 0x142c0d803: shr r13d, 0xc
    *(bytes<0>*)<sym> = t1234;

    // 0x142c0d807: add r13d, r11d
    *(bytes<0>*)<sym> = t1235;

    // 0x142c0d80a: add r13d, eax
    *(bytes<0>*)<sym> = t1236;

    // 0x142c0d80f: shr eax, 0x12
    *(bytes<0>*)<sym> = t1237;

    // 0x142c0d814: cmp dword ptr [rbp - 4], r8d
    *(bytes<0>*)<sym> = t1238;

    // 0x142c0d81b: cmp edi, r8d
    *(bytes<0>*)<sym> = t1239;

    // 0x142c0d81e: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = t1240;
    *(uint8_t*)0x7fff001fedb2 = t1241;
    *(uint8_t*)0x7fff001fedb1 = t1242;
    *(uint32_t*)0x7fff001fedb0 = v23125;

    // 0x142c0d821: adc edx, r13d
    *(bytes<0>*)<sym> = t1243;

    // 0x142c0d826: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = t1244;
    *(uint8_t*)0x7fff001fee2e = t1245;
    *(uint8_t*)0x7fff001fee2d = t1246;
    *(uint8_t*)0x7fff001fee2c = t1247;
    *(uint32_t*)0x7fff001fee2c = v23408;

    // 0x142c0d829: shl ecx, 6
    *(bytes<0>*)<sym> = t1248;

    // 0x142c0d82c: or ecx, eax
    *(bytes<0>*)<sym> = t1249;

    // 0x142c0d82e: shr edi, 0x11
    *(bytes<0>*)<sym> = t1250;

    // 0x142c0d831: shl edx, 7
    *(bytes<0>*)<sym> = t1251;

    // 0x142c0d834: or edx, edi
    *(bytes<0>*)<sym> = t1252;

    // 0x142c0d84a: and edi, eax
    *(bytes<0>*)<sym> = t1253;

    // 0x142c0d84c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t1254;
    *(uint8_t*)0x7fff001fed6e = t1255;
    *(uint8_t*)0x7fff001fed6d = t1256;
    *(uint8_t*)0x7fff001fed6c = t1257;
    *(uint8_t*)0x7fff001fed6b = t1258;
    *(uint8_t*)0x7fff001fed6a = t1259;
    *(uint8_t*)0x7fff001fed69 = t1260;
    *(uint64_t*)0x7fff001fed68 = v23487;

    // 0x142c0d855: cmp edi, ebx
    *(bytes<0>*)<sym> = t1261;

    // 0x142c0d860: cmp esi, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d87c: mov ecx, r10d
    *(bytes<0>*)<sym> = t1262;

    // 0x142c0d87f: and ecx, 0x16ac
    *(bytes<0>*)<sym> = t1263;

    // 0x142c0d88a: cmp ebx, edx
    *(bytes<0>*)<sym> = t1264;

    // 0x142c0d88c: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t1265;

    // 0x142c0d894: sub r10d, eax
    *(bytes<0>*)<sym> = t1266;

    // 0x142c0d897: shl r10d, 0x12
    *(bytes<0>*)<sym> = t1267;

    // 0x142c0d89b: lea r13d, [r15 + 0x14]
    *(bytes<0>*)<sym> = t1268;

    // 0x142c0d8a4: and r13d, eax
    *(bytes<0>*)<sym> = t1269;

    // 0x142c0d8a9: cmp r13d, 0x14
    *(bytes<0>*)<sym> = t1270;

    // 0x142c0d8b7: add ecx, eax
    *(bytes<0>*)<sym> = t1271;

    // 0x142c0d8c5: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1272;

    // 0x142c0d8ce: and edx, eax
    *(bytes<0>*)<sym> = t1273;

    // 0x142c0d8d0: add edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1274;

    // 0x142c0d91a: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x142c0d93b: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142c0d949: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d94f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d9dd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0d9e9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0da03: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0da0a: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0da14: lea esi, [r10 + rsi + 0x5ab00000]
    *(bytes<0>*)<sym> = t1275;

    // 0x142c0da2e: mov dword ptr [r9 + r8], esi
    *(uint8_t*)0x7fff001fec8b = t1276;
    *(uint8_t*)0x7fff001fec8a = t1277;
    *(uint8_t*)0x7fff001fec89 = t1278;
    *(uint32_t*)0x7fff001fec88 = v24160;

    // 0x142c0da60: cmp rax, 0x20
    *(bytes<0>*)<sym> = t1279;

    // 0x142c0da6b: adc edx, 0
    *(bytes<0>*)<sym> = t1280;

    // 0x142c0da72: mov dword ptr [r13 + rsi], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x142c0da8f: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t1281;
    *(uint8_t*)0x7fff001feb56 = t1282;
    *(uint8_t*)0x7fff001feb55 = t1283;
    *(uint8_t*)0x7fff001feb54 = t1284;
    *(uint8_t*)0x7fff001feb53 = t1285;
    *(uint8_t*)0x7fff001feb52 = t1286;
    *(uint8_t*)0x7fff001feb51 = t1287;
    *(uint64_t*)0x7fff001feb50 = v24300;

    // 0x142c0da9d: lea esi, [rax + 0x18]
    *(bytes<0>*)<sym> = t1288;

    // 0x142c0daa5: and esi, eax
    *(bytes<0>*)<sym> = t1289;

    // 0x142c0daa9: cmp esi, 0x18
    *(bytes<0>*)<sym> = t1290;

    // 0x142c0dab6: add ecx, eax
    *(bytes<0>*)<sym> = t1291;

    // 0x142c0dac4: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1292;

    // 0x142c0dacd: and edx, eax
    *(bytes<0>*)<sym> = t1293;

    // 0x142c0dacf: add edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1294;

    // 0x142c0dae6: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t1295;
    *(uint8_t*)0x7fff001fecee = t1296;
    *(uint8_t*)0x7fff001feced = t1297;
    *(uint8_t*)0x7fff001fecec = t1298;
    *(uint8_t*)0x7fff001feceb = t1299;
    *(uint8_t*)0x7fff001fecea = t1300;
    *(uint8_t*)0x7fff001fece9 = t1301;
    *(uint64_t*)0x7fff001fece8 = v24298;

    // 0x142c0db1a: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v24499;

    // 0x142c0db44: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0db4a: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;
```
