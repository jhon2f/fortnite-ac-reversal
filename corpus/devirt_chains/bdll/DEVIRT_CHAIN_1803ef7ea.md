# Devirtualized pseudocode — chain bdll_1803ef7ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ef7ea` |
| seed | `0xb673dfa06a26af1a` |
| insns_emulated | `4000` |
| expected_insns | `1842` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xab9caf17ef6f587c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1752 |
| raw mem_writes | 5924 |
| stmts after lifting | 3664 |
| constant-only writes before fold | 1604 |
| constant-only writes after fold  | 1604 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 1049 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x895f3f7fbe3487e0
   rdx = 0x20
   r12 = 0x895f3f7fbe3487e0
   r13 = 0xab9caf17ef6f4880
   rsp = 0x7fff001fef58
   rip = 0xab9caf17ef6f587e
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2844)
    t2 = zext<?>(v3546)
    t3 = zext<?>(v3549)
    t4 = zext<?>(v3557)
    t5 = zext<?>(v3560)
    t6 = (v3568 >> 0x1e)
    t7 = zext<?>(v3588)
    t8 = zext<?>(v3591)
    t9 = zext<?>(v3607)
   t10 = zext<?>(v3616)
   t11 = (v3608 << 0x1e)
   t12 = (v3561 | v3624)
   t13 = (v3638 >> 0x3c)
   t14 = concat(extract<63:8>(v3640), (extract<7:0>(v3640) + zext<?>(v3649)))
   t15 = (v3631 & v3161)
   t16 = zext<?>(v3671)
   t17 = (v3672 << 0x3c)
   t18 = (v3663 | v3674)
   t19 = (v3688 - v3681)
   t20 = (v3737 - v3681)
   t21 = (v3745 - v3713)
   t22 = (v3761 + v3753)
   t23 = (v4151 ^ v4147)
   t24 = (v4153 * v4147)
   t25 = (v4164 >> 0x3c)
   t26 = (v4173 >> 0x20)
   t27 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t28 = (v4182 ^ v4160)
   t29 = (v4198 ^ v4196)
   t30 = (v4200 * v4196)
   t31 = (v4211 >> 0x3c)
   t32 = (v4220 >> 0x20)
   t33 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t34 = (v4189 * v4147)
   t35 = (v4229 ^ v4207)
   t36 = (v4240 * v4196)
   t37 = (v4236 ^ v4247)
   t38 = (v4260 ^ v4258)
   t39 = (v4262 * v4258)
   t40 = (v4273 >> 0x3c)
   t41 = (v4282 >> 0x20)
   t42 = (v4284 >> (zext<64>(extract<7:0>(v4275)) & 0x3f))
   t43 = (v4298 ^ v4251)
   t44 = (v4291 ^ v4269)
   t45 = (v4320 * v4258)
   t46 = (v4327 ^ v4247)
   t47 = (v4338 ^ v4331)
   t48 = (v4362 ^ v4360)
   t49 = (v4364 * v4360)
   t50 = (v4375 >> 0x3c)
   t51 = (v4384 >> 0x20)
   t52 = (v4386 >> (zext<64>(extract<7:0>(v4377)) & 0x3f))
   t53 = (v4393 ^ v4371)
   t54 = (v4400 * v4360)
   t55 = (v4407 ^ v4247)
   t56 = (v4418 ^ v4411)
   t57 = (v4480 | v4307)
   t58 = (v4482 | v4427)
   t59 = concat(0x0, ((v4494 == 1) ? 0x1 : 0x0))
   t60 = (v4149 ^ v4520)
   t61 = (v4522 * v4520)
   t62 = (v4533 >> 0x3c)
   t63 = (v4542 >> 0x20)
   t64 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
   t65 = (v4551 ^ v4529)
   t66 = (v4558 * v4520)
   t67 = (v4565 ^ v4247)
   t68 = (v4616 + v4597)
   t69 = (v4634 ^ v4630)
   t70 = (v4636 * v4630)
   t71 = (v4647 >> 0x3c)
   t72 = (v4656 >> 0x20)
   t73 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
   t74 = (v4665 ^ v4643)
   t75 = (v4680 * v4630)
   t76 = (v4693 ^ v4691)
   t77 = (v4697 * v4691)
   t78 = (v4708 >> 0x3c)
   t79 = (v4717 >> 0x20)
   t80 = (v4719 >> (zext<64>(extract<7:0>(v4710)) & 0x3f))
   t81 = (v4726 ^ v4704)
   t82 = (v4733 * v4691)
   t83 = (v4740 ^ v4687)
   t84 = (v4751 ^ v4744)
   t85 = (v4632 ^ v4760)
   t86 = (v4762 * v4760)
   t87 = (v4773 >> 0x3c)
   t88 = (v4782 >> 0x20)
   t89 = (v4784 >> (zext<64>(extract<7:0>(v4775)) & 0x3f))
   t90 = (v4791 ^ v4769)
   t91 = (v4798 * v4760)
   t92 = (v4805 ^ v4687)
   t93 = (v4818 ^ v4816)
   t94 = (v4822 * v4816)
   t95 = (v4833 >> 0x3c)
   t96 = (v4842 >> 0x20)
   t97 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
   t98 = (v4858 ^ v4809)
   t99 = (v4860 | v4753)
  t100 = (v4851 ^ v4829)
  t101 = (v4874 * v4816)
  t102 = (v4881 ^ v4687)
  t103 = (v4892 ^ v4885)
  t104 = (v4894 | v4867)
  t105 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
  t106 = (v4970 ^ v4968)
  t107 = (v4972 * v4968)
  t108 = (v4983 >> 0x3c)
  t109 = (v4992 >> 0x20)
  t110 = (v4994 >> (zext<64>(extract<7:0>(v4985)) & 0x3f))
  t111 = (v5001 ^ v4979)
  t112 = (v5026 * v4968)
  t113 = (v5033 ^ v4687)
  t114 = (v5077 ^ v5073)
  t115 = (v5079 * v5073)
  t116 = (v5090 >> 0x3c)
  t117 = (v5099 >> 0x20)
  t118 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
  t119 = (v5115 + v5065)
  t120 = (v5108 ^ v5086)
  t121 = (v5125 * v5073)
  t122 = (v5138 ^ v5136)
  t123 = (v5140 * v5136)
  t124 = (v5151 >> 0x3c)
  t125 = (v5160 >> 0x20)
  t126 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
  t127 = (v5169 ^ v5147)
  t128 = (v5176 * v5136)
  t129 = (v5132 ^ v5183)
  t130 = (v5194 ^ v5187)
  t131 = (v5205 ^ v5203)
  t132 = (v5207 * v5203)
  t133 = (v5218 >> 0x3c)
  t134 = (v5227 >> 0x20)
  t135 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
  t136 = (v5236 ^ v5214)
  t137 = (v5243 * v5203)
  t138 = (v5250 ^ v5183)
  t139 = (v5261 ^ v5254)
  t140 = (v5263 | v5196)
  t141 = concat(extract<63:8>(v5196), ((v5318 == 1) ? 0x1 : 0x0))
  t142 = (v5324 ^ v5322)
  t143 = (v5326 * v5322)
  t144 = (v5337 >> 0x3c)
  t145 = (v5346 >> 0x20)
  t146 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
  t147 = concat(extract<63:8>(v5196), 0x0)
  t148 = (v5355 ^ v5333)
  t149 = (v5369 * v5322)
  t150 = (v5376 ^ v5183)
  t151 = (v5404 + v5406)
  t152 = concat(0x0, ((v5402 == 1) ? 0x1 : 0x0))
  t153 = (v5075 ^ v5416)
  t154 = (v5418 * v5416)
  t155 = (v5429 >> 0x3c)
  t156 = (v5438 >> 0x20)
  t157 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
  t158 = (v5447 ^ v5425)
  t159 = (v5463 * v5416)
  t160 = (v5470 ^ v5183)
  t161 = (v5515 + v5507)
  t162 = zext<?>(v5595)
  t163 = (v5596 - v5603)
  t164 = (v5647 | v4340)
  t165 = (v5649 | v4300)
  t166 = concat(extract<63:8>(v5639), ((v5700 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v5639), (((v5700 == 0) ? 0x1 : 0x0) | 0x1))
  t168 = concat(extract<63:8>(v5639), ((((v5700 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7))
  t169 = zext<?>(v5771)
  t170 = (v2956 - v5412)
  t171 = (v5788 * v5781)
  t172 = (v5739 ^ v5794)
  t173 = (v5796 - v5412)
  t174 = (v5803 - v5790)
  t175 = (v5790 + v5412)
  t176 = (v5850 - v5852)
  t177 = (v5854 * v5781)
  t178 = (v5868 - v5852)
  t179 = (v5852 + v5862)
  t180 = (v5875 - v5862)
  t181 = (v5899 + v5891)
  t182 = (v5934 - v5936)
  t183 = (v5936 - v5794)
  t184 = (v6017 >> 0x35)
  t185 = (v6019 - v6026)
  t186 = (v6082 * v6074)
  t187 = (v6112 - v5932)
  t188 = (v6114 * v5781)
  t189 = (v5412 - v5932)
  t190 = (v6126 - v6122)
  t191 = (v6146 + v5932)
  t192 = (v6173 + v4569)
  t193 = (v6237 + v6229)
  t194 = (v6288 + v5037)
  t195 = (v6748 ^ v6744)
  t196 = (v6750 * v6744)
  t197 = (v6761 >> 0x3c)
  t198 = (v6770 >> 0x20)
  t199 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
  t200 = (v6779 ^ v6757)
  t201 = (v6794 * v6744)
  t202 = (v6807 ^ v6805)
  t203 = (v6809 * v6805)
  t204 = (v6820 >> 0x3c)
  t205 = (v6829 >> 0x20)
  t206 = (v6831 >> (zext<64>(extract<7:0>(v6822)) & 0x3f))
  t207 = (v6838 ^ v6816)
  t208 = (v6845 * v6805)
  t209 = (v6852 ^ v6801)
  t210 = (v6865 ^ v6856)
  t211 = (v6876 ^ v6874)
  t212 = (v6889 * v6874)
  t213 = (v6900 >> 0x3c)
  t214 = (v6909 >> 0x20)
  t215 = (v6911 >> (zext<64>(extract<7:0>(v6902)) & 0x3f))
  t216 = (v6918 ^ v6896)
  t217 = (v6925 * v6874)
  t218 = (v6932 ^ v6863)
  t219 = (v6956 ^ v6936)
  t220 = (v6958 | v6867)
  t221 = concat(0x0, ((v6977 == 1) ? 0x1 : 0x0))
  t222 = (v6746 ^ v6981)
  t223 = (v6983 * v6981)
  t224 = (v6994 >> 0x3c)
  t225 = (v7003 >> 0x20)
  t226 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t227 = (v7012 ^ v6990)
  t228 = (v7019 * v6981)
  t229 = (v7026 ^ v6943)
  t230 = concat(0x0, ((v7045 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7051)
  t232 = (v7070 * v7052)
  t233 = (v7072 + v2234)
  t234 = (v7425 - v7356)
  t235 = (v7677 | v7427)
  t236 = (v7468 + v7427)
  t237 = (v7699 - v7692)
  t238 = (v7722 & v7188)
  t239 = (v7733 & v7731)
  t240 = (v7712 & v7731)
  t241 = (v7679 >> 0x23)
  t242 = zext<?>(v7765)
  t243 = zext<?>(v7781)
  t244 = (v7714 & v7731)
  t245 = zext<?>(v7805)
  t246 = (v7806 << 0x23)
  t247 = (v7790 - v7724)
  t248 = (v7821 + v7814)
  t249 = zext<?>(v8042)
  t250 = zext<?>(v8050)
  t251 = zext<?>(v8059)
  t252 = zext<?>(v8091)
  t253 = zext<?>(v8099)
  t254 = (v8107 >> 0x18)
  t255 = zext<?>(v8149)
  t256 = zext<?>(v8152)
  t257 = concat(0x0, (((~(v8169) & ~(v8173)) == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((~(v8186) & ~(v8190)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8194)
  t260 = zext<?>(v8205)
  t261 = zext<?>(v8213)
  t262 = zext<?>(v8222)
  t263 = zext<?>(v8231)
  t264 = (v8223 << 0x18)
  t265 = (v8100 | v8239)
  t266 = (v8253 >> 0x30)
  t267 = zext<?>(v8271)
  t268 = concat(0x0, (((~(v8288) & ~(v8292)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v8296)
  t270 = concat(0x0, ((v8317 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v8321)
  t272 = zext<?>(v8329)
  t273 = concat(0x0, (((~(v8346) & ~(v8350)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8367)
  t275 = zext<?>(v8376)
  t276 = concat(0x0, ((v8397 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v8401)
  t278 = zext<?>(v8409)
  t279 = zext<?>(v8417)
  t280 = zext<?>(v8426)
  t281 = zext<?>(v8435)
  t282 = zext<?>(v8444)
  t283 = (v8453 & v8246)
  t284 = (v8445 << 0x30)
  t285 = (v8455 | v8462)
  t286 = (v8527 | v8529)
  t287 = (v8508 + v8529)
  t288 = (v8538 - v8531)
  t289 = (v8540 & v8552)
  t290 = (v8568 >> 0x23)
  t291 = zext<?>(v8586)
  t292 = zext<?>(v8602)
  t293 = (v8542 & v8552)
  t294 = zext<?>(v8626)
  t295 = (v8627 << 0x23)
  t296 = (v8635 | v8611)
  t297 = (v8642 - v8469)
  t298 = (v8673 ^ v8671)
  t299 = (v8675 * v8671)
  t300 = (v8686 >> 0x3c)
  t301 = (v8695 >> 0x20)
  t302 = (v8697 >> (zext<64>(extract<7:0>(v8688)) & 0x3f))
  t303 = (v8704 ^ v8682)
  t304 = (v8722 ^ v8720)
  t305 = (v8724 * v8720)
  t306 = (v8735 >> 0x3c)
  t307 = (v8744 >> 0x20)
  t308 = (v8746 >> (zext<64>(extract<7:0>(v8737)) & 0x3f))
  t309 = (v8718 * v8671)
  t310 = (v8760 ^ v6863)
  t311 = (v8753 ^ v8731)
  t312 = (v8784 * v8720)
  t313 = (v8797 ^ v8795)
  t314 = (v8799 * v8795)
  t315 = (v8810 >> 0x3c)
  t316 = (v8819 >> 0x20)
  t317 = (v8821 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t318 = (v8828 ^ v8806)
  t319 = (v8835 * v8795)
  t320 = (v8791 ^ v8842)
  t321 = (v8855 ^ v8853)
  t322 = (v8857 * v8853)
  t323 = (v8868 >> 0x3c)
  t324 = (v8877 >> 0x20)
  t325 = (v8879 >> (zext<64>(extract<7:0>(v8870)) & 0x3f))
  t326 = (v8893 ^ v8846)
  t327 = (v8886 ^ v8864)
  t328 = (v8902 * v8853)
  t329 = (v8909 ^ v8842)
  t330 = (v8920 ^ v8913)
  t331 = (v8922 | v8895)
  t332 = (v8938 ^ v8936)
  t333 = (v8940 * v8936)
  t334 = (v8951 >> 0x3c)
  t335 = (v8960 >> 0x20)
  t336 = (v8962 >> (zext<64>(extract<7:0>(v8953)) & 0x3f))
  t337 = (v8969 ^ v8947)
  t338 = (v8976 * v8936)
  t339 = (v8983 ^ v8842)
  t340 = (v8994 ^ v8987)
  t341 = (v9003 + v8771)
  t342 = (v9005 * v7052)
  t343 = (v9041 - v9013)
  t344 = (v8996 | v8929)
  t345 = concat(0x0, ((v9060 == 1) ? 0x1 : 0x0))
  t346 = (v8529 ^ v9086)
  t347 = (v9088 * v9086)
  t348 = (v9099 >> 0x3c)
  t349 = (v9108 >> 0x20)
  t350 = (v9110 >> (zext<64>(extract<7:0>(v9101)) & 0x3f))
  t351 = (v9117 ^ v9095)
  t352 = (v9124 * v9086)
  t353 = (v9131 ^ v8842)
  t354 = (v9135 - v9142)
  t355 = (v9158 + v9150)
  t356 = -(v9380)
  t357 = (v9390 - v9172)
  t358 = (v9589 + v9599)
  t359 = (v9688 + v9638)
  t360 = (v10038 + v9599)
  t361 = (v10069 + v10061)
  t362 = (v9172 + v7095)
  t363 = (v10103 + v10095)
  t364 = (v10166 * v10168)
  t365 = (v10170 - v10136)
  t366 = (v10168 - v10188)
  t367 = (v10279 - v10188)
  t368 = (v10397 * v10399)
  t369 = (v10401 - v10405)
  t370 = (v10399 - v10421)
  t371 = (v10485 - v10437)
  t372 = (v10487 + v10497)
  t373 = (v10555 + v10547)
  t374 = (v10626 - v10628)
  t375 = (v10662 ^ v10628)
  t376 = (v10664 - v10682)
  t377 = zext<?>(v10748)
  t378 = zext<?>(v10756)
  t379 = zext<?>(v10765)
  t380 = zext<?>(v10774)
  t381 = (v10792 >> 0x1b)
  t382 = zext<?>(v10801)
  t383 = zext<?>(v10826)
  t384 = zext<?>(v10834)
  t385 = (v10842 >> 0x1c)
  t386 = zext<?>(v10869)
  t387 = concat(0x0, (((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0))
  t388 = concat(0x0, (((~(v10904) & ~(v10908)) == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v10912)
  t390 = zext<?>(v10923)
  t391 = zext<?>(v10932)
  t392 = (v10933 << 0x1c)
  t393 = (v10835 | v10943)
  t394 = (v10959 >> 0x37)
  t395 = zext<?>(v10988)
  t396 = zext<?>(v10996)
  t397 = (v10957 >> 0x38)
  t398 = concat(0x600, (((~(v11022) & ~(v11026)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v11030)
  t400 = concat(extract<63:8>(v11031), ((v11044 == 1) ? 0x1 : 0x0))
  t401 = concat(0x0, ((((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0) & ((v11044 == 1) ? 0x1 : 0x0)))
  t402 = concat(0x0, (((((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0) & ((v11044 == 1) ? 0x1 : 0x0)) | (((~(v11022) & ~(v11026)) == 1) ? 0x1 : 0x0)))
  t403 = concat(extract<63:8>(v11031), (((~(v11064) & ~(v11068)) == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v11113)
  t405 = zext<?>(v11122)
  t406 = concat(extract<63:8>(v11072), ((v11136 == 1) ? 0x1 : 0x0))
  t407 = concat(0x0, ((((~(v10904) & ~(v10908)) == 1) ? 0x1 : 0x0) & ((v11136 == 1) ? 0x1 : 0x0)))
  t408 = concat(0x0, (((((~(v10904) & ~(v10908)) == 1) ? 0x1 : 0x0) & ((v11136 == 1) ? 0x1 : 0x0)) | (((~(v11064) & ~(v11068)) == 1) ? 0x1 : 0x0)))
  t409 = concat(0x0, extract<7:0>(v11004))
  t410 = concat(0x0, (extract<7:0>(v11004) + (((((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0) & ((v11044 == 1) ? 0x1 : 0x0)) | (((~(v11022) & ~(v11026)) == 1) ? 0x1 : 0x0))))
  t411 = concat(0x0, ((extract<7:0>(v11004) + (((((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0) & ((v11044 == 1) ? 0x1 : 0x0)) | (((~(v11022) & ~(v11026)) == 1) ? 0x1 : 0x0))) - (((((~(v10904) & ~(v10908)) == 1) ? 0x1 : 0x0) & ((v11136 == 1) ? 0x1 : 0x0)) | (((~(v11064) & ~(v11068)) == 1) ? 0x1 : 0x0))))
  t412 = zext<?>(v11187)
  t413 = (v11188 << 0x38)
  t414 = (v10950 & v11197)
  t415 = (v11199 | v11190)
  t416 = (v11206 - v11232)
  t417 = (v11313 >> 0x33)
  t418 = (v11335 - v11315)
  t419 = (v11384 - v11353)
  t420 = concat(extract<63:8>(v11072), 0x0)
  t421 = (v11529 - v11403)
  t422 = (v11626 - v7173)
  t423 = (v11628 - v11636)
  t424 = (v11646 + v11638)
  t425 = (v11660 * v11648)
  t426 = (v11636 + v11667)
  t427 = (v11690 - v11671)
  t428 = (v11700 + v11692)
  t429 = (v11710 * v11658)
  t430 = (v11716 + v11712)
  t431 = (v11738 + v11730)
  t432 = (v11769 - v11771)
  t433 = (v11648 - v11807)
  t434 = (v11839 + v11831)
  t435 = (v11861 + v11853)
  t436 = (v11909 + v11771)
  t437 = (v11934 - v11671)
  t438 = (v11960 + v11952)
  t439 = (v11807 + v8082)
  t440 = -(v12041)
  t441 = (v12153 - v12155)
  t442 = (v12165 + v12155)
  t443 = (v12188 - v12190)
  t444 = (v12190 + v7095)
  t445 = (v12214 + v12212)
  t446 = (v12251 + v12243)
  t447 = (v12273 + v12265)
  t448 = (v12335 + v12327)
  t449 = (v12337 + v10147)
  t450 = (v12397 * v12567)
  t451 = (v12573 >> 0x20)
  t452 = (v12582 >> 0x3c)
  t453 = (v12575 >> (zext<64>(extract<7:0>(v12584)) & 0x3f))
  t454 = (v12591 ^ v12569)
  t455 = (v12609 * v12567)
  t456 = (v12616 ^ v12563)
  t457 = (v12409 << 0x33)
  t458 = (v12627 | v8072)
  t459 = concat(extract<63:8>(v12437), 0x1)
  t460 = (v12680 * v12620)
  t461 = (v12686 ^ v12563)
  t462 = (v12688 ^ v12682)
  t463 = zext<?>(v12702)
  t464 = (v12707 * v12620)
  t465 = (v12713 - v12709)
  t466 = (v12729 & v12678)
  t467 = (v12727 >> 0x27)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2050)
  t476 = extract<55:48>(v2050)
  t477 = extract<47:40>(v2050)
  t478 = extract<39:32>(v2050)
  t479 = extract<31:24>(v2050)
  t480 = extract<23:16>(v2050)
  t481 = extract<15:8>(v2050)
  t482 = extract<63:56>(v2056)
  t483 = extract<55:48>(v2056)
  t484 = extract<47:40>(v2056)
  t485 = extract<39:32>(v2056)
  t486 = extract<31:24>(v2056)
  t487 = extract<23:16>(v2056)
  t488 = extract<15:8>(v2056)
  t489 = extract<63:56>(v2048)
  t490 = extract<55:48>(v2048)
  t491 = extract<47:40>(v2048)
  t492 = extract<39:32>(v2048)
  t493 = extract<31:24>(v2048)
  t494 = extract<23:16>(v2048)
  t495 = extract<15:8>(v2048)
  t496 = extract<63:56>(v2049)
  t497 = extract<55:48>(v2049)
  t498 = extract<47:40>(v2049)
  t499 = extract<39:32>(v2049)
  t500 = extract<31:24>(v2049)
  t501 = extract<23:16>(v2049)
  t502 = extract<15:8>(v2049)
  t503 = extract<63:56>(v2055)
  t504 = extract<55:48>(v2055)
  t505 = extract<47:40>(v2055)
  t506 = extract<39:32>(v2055)
  t507 = extract<31:24>(v2055)
  t508 = extract<23:16>(v2055)
  t509 = extract<15:8>(v2055)
  t510 = extract<63:56>(v2054)
  t511 = extract<55:48>(v2054)
  t512 = extract<47:40>(v2054)
  t513 = extract<39:32>(v2054)
  t514 = extract<31:24>(v2054)
  t515 = extract<23:16>(v2054)
  t516 = extract<15:8>(v2054)
  t517 = extract<63:56>(v2051)
  t518 = extract<55:48>(v2051)
  t519 = extract<47:40>(v2051)
  t520 = extract<39:32>(v2051)
  t521 = extract<31:24>(v2051)
  t522 = extract<23:16>(v2051)
  t523 = extract<15:8>(v2051)
  t524 = extract<63:56>(v2247)
  t525 = extract<55:48>(v2247)
  t526 = extract<47:40>(v2247)
  t527 = extract<39:32>(v2247)
  t528 = extract<31:24>(v2247)
  t529 = extract<23:16>(v2247)
  t530 = extract<15:8>(v2247)
  t531 = extract<63:56>(v2058)
  t532 = extract<55:48>(v2058)
  t533 = extract<47:40>(v2058)
  t534 = extract<39:32>(v2058)
  t535 = extract<31:24>(v2058)
  t536 = extract<23:16>(v2058)
  t537 = extract<15:8>(v2058)
  t538 = extract<63:56>(v2053)
  t539 = extract<55:48>(v2053)
  t540 = extract<47:40>(v2053)
  t541 = extract<39:32>(v2053)
  t542 = extract<31:24>(v2053)
  t543 = extract<23:16>(v2053)
  t544 = extract<15:8>(v2053)
  t545 = extract<63:56>(v2057)
  t546 = extract<55:48>(v2057)
  t547 = extract<47:40>(v2057)
  t548 = extract<39:32>(v2057)
  t549 = extract<31:24>(v2057)
  t550 = extract<23:16>(v2057)
  t551 = extract<15:8>(v2057)
  t552 = extract<63:56>(v2805)
  t553 = extract<55:48>(v2805)
  t554 = extract<47:40>(v2805)
  t555 = extract<39:32>(v2805)
  t556 = extract<31:24>(v2805)
  t557 = extract<23:16>(v2805)
  t558 = extract<15:8>(v2805)
  t559 = extract<63:56>(v2818)
  t560 = extract<55:48>(v2818)
  t561 = extract<47:40>(v2818)
  t562 = extract<39:32>(v2818)
  t563 = extract<31:24>(v2818)
  t564 = extract<23:16>(v2818)
  t565 = extract<15:8>(v2818)
  t566 = extract<63:56>(v2844)
  t567 = extract<55:48>(v2844)
  t568 = extract<47:40>(v2844)
  t569 = extract<39:32>(v2844)
  t570 = extract<31:24>(v2844)
  t571 = extract<23:16>(v2844)
  t572 = extract<15:8>(v2844)
  t573 = extract<63:56>(v2956)
  t574 = extract<55:48>(v2956)
  t575 = extract<47:40>(v2956)
  t576 = extract<39:32>(v2956)
  t577 = extract<31:24>(v2956)
  t578 = extract<23:16>(v2956)
  t579 = extract<15:8>(v2956)
  t580 = extract<63:56>(v2969)
  t581 = extract<55:48>(v2969)
  t582 = extract<47:40>(v2969)
  t583 = extract<39:32>(v2969)
  t584 = extract<31:24>(v2969)
  t585 = extract<23:16>(v2969)
  t586 = extract<15:8>(v2969)
  t587 = extract<63:56>(v2982)
  t588 = extract<55:48>(v2982)
  t589 = extract<47:40>(v2982)
  t590 = extract<39:32>(v2982)
  t591 = extract<31:24>(v2982)
  t592 = extract<23:16>(v2982)
  t593 = extract<15:8>(v2982)
  t594 = extract<63:56>(v3008)
  t595 = extract<55:48>(v3008)
  t596 = extract<47:40>(v3008)
  t597 = extract<39:32>(v3008)
  t598 = extract<31:24>(v3008)
  t599 = extract<23:16>(v3008)
  t600 = extract<15:8>(v3008)
  t601 = extract<63:56>(v3021)
  t602 = extract<55:48>(v3021)
  t603 = extract<47:40>(v3021)
  t604 = extract<39:32>(v3021)
  t605 = extract<31:24>(v3021)
  t606 = extract<23:16>(v3021)
  t607 = extract<15:8>(v3021)
  t608 = extract<63:56>(v3034)
  t609 = extract<55:48>(v3034)
  t610 = extract<47:40>(v3034)
  t611 = extract<39:32>(v3034)
  t612 = extract<31:24>(v3034)
  t613 = extract<23:16>(v3034)
  t614 = extract<15:8>(v3034)
  t615 = extract<63:56>(v3049)
  t616 = extract<55:48>(v3049)
  t617 = extract<47:40>(v3049)
  t618 = extract<39:32>(v3049)
  t619 = extract<31:24>(v3049)
  t620 = extract<23:16>(v3049)
  t621 = extract<15:8>(v3049)
  t622 = extract<63:56>(v3465)
  t623 = extract<55:48>(v3465)
  t624 = extract<47:40>(v3465)
  t625 = extract<39:32>(v3465)
  t626 = extract<31:24>(v3465)
  t627 = extract<23:16>(v3465)
  t628 = extract<15:8>(v3465)
  t629 = extract<31:0>(v3544)
  t630 = (v3546 & 0x3fffffff)
  t631 = extract<31:0>((0x8 + v3544))
  t632 = (v3557 & 0x3fffffff)
  t633 = extract<63:56>(v3544)
  t634 = extract<55:48>(v3544)
  t635 = extract<47:40>(v3544)
  t636 = extract<39:32>(v3544)
  t637 = extract<31:24>(v3544)
  t638 = extract<23:16>(v3544)
  t639 = extract<15:8>(v3544)
  t640 = extract<31:0>(v3581)
  t641 = (v3588 & 0x3fffffff)
  t642 = (v3560 - v3549)
  t643 = (extract<31:0>(v3581) + zext<?>(v3601))
  t644 = (0x3fffffff & v3607)
  t645 = (v3616 - v3591)
  t646 = (extract<7:0>(v3640) + zext<?>(v3649))
  t647 = zext<?>(v3670)
  t648 = extract<63:56>(v3681)
  t649 = extract<55:48>(v3681)
  t650 = extract<47:40>(v3681)
  t651 = extract<39:32>(v3681)
  t652 = extract<31:24>(v3681)
  t653 = extract<23:16>(v3681)
  t654 = extract<15:8>(v3681)
  t655 = extract<63:56>(v3709)
  t656 = extract<55:48>(v3709)
  t657 = extract<47:40>(v3709)
  t658 = extract<39:32>(v3709)
  t659 = extract<31:24>(v3709)
  t660 = extract<23:16>(v3709)
  t661 = extract<15:8>(v3709)
  t662 = extract<63:56>(v4300)
  t663 = extract<55:48>(v4300)
  t664 = extract<47:40>(v4300)
  t665 = extract<39:32>(v4300)
  t666 = extract<31:24>(v4300)
  t667 = extract<23:16>(v4300)
  t668 = extract<15:8>(v4300)
  t669 = extract<63:56>(v4340)
  t670 = extract<55:48>(v4340)
  t671 = extract<47:40>(v4340)
  t672 = extract<39:32>(v4340)
  t673 = extract<31:24>(v4340)
  t674 = extract<23:16>(v4340)
  t675 = extract<15:8>(v4340)
  t676 = extract<63:56>(v4420)
  t677 = extract<55:48>(v4420)
  t678 = extract<47:40>(v4420)
  t679 = extract<39:32>(v4420)
  t680 = extract<31:24>(v4420)
  t681 = extract<23:16>(v4420)
  t682 = extract<15:8>(v4420)
  t683 = extract<63:56>(v4569)
  t684 = extract<55:48>(v4569)
  t685 = extract<47:40>(v4569)
  t686 = extract<39:32>(v4569)
  t687 = extract<31:24>(v4569)
  t688 = extract<23:16>(v4569)
  t689 = extract<15:8>(v4569)
  t690 = extract<63:56>(v5037)
  t691 = extract<55:48>(v5037)
  t692 = extract<47:40>(v5037)
  t693 = extract<39:32>(v5037)
  t694 = extract<31:24>(v5037)
  t695 = extract<23:16>(v5037)
  t696 = extract<15:8>(v5037)
  t697 = (v5380 - v5387)
  t698 = (0x55b2279b & extract<31:0>(v3049))
  t699 = extract<63:56>((v2956 - v5412))
  t700 = extract<55:48>((v2956 - v5412))
  t701 = extract<47:40>((v2956 - v5412))
  t702 = extract<39:32>((v2956 - v5412))
  t703 = extract<31:24>((v2956 - v5412))
  t704 = extract<23:16>((v2956 - v5412))
  t705 = extract<15:8>((v2956 - v5412))
  t706 = extract<63:56>(v5639)
  t707 = extract<55:48>(v5639)
  t708 = extract<47:40>(v5639)
  t709 = extract<39:32>(v5639)
  t710 = extract<31:24>(v5639)
  t711 = extract<23:16>(v5639)
  t712 = extract<15:8>(v5639)
  t713 = ((((v5700 == 0) ? 0x1 : 0x0) | 0x1) & 0xd7)
  t714 = zext<?>(v5770)
  t715 = extract<63:56>(v5831)
  t716 = extract<55:48>(v5831)
  t717 = extract<47:40>(v5831)
  t718 = extract<39:32>(v5831)
  t719 = extract<31:24>(v5831)
  t720 = extract<23:16>(v5831)
  t721 = extract<15:8>(v5831)
  t722 = extract<63:56>(v5913)
  t723 = extract<55:48>(v5913)
  t724 = extract<47:40>(v5913)
  t725 = extract<39:32>(v5913)
  t726 = extract<31:24>(v5913)
  t727 = extract<23:16>(v5913)
  t728 = extract<15:8>(v5913)
  t729 = extract<63:56>(v5970)
  t730 = extract<55:48>(v5970)
  t731 = extract<47:40>(v5970)
  t732 = extract<39:32>(v5970)
  t733 = extract<31:24>(v5970)
  t734 = extract<23:16>(v5970)
  t735 = extract<15:8>(v5970)
  t736 = extract<63:56>(v6040)
  t737 = extract<55:48>(v6040)
  t738 = extract<47:40>(v6040)
  t739 = extract<39:32>(v6040)
  t740 = extract<31:24>(v6040)
  t741 = extract<23:16>(v6040)
  t742 = extract<15:8>(v6040)
  t743 = extract<63:56>(v5950)
  t744 = extract<55:48>(v5950)
  t745 = extract<47:40>(v5950)
  t746 = extract<39:32>(v5950)
  t747 = extract<31:24>(v5950)
  t748 = extract<23:16>(v5950)
  t749 = extract<15:8>(v5950)
  t750 = extract<63:56>(v6093)
  t751 = extract<55:48>(v6093)
  t752 = extract<47:40>(v6093)
  t753 = extract<39:32>(v6093)
  t754 = extract<31:24>(v6093)
  t755 = extract<23:16>(v6093)
  t756 = extract<15:8>(v6093)
  t757 = extract<63:56>(v6154)
  t758 = extract<55:48>(v6154)
  t759 = extract<47:40>(v6154)
  t760 = extract<39:32>(v6154)
  t761 = extract<31:24>(v6154)
  t762 = extract<23:16>(v6154)
  t763 = extract<15:8>(v6154)
  t764 = extract<63:56>(v6533)
  t765 = extract<55:48>(v6533)
  t766 = extract<47:40>(v6533)
  t767 = extract<39:32>(v6533)
  t768 = extract<31:24>(v6533)
  t769 = extract<23:16>(v6533)
  t770 = extract<15:8>(v6533)
  t771 = extract<63:56>(v6560)
  t772 = extract<55:48>(v6560)
  t773 = extract<47:40>(v6560)
  t774 = extract<39:32>(v6560)
  t775 = extract<31:24>(v6560)
  t776 = extract<23:16>(v6560)
  t777 = extract<15:8>(v6560)
  t778 = extract<63:56>(v6863)
  t779 = extract<55:48>(v6863)
  t780 = extract<47:40>(v6863)
  t781 = extract<39:32>(v6863)
  t782 = extract<31:24>(v6863)
  t783 = extract<23:16>(v6863)
  t784 = extract<15:8>(v6863)
  t785 = (v7030 - v7037)
  t786 = (extract<31:0>(v7049) & extract<31:0>(v6979))
  t787 = extract<63:56>(v7052)
  t788 = extract<55:48>(v7052)
  t789 = extract<47:40>(v7052)
  t790 = extract<39:32>(v7052)
  t791 = extract<31:24>(v7051)
  t792 = extract<23:16>(v7051)
  t793 = extract<15:8>(v7051)
  t794 = extract<63:56>(v7076)
  t795 = extract<55:48>(v7076)
  t796 = extract<47:40>(v7076)
  t797 = extract<39:32>(v7076)
  t798 = extract<31:24>(v7076)
  t799 = extract<23:16>(v7076)
  t800 = extract<15:8>(v7076)
  t801 = extract<63:56>(v7108)
  t802 = extract<55:48>(v7108)
  t803 = extract<47:40>(v7108)
  t804 = extract<39:32>(v7108)
  t805 = extract<31:24>(v7108)
  t806 = extract<23:16>(v7108)
  t807 = extract<15:8>(v7108)
  t808 = extract<63:56>(v7121)
  t809 = extract<55:48>(v7121)
  t810 = extract<47:40>(v7121)
  t811 = extract<39:32>(v7121)
  t812 = extract<31:24>(v7121)
  t813 = extract<23:16>(v7121)
  t814 = extract<15:8>(v7121)
  t815 = extract<63:56>(v7134)
  t816 = extract<55:48>(v7134)
  t817 = extract<47:40>(v7134)
  t818 = extract<39:32>(v7134)
  t819 = extract<31:24>(v7134)
  t820 = extract<23:16>(v7134)
  t821 = extract<15:8>(v7134)
  t822 = extract<63:56>(v7147)
  t823 = extract<55:48>(v7147)
  t824 = extract<47:40>(v7147)
  t825 = extract<39:32>(v7147)
  t826 = extract<31:24>(v7147)
  t827 = extract<23:16>(v7147)
  t828 = extract<15:8>(v7147)
  t829 = extract<63:56>(v7160)
  t830 = extract<55:48>(v7160)
  t831 = extract<47:40>(v7160)
  t832 = extract<39:32>(v7160)
  t833 = extract<31:24>(v7160)
  t834 = extract<23:16>(v7160)
  t835 = extract<15:8>(v7160)
  t836 = extract<63:56>(v7175)
  t837 = extract<55:48>(v7175)
  t838 = extract<47:40>(v7175)
  t839 = extract<39:32>(v7175)
  t840 = extract<31:24>(v7175)
  t841 = extract<23:16>(v7175)
  t842 = extract<15:8>(v7175)
  t843 = extract<63:56>(v7188)
  t844 = extract<55:48>(v7188)
  t845 = extract<47:40>(v7188)
  t846 = extract<39:32>(v7188)
  t847 = extract<31:24>(v7188)
  t848 = extract<23:16>(v7188)
  t849 = extract<15:8>(v7188)
  t850 = extract<63:56>(v7203)
  t851 = extract<55:48>(v7203)
  t852 = extract<47:40>(v7203)
  t853 = extract<39:32>(v7203)
  t854 = extract<31:24>(v7203)
  t855 = extract<23:16>(v7203)
  t856 = extract<15:8>(v7203)
  t857 = extract<63:56>(v7229)
  t858 = extract<55:48>(v7229)
  t859 = extract<47:40>(v7229)
  t860 = extract<39:32>(v7229)
  t861 = extract<31:24>(v7229)
  t862 = extract<23:16>(v7229)
  t863 = extract<15:8>(v7229)
  t864 = extract<63:56>(v7427)
  t865 = extract<55:48>(v7427)
  t866 = extract<47:40>(v7427)
  t867 = extract<39:32>(v7427)
  t868 = extract<31:24>(v7427)
  t869 = extract<23:16>(v7427)
  t870 = extract<15:8>(v7427)
  t871 = (0xc00 | extract<31:0>(v7756))
  t872 = (v7742 - v7735)
  t873 = ((0xc00 + extract<31:0>(v7756)) + zext<?>(v7775))
  t874 = (v7742 - v7790)
  t875 = (v7781 - (v7765 + zext<?>(v7799)))
  t876 = extract<63:56>(v7724)
  t877 = extract<55:48>(v7724)
  t878 = extract<47:40>(v7724)
  t879 = extract<39:32>(v7724)
  t880 = extract<31:24>(v7724)
  t881 = extract<23:16>(v7724)
  t882 = extract<15:8>(v7724)
  t883 = extract<63:56>(v7840)
  t884 = extract<55:48>(v7840)
  t885 = extract<47:40>(v7840)
  t886 = extract<39:32>(v7840)
  t887 = extract<31:24>(v7840)
  t888 = extract<23:16>(v7840)
  t889 = extract<15:8>(v7840)
  t890 = (0x1ff040 | extract<31:0>(v8040))
  t891 = extract<31:0>((v8030 + v8040))
  t892 = (v8050 - v8042)
  t893 = (v8050 & 0xffffff)
  t894 = (v8059 & 0xffffff)
  t895 = extract<31:0>((v8133 + v8111))
  t896 = (0x7fff00 | extract<31:0>(v8111))
  t897 = (0x1ff040 - v8091)
  t898 = (v8099 - v8091)
  t899 = (v8149 + extract<31:0>(v8175))
  t900 = (v8194 & 0xffffff)
  t901 = (v8194 - v8152)
  t902 = (v8213 - extract<31:0>(v8192))
  t903 = (0xffffff & v8222)
  t904 = extract<31:0>(v8255)
  t905 = (0x7fff00 - v8205)
  t906 = (extract<31:0>(v8111) + extract<31:0>(v8175))
  t907 = (v8296 & 0xffffff)
  t908 = (extract<31:0>(v8319) & extract<31:0>(v8175))
  t909 = (v8321 | extract<31:0>(v8294))
  t910 = (v8231 - v8205)
  t911 = extract<63:56>(v8072)
  t912 = extract<55:48>(v8072)
  t913 = extract<47:40>(v8072)
  t914 = extract<39:32>(v8072)
  t915 = extract<31:24>(v8072)
  t916 = extract<23:16>(v8072)
  t917 = extract<15:8>(v8072)
  t918 = (v8152 + extract<31:0>(v8192))
  t919 = -(v8367)
  t920 = (v8376 & 0xffffff)
  t921 = (extract<31:0>(v8399) & extract<31:0>(v8192))
  t922 = (v8401 | extract<31:0>(v8352))
  t923 = (v8409 + v8271)
  t924 = (v8426 + v8329)
  t925 = (v8435 - v8417)
  t926 = (0x1921db9f | extract<31:0>(v8570))
  t927 = (v8561 - v8554)
  t928 = ((0x1921db9f + extract<31:0>(v8570)) + zext<?>(v8596))
  t929 = (v8561 - v8611)
  t930 = (v8602 - (v8586 + zext<?>(v8620)))
  t931 = extract<63:56>(v8764)
  t932 = extract<55:48>(v8764)
  t933 = extract<47:40>(v8764)
  t934 = extract<39:32>(v8764)
  t935 = extract<31:24>(v8764)
  t936 = extract<23:16>(v8764)
  t937 = extract<15:8>(v8764)
  t938 = extract<63:56>(v8663)
  t939 = extract<55:48>(v8663)
  t940 = extract<47:40>(v8663)
  t941 = extract<39:32>(v8663)
  t942 = extract<31:24>(v8663)
  t943 = extract<23:16>(v8663)
  t944 = extract<15:8>(v8663)
  t945 = extract<63:56>(v10147)
  t946 = extract<55:48>(v10147)
  t947 = extract<47:40>(v10147)
  t948 = extract<39:32>(v10147)
  t949 = extract<31:24>(v10147)
  t950 = extract<23:16>(v10147)
  t951 = extract<15:8>(v10147)
  t952 = extract<63:56>(v10607)
  t953 = extract<55:48>(v10607)
  t954 = extract<47:40>(v10607)
  t955 = extract<39:32>(v10607)
  t956 = extract<31:24>(v10607)
  t957 = extract<23:16>(v10607)
  t958 = extract<15:8>(v10607)
  t959 = extract<63:56>(v10664)
  t960 = extract<55:48>(v10664)
  t961 = extract<47:40>(v10664)
  t962 = extract<39:32>(v10664)
  t963 = extract<31:24>(v10664)
  t964 = extract<23:16>(v10664)
  t965 = extract<15:8>(v10664)
  t966 = extract<63:56>(v10682)
  t967 = extract<55:48>(v10682)
  t968 = extract<47:40>(v10682)
  t969 = extract<39:32>(v10682)
  t970 = extract<31:24>(v10682)
  t971 = extract<23:16>(v10682)
  t972 = extract<15:8>(v10682)
  t973 = extract<63:56>(v10721)
  t974 = extract<55:48>(v10721)
  t975 = extract<47:40>(v10721)
  t976 = extract<39:32>(v10721)
  t977 = extract<31:24>(v10721)
  t978 = extract<23:16>(v10721)
  t979 = extract<15:8>(v10721)
  t980 = (0x400 & extract<31:0>(v10746))
  t981 = (v10748 + v10748)
  t982 = extract<31:0>((v10742 + v10746))
  t983 = (v10765 - v10756)
  t984 = (extract<31:0>(v10794) & 0xc0000)
  t985 = (v10765 & 0xfffffff)
  t986 = (v10774 & 0xfffffff)
  t987 = (0x60000 + extract<31:0>(v10844))
  t988 = (0x400 - v10826)
  t989 = (v10834 - v10826)
  t990 = (v10869 + extract<31:0>(v10893))
  t991 = (v10912 - v10801)
  t992 = (v10923 - extract<31:0>(v10910))
  t993 = (v10912 & 0xfffffff)
  t994 = (v10932 & 0xfffffff)
  t995 = (0x60000 - v10988)
  t996 = (extract<31:0>(v10844) + extract<31:0>(v10893))
  t997 = (v11030 & 0xfffffff)
  t998 = (v10996 - v10988)
  t999 = extract<63:56>(v11072)
  t1000 = extract<55:48>(v11072)
  t1001 = extract<47:40>(v11072)
  t1002 = extract<39:32>(v11072)
  t1003 = extract<31:24>(v11072)
  t1004 = extract<23:16>(v11072)
  t1005 = extract<15:8>(v11072)
  t1006 = extract<63:56>(v11098)
  t1007 = extract<55:48>(v11098)
  t1008 = extract<47:40>(v11098)
  t1009 = extract<39:32>(v11098)
  t1010 = extract<31:24>(v11098)
  t1011 = extract<23:16>(v11098)
  t1012 = extract<15:8>(v11098)
  t1013 = (v10801 + extract<31:0>(v10910))
  t1014 = -(v11113)
  t1015 = (v11122 & 0xfffffff)
  t1016 = ((extract<7:0>(v11004) + (((((~(v10887) & ~(v10891)) == 1) ? 0x1 : 0x0) & ((v11044 == 1) ? 0x1 : 0x0)) | (((~(v11022) & ~(v11026)) == 1) ? 0x1 : 0x0))) - (((((~(v10904) & ~(v10908)) == 1) ? 0x1 : 0x0) & ((v11136 == 1) ? 0x1 : 0x0)) | (((~(v11064) & ~(v11068)) == 1) ? 0x1 : 0x0)))
  t1017 = zext<?>(v11186)
  t1018 = extract<63:56>(v11206)
  t1019 = extract<55:48>(v11206)
  t1020 = extract<47:40>(v11206)
  t1021 = extract<39:32>(v11206)
  t1022 = extract<31:24>(v11206)
  t1023 = extract<23:16>(v11206)
  t1024 = extract<15:8>(v11206)
  t1025 = extract<63:56>(v11286)
  t1026 = extract<55:48>(v11286)
  t1027 = extract<47:40>(v11286)
  t1028 = extract<39:32>(v11286)
  t1029 = extract<31:24>(v11286)
  t1030 = extract<23:16>(v11286)
  t1031 = extract<15:8>(v11286)
  t1032 = extract<63:56>(v11607)
  t1033 = extract<55:48>(v11607)
  t1034 = extract<47:40>(v11607)
  t1035 = extract<39:32>(v11607)
  t1036 = extract<31:24>(v11607)
  t1037 = extract<23:16>(v11607)
  t1038 = extract<15:8>(v11607)
  t1039 = extract<63:56>(v11671)
  t1040 = extract<55:48>(v11671)
  t1041 = extract<47:40>(v11671)
  t1042 = extract<39:32>(v11671)
  t1043 = extract<31:24>(v11671)
  t1044 = extract<23:16>(v11671)
  t1045 = extract<15:8>(v11671)
  t1046 = extract<63:56>(v11913)
  t1047 = extract<55:48>(v11913)
  t1048 = extract<47:40>(v11913)
  t1049 = extract<39:32>(v11913)
  t1050 = extract<31:24>(v11913)
  t1051 = extract<23:16>(v11913)
  t1052 = extract<15:8>(v11913)
  t1053 = extract<63:56>(v12022)
  t1054 = extract<55:48>(v12022)
  t1055 = extract<47:40>(v12022)
  t1056 = extract<39:32>(v12022)
  t1057 = extract<31:24>(v12022)
  t1058 = extract<23:16>(v12022)
  t1059 = extract<15:8>(v12022)
  t1060 = extract<63:56>(v12116)
  t1061 = extract<55:48>(v12116)
  t1062 = extract<47:40>(v12116)
  t1063 = extract<39:32>(v12116)
  t1064 = extract<31:24>(v12116)
  t1065 = extract<23:16>(v12116)
  t1066 = extract<15:8>(v12116)
  t1067 = extract<63:56>(v12169)
  t1068 = extract<55:48>(v12169)
  t1069 = extract<47:40>(v12169)
  t1070 = extract<39:32>(v12169)
  t1071 = extract<31:24>(v12169)
  t1072 = extract<23:16>(v12169)
  t1073 = extract<15:8>(v12169)
  t1074 = extract<63:56>(v12224)
  t1075 = extract<55:48>(v12224)
  t1076 = extract<47:40>(v12224)
  t1077 = extract<39:32>(v12224)
  t1078 = extract<31:24>(v12224)
  t1079 = extract<23:16>(v12224)
  t1080 = extract<15:8>(v12224)
  t1081 = extract<63:56>(v12403)
  t1082 = extract<55:48>(v12403)
  t1083 = extract<47:40>(v12403)
  t1084 = extract<39:32>(v12403)
  t1085 = extract<31:24>(v12403)
  t1086 = extract<23:16>(v12403)
  t1087 = extract<15:8>(v12403)
  t1088 = extract<63:56>(v12407)
  t1089 = extract<55:48>(v12407)
  t1090 = extract<47:40>(v12407)
  t1091 = extract<39:32>(v12407)
  t1092 = extract<31:24>(v12407)
  t1093 = extract<23:16>(v12407)
  t1094 = extract<15:8>(v12407)
  t1095 = extract<63:56>(v12427)
  t1096 = extract<55:48>(v12427)
  t1097 = extract<47:40>(v12427)
  t1098 = extract<39:32>(v12427)
  t1099 = extract<31:24>(v12427)
  t1100 = extract<23:16>(v12427)
  t1101 = extract<15:8>(v12427)
  t1102 = extract<63:56>(v12423)
  t1103 = extract<55:48>(v12423)
  t1104 = extract<47:40>(v12423)
  t1105 = extract<39:32>(v12423)
  t1106 = extract<31:24>(v12423)
  t1107 = extract<23:16>(v12423)
  t1108 = extract<15:8>(v12423)
  t1109 = extract<63:56>(v12381)
  t1110 = extract<55:48>(v12381)
  t1111 = extract<47:40>(v12381)
  t1112 = extract<39:32>(v12381)
  t1113 = extract<31:24>(v12381)
  t1114 = extract<23:16>(v12381)
  t1115 = extract<15:8>(v12381)
  t1116 = extract<63:56>(v12437)
  t1117 = extract<55:48>(v12437)
  t1118 = extract<47:40>(v12437)
  t1119 = extract<39:32>(v12437)
  t1120 = extract<31:24>(v12437)
  t1121 = extract<23:16>(v12437)
  t1122 = extract<15:8>(v12437)
  t1123 = extract<63:56>(v12415)
  t1124 = extract<55:48>(v12415)
  t1125 = extract<47:40>(v12415)
  t1126 = extract<39:32>(v12415)
  t1127 = extract<31:24>(v12415)
  t1128 = extract<23:16>(v12415)
  t1129 = extract<15:8>(v12415)
  t1130 = extract<63:56>(v12634)
  t1131 = extract<55:48>(v12634)
  t1132 = extract<47:40>(v12634)
  t1133 = extract<39:32>(v12634)
  t1134 = extract<31:24>(v12634)
  t1135 = extract<23:16>(v12634)
  t1136 = extract<15:8>(v12634)
  t1137 = extract<63:56>(v12563)
  t1138 = extract<55:48>(v12563)
  t1139 = extract<47:40>(v12563)
  t1140 = extract<39:32>(v12563)
  t1141 = extract<31:24>(v12563)
  t1142 = extract<23:16>(v12563)
  t1143 = extract<15:8>(v12563)
  t1144 = (extract<31:0>(v12620) * 0xb7752ab)
  t1145 = extract<7:0>(v12709)
  t1146 = (0x2 * extract<7:0>(v12709))
  t1147 = (0x3 * extract<7:0>(v12709))
  t1148 = (0x4 * extract<7:0>(v12709))
  t1149 = (0x5 * extract<7:0>(v12709))
  t1150 = (0x6 * extract<7:0>(v12709))
  t1151 = (0x7 * extract<7:0>(v12709))
  t1152 = (0x8 * extract<7:0>(v12709))
  t1153 = (0x9 * extract<7:0>(v12709))
  t1154 = (0xa * extract<7:0>(v12709))
  t1155 = (0xb * extract<7:0>(v12709))
  t1156 = (0xc * extract<7:0>(v12709))
  t1157 = (0xd * extract<7:0>(v12709))
  t1158 = (0xe * extract<7:0>(v12709))
  t1159 = (0xf * extract<7:0>(v12709))
  t1160 = (0x10 * extract<7:0>(v12709))
  t1161 = (0x11 * extract<7:0>(v12709))
  t1162 = (0x12 * extract<7:0>(v12709))
  t1163 = (0x13 * extract<7:0>(v12709))
  t1164 = (0x14 * extract<7:0>(v12709))
  t1165 = (0x15 * extract<7:0>(v12709))
  t1166 = (0x16 * extract<7:0>(v12709))
  t1167 = (0x17 * extract<7:0>(v12709))
  t1168 = (0x18 * extract<7:0>(v12709))
  t1169 = (0x19 * extract<7:0>(v12709))
  t1170 = (0x1a * extract<7:0>(v12709))
  t1171 = (0x1b * extract<7:0>(v12709))
  t1172 = (0x1c * extract<7:0>(v12709))
  t1173 = (0x1d * extract<7:0>(v12709))
  t1174 = (0x1e * extract<7:0>(v12709))
  t1175 = (0x1f * extract<7:0>(v12709))
  t1176 = (0x20 * extract<7:0>(v12709))
  t1177 = (0x21 * extract<7:0>(v12709))
  t1178 = (0x22 * extract<7:0>(v12709))
  t1179 = (0x23 * extract<7:0>(v12709))
  t1180 = (0x24 * extract<7:0>(v12709))
  t1181 = (0x25 * extract<7:0>(v12709))
  t1182 = (0x26 * extract<7:0>(v12709))
  t1183 = (0x27 * extract<7:0>(v12709))
  t1184 = (0x28 * extract<7:0>(v12709))
  t1185 = (0x29 * extract<7:0>(v12709))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18001db4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813b709f: mov rbp, rsp
    rbp = v2770;

    // 0x1813b70a9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813b70b1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813b70ba: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813b70c6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813b70d2: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1813b70da: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1813b70e9: mov r8, rdx
    r8 = v2848;

    // 0x1813b70ec: sub r8, r9
    r8 = t1;

    // 0x1813b713b: imul r8, r15
    r8 = v2852;

    // 0x1813b713f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813b7148: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813b7157: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1813b7166: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1813b7172: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813b7181: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813b7190: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813b719f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1813b71a7: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1813b71c3: mov rcx, rax
    rcx = v3062;

    // 0x1813b71d9: mov r10, r14
    r10 = v3101;

    // 0x1813b71e0: or r11, r10
    r11 = v3068;

    // 0x1813b71e3: mov r10, rax
    r10 = v3062;

    // 0x1813b7210: or r11, r14
    r11 = v3163;

    // 0x1813b7213: mov r14, rdx
    r14 = v2848;

    // 0x1813b7219: imul r14, r15
    r14 = v3179;

    // 0x1813b7236: mov r8, rax
    r8 = v3062;

    // 0x1813b7252: mov r13, rax
    r13 = v3254;

    // 0x1813b7259: or r11, r13
    r11 = v3230;

    // 0x1813b7275: or r11, rax
    r11 = v3305;

    // 0x1813b7278: mov r13, rdx
    r13 = v2848;

    // 0x1813b727e: imul r13, r15
    r13 = v3321;

    // 0x1813b7294: mov r8, rcx
    r8 = v3359;

    // 0x1813b729b: or r14, r8
    r14 = v3335;

    // 0x1813b72b6: or r14, rax
    r14 = v3416;

    // 0x1813b72b9: mov rax, rdx
    rax = v2848;

    // 0x1813b72bf: imul rax, r15
    rax = v3432;

    // 0x1813b72d7: mov r10, r8
    r10 = v3461;

    // 0x1813b72da: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3049;

    // 0x1813b72f0: mov r11, rdi
    r11 = v2846;

    // 0x1813b72f3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2995;

    // 0x1813b7315: mov r14, r10
    r14 = v3463;

    // 0x1813b731f: mov rdi, qword ptr [rax + r8]
    rdi = v3465;

    // 0x1813b7323: mov eax, edi
    rax = t2;

    // 0x1813b7325: and eax, ebx
    rax = t3;

    // 0x1813b7327: lea r8d, [rdi + 8]
    r8 = t4;

    // 0x1813b732b: and r8d, ebx
    r8 = t5;

    // 0x1813b732e: mov rcx, rdi
    rcx = v3544;

    // 0x1813b7335: shr rcx, 0x1e
    rcx = t6;

    // 0x1813b7339: mov r10d, ecx
    r10 = t7;

    // 0x1813b733c: and r10d, ebx
    r10 = t8;

    // 0x1813b7342: adc ecx, 0
    rcx = t9;

    // 0x1813b7345: and ebx, ecx
    rbx = t10;

    // 0x1813b7347: shl rcx, 0x1e
    rcx = t11;

    // 0x1813b734b: or r8, rcx
    r8 = t12;

    // 0x1813b734e: mov rax, rdi
    rax = v3544;

    // 0x1813b7351: shr rax, 0x3c
    rax = t13;

    // 0x1813b7358: adc al, 0
    rax = t14;

    // 0x1813b735a: and r8, r9
    r8 = t15;

    // 0x1813b735d: movzx eax, al
    rax = t16;

    // 0x1813b7360: shl rax, 0x3c
    rax = t17;

    // 0x1813b7364: or r8, rax
    r8 = t18;

    // 0x1813b736e: sub rax, r8
    rax = t19;

    // 0x1813b7375: imul rax, r15
    rax = v3690;

    // 0x1813b7379: mov rcx, rax
    rcx = v3709;

    // 0x1813b738d: mov r15, r11
    r15 = v3487;

    // 0x1813b7393: sub rax, r8
    rax = t20;

    // 0x1813b7396: sub rax, rcx
    rax = t21;

    // 0x1813b73a3: add rcx, rax
    rcx = t22;

    // 0x1813b73a6: mov r11, rcx
    r11 = v3763;

    // 0x1813b73b3: mov rax, rsi
    rax = v3047;

    // 0x1813b73b6: xor rax, r10
    rax = v3773;

    // 0x1813b73bd: mov rcx, rax
    rcx = v3784;

    // 0x1813b73c4: mov r9, rax
    r9 = v3784;

    // 0x1813b73db: mov rdx, rsi
    rdx = v3047;

    // 0x1813b73de: xor rdx, rax
    rdx = v3820;

    // 0x1813b73e5: mov rcx, rdx
    rcx = v3831;

    // 0x1813b73ec: mov rdi, rdx
    rdi = v3831;

    // 0x1813b740e: mov rdx, rsi
    rdx = v3047;

    // 0x1813b7411: xor rdx, rax
    rdx = v3882;

    // 0x1813b7418: mov rcx, rdx
    rcx = v3893;

    // 0x1813b741f: mov r10, rdx
    r10 = v3893;

    // 0x1813b7457: mov r9, rsi
    r9 = v3047;

    // 0x1813b745a: xor r9, rdx
    r9 = v3959;

    // 0x1813b7461: mov rcx, r9
    rcx = v3970;

    // 0x1813b7468: mov r10, r9
    r10 = v3970;

    // 0x1813b74a8: xor rsi, rax
    rsi = v4057;

    // 0x1813b74af: mov rcx, rsi
    rcx = v4066;

    // 0x1813b74b6: mov rdx, rsi
    rdx = v4066;

    // 0x1813b74e2: mov r10, rax
    r10 = v4127;

    // 0x1813b74f6: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x1813b74fa: mov rax, r8
    rax = v4149;

    // 0x1813b74fd: xor rax, r9
    rax = t23;

    // 0x1813b7500: imul rax, r9
    rax = t24;

    // 0x1813b7504: mov rcx, rax
    rcx = v4160;

    // 0x1813b7507: shr rcx, 0x3c
    rcx = t25;

    // 0x1813b750b: mov rdi, rax
    rdi = v4160;

    // 0x1813b750e: shr rdi, 0x20
    rdi = t26;

    // 0x1813b7512: shr rdi, cl
    rdi = t27;

    // 0x1813b7515: xor rdi, rax
    rdi = t28;

    // 0x1813b7522: mov rdx, r8
    rdx = v4149;

    // 0x1813b7525: xor rdx, rax
    rdx = t29;

    // 0x1813b7528: imul rdx, rax
    rdx = t30;

    // 0x1813b752c: mov rcx, rdx
    rcx = v4207;

    // 0x1813b752f: shr rcx, 0x3c
    rcx = t31;

    // 0x1813b7533: mov rsi, rdx
    rsi = v4207;

    // 0x1813b7536: shr rsi, 0x20
    rsi = t32;

    // 0x1813b753a: shr rsi, cl
    rsi = t33;

    // 0x1813b753d: imul rdi, r9
    rdi = t34;

    // 0x1813b7541: xor rsi, rdx
    rsi = t35;

    // 0x1813b7544: imul rsi, rax
    rsi = t36;

    // 0x1813b7548: xor rdi, rsi
    rdi = t37;

    // 0x1813b7555: mov rdx, r8
    rdx = v4149;

    // 0x1813b7558: xor rdx, rax
    rdx = t38;

    // 0x1813b755b: imul rdx, rax
    rdx = t39;

    // 0x1813b755f: mov rcx, rdx
    rcx = v4269;

    // 0x1813b7562: shr rcx, 0x3c
    rcx = t40;

    // 0x1813b7566: mov r9, rdx
    r9 = v4269;

    // 0x1813b7569: shr r9, 0x20
    r9 = t41;

    // 0x1813b756d: shr r9, cl
    r9 = t42;

    // 0x1813b757a: xor rcx, rdi
    rcx = t43;

    // 0x1813b757d: mov r11, rcx
    r11 = v4300;

    // 0x1813b7587: xor r9, rdx
    r9 = t44;

    // 0x1813b758a: imul r9, rax
    r9 = t45;

    // 0x1813b758e: xor r9, rsi
    r9 = t46;

    // 0x1813b759b: xor rax, r9
    rax = t47;

    // 0x1813b759e: mov r9, rax
    r9 = v4340;

    // 0x1813b75b2: mov rdx, r8
    rdx = v4149;

    // 0x1813b75b5: xor rdx, rax
    rdx = t48;

    // 0x1813b75b8: imul rdx, rax
    rdx = t49;

    // 0x1813b75bc: mov rcx, rdx
    rcx = v4371;

    // 0x1813b75bf: shr rcx, 0x3c
    rcx = t50;

    // 0x1813b75c3: mov rdi, rdx
    rdi = v4371;

    // 0x1813b75c6: shr rdi, 0x20
    rdi = t51;

    // 0x1813b75ca: shr rdi, cl
    rdi = t52;

    // 0x1813b75cd: xor rdi, rdx
    rdi = t53;

    // 0x1813b75d0: imul rdi, rax
    rdi = t54;

    // 0x1813b75d4: xor rdi, rsi
    rdi = t55;

    // 0x1813b75e1: xor rax, rdi
    rax = t56;

    // 0x1813b75e4: mov rdx, rax
    rdx = v4420;

    // 0x1813b7605: sub rdi, rbx
    rdi = v4466;

    // 0x1813b760c: mov rax, r9
    rax = v4347;

    // 0x1813b760f: or rax, r11
    rax = t57;

    // 0x1813b7612: or rax, rdx
    rax = t58;

    // 0x1813b761a: sete al
    rax = t59;

    // 0x1813b761f: mov rdx, rax
    rdx = v4500;

    // 0x1813b7633: xor r8, rax
    r8 = t60;

    // 0x1813b7636: imul r8, rax
    r8 = t61;

    // 0x1813b763a: mov rcx, r8
    rcx = v4529;

    // 0x1813b763d: shr rcx, 0x3c
    rcx = t62;

    // 0x1813b7641: mov r9, r8
    r9 = v4529;

    // 0x1813b7644: shr r9, 0x20
    r9 = t63;

    // 0x1813b7648: shr r9, cl
    r9 = t64;

    // 0x1813b764b: xor r9, r8
    r9 = t65;

    // 0x1813b764e: imul r9, rax
    r9 = t66;

    // 0x1813b7652: xor r9, rsi
    r9 = t67;

    // 0x1813b7659: add rdi, rbx
    rdi = v4440;

    // 0x1813b765c: mov rax, r9
    rax = v4569;

    // 0x1813b765f: sub rax, rdi
    rax = v4595;

    // 0x1813b7670: add r13, rax
    r13 = t68;

    // 0x1813b7681: mov r9, qword ptr [rbp - 0x38]
    r9 = v2956;

    // 0x1813b7685: mov rsi, r9
    rsi = v4632;

    // 0x1813b7688: xor rsi, rdx
    rsi = t69;

    // 0x1813b768b: imul rsi, rdx
    rsi = t70;

    // 0x1813b768f: mov rcx, rsi
    rcx = v4643;

    // 0x1813b7692: shr rcx, 0x3c
    rcx = t71;

    // 0x1813b7696: mov rax, rsi
    rax = v4643;

    // 0x1813b7699: shr rax, 0x20
    rax = t72;

    // 0x1813b769d: shr rax, cl
    rax = t73;

    // 0x1813b76a0: add r13, rdi
    r13 = v4587;

    // 0x1813b76a3: xor rax, rsi
    rax = t74;

    // 0x1813b76a6: imul rax, rdx
    rax = t75;

    // 0x1813b76b4: mov rsi, r9
    rsi = v4632;

    // 0x1813b76b7: mov r10, r9
    r10 = v4632;

    // 0x1813b76ba: xor rsi, rdx
    rsi = t76;

    // 0x1813b76bd: imul rsi, rdx
    rsi = t77;

    // 0x1813b76c1: mov rcx, rsi
    rcx = v4704;

    // 0x1813b76c4: shr rcx, 0x3c
    rcx = t78;

    // 0x1813b76c8: mov rdi, rsi
    rdi = v4704;

    // 0x1813b76cb: shr rdi, 0x20
    rdi = t79;

    // 0x1813b76cf: shr rdi, cl
    rdi = t80;

    // 0x1813b76d2: xor rdi, rsi
    rdi = t81;

    // 0x1813b76d5: imul rdi, rdx
    rdi = t82;

    // 0x1813b76d9: xor rdi, rax
    rdi = t83;

    // 0x1813b76e6: xor rdx, rdi
    rdx = t84;

    // 0x1813b76f3: xor r9, rdi
    r9 = t85;

    // 0x1813b76f6: imul r9, rdi
    r9 = t86;

    // 0x1813b76fa: mov rcx, r9
    rcx = v4769;

    // 0x1813b76fd: shr rcx, 0x3c
    rcx = t87;

    // 0x1813b7701: mov rsi, r9
    rsi = v4769;

    // 0x1813b7704: shr rsi, 0x20
    rsi = t88;

    // 0x1813b7708: shr rsi, cl
    rsi = t89;

    // 0x1813b770b: xor rsi, r9
    rsi = t90;

    // 0x1813b770e: imul rsi, rdi
    rsi = t91;

    // 0x1813b7712: xor rsi, rax
    rsi = t92;

    // 0x1813b771f: mov r9, r10
    r9 = v4695;

    // 0x1813b7722: mov r14, r10
    r14 = v4695;

    // 0x1813b7725: xor r9, rdi
    r9 = t93;

    // 0x1813b7728: imul r9, rdi
    r9 = t94;

    // 0x1813b772c: mov rcx, r9
    rcx = v4829;

    // 0x1813b772f: shr rcx, 0x3c
    rcx = t95;

    // 0x1813b7733: mov r11, r9
    r11 = v4829;

    // 0x1813b7736: shr r11, 0x20
    r11 = t96;

    // 0x1813b773a: shr r11, cl
    r11 = t97;

    // 0x1813b7747: xor rcx, rsi
    rcx = t98;

    // 0x1813b774a: or rcx, rdx
    rcx = t99;

    // 0x1813b774d: xor r11, r9
    r11 = t100;

    // 0x1813b7750: imul r11, rdi
    r11 = t101;

    // 0x1813b7754: xor r11, rax
    r11 = t102;

    // 0x1813b7761: xor rdx, r11
    rdx = t103;

    // 0x1813b7764: mov r10, r15
    r10 = v3735;

    // 0x1813b776e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2888;

    // 0x1813b777f: sub r12, r13
    r12 = v4925;

    // 0x1813b778f: or rdx, rcx
    rdx = t104;

    // 0x1813b7792: sete sil
    rsi = t105;

    // 0x1813b77a0: mov rdi, r14
    rdi = v4820;

    // 0x1813b77a3: xor rdi, rdx
    rdi = t106;

    // 0x1813b77a6: imul rdi, rdx
    rdi = t107;

    // 0x1813b77aa: mov rcx, rdi
    rcx = v4979;

    // 0x1813b77ad: shr rcx, 0x3c
    rcx = t108;

    // 0x1813b77b1: mov r8, rdi
    r8 = v4979;

    // 0x1813b77b4: shr r8, 0x20
    r8 = t109;

    // 0x1813b77b8: shr r8, cl
    r8 = t110;

    // 0x1813b77c2: xor r8, rdi
    r8 = t111;

    // 0x1813b77c5: imul r8, rdx
    r8 = t112;

    // 0x1813b77c9: xor r8, rax
    r8 = t113;

    // 0x1813b77d0: mov rax, r8
    rax = v5037;

    // 0x1813b77d3: sub rax, r13
    rax = v5055;

    // 0x1813b77d6: sub rax, r12
    rax = v5057;

    // 0x1813b77e3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3544;

    // 0x1813b77e7: mov rbx, r8
    rbx = v5075;

    // 0x1813b77ea: xor rbx, rsi
    rbx = t114;

    // 0x1813b77ed: imul rbx, rsi
    rbx = t115;

    // 0x1813b77f1: mov rcx, rbx
    rcx = v5086;

    // 0x1813b77f4: shr rcx, 0x3c
    rcx = t116;

    // 0x1813b77f8: mov rdx, rbx
    rdx = v5086;

    // 0x1813b77fb: shr rdx, 0x20
    rdx = t117;

    // 0x1813b77ff: shr rdx, cl
    rdx = t118;

    // 0x1813b780c: add r11, rax
    r11 = t119;

    // 0x1813b780f: xor rdx, rbx
    rdx = t120;

    // 0x1813b7812: imul rdx, rsi
    rdx = t121;

    // 0x1813b7820: mov rbx, r8
    rbx = v5075;

    // 0x1813b7823: xor rbx, rsi
    rbx = t122;

    // 0x1813b7826: imul rbx, rsi
    rbx = t123;

    // 0x1813b782a: mov rcx, rbx
    rcx = v5147;

    // 0x1813b782d: shr rcx, 0x3c
    rcx = t124;

    // 0x1813b7831: mov rdi, rbx
    rdi = v5147;

    // 0x1813b7834: shr rdi, 0x20
    rdi = t125;

    // 0x1813b7838: shr rdi, cl
    rdi = t126;

    // 0x1813b783b: xor rdi, rbx
    rdi = t127;

    // 0x1813b783e: imul rdi, rsi
    rdi = t128;

    // 0x1813b7842: xor rdx, rdi
    rdx = t129;

    // 0x1813b784f: xor rbx, rdx
    rbx = t130;

    // 0x1813b785c: mov rsi, r8
    rsi = v5075;

    // 0x1813b785f: xor rsi, rdx
    rsi = t131;

    // 0x1813b7862: imul rsi, rdx
    rsi = t132;

    // 0x1813b7866: mov rcx, rsi
    rcx = v5214;

    // 0x1813b7869: shr rcx, 0x3c
    rcx = t133;

    // 0x1813b786d: mov r14, rsi
    r14 = v5214;

    // 0x1813b7870: shr r14, 0x20
    r14 = t134;

    // 0x1813b7874: shr r14, cl
    r14 = t135;

    // 0x1813b7877: xor r14, rsi
    r14 = t136;

    // 0x1813b787a: imul r14, rdx
    r14 = t137;

    // 0x1813b787e: xor r14, rdi
    r14 = t138;

    // 0x1813b788b: xor rcx, r14
    rcx = t139;

    // 0x1813b7895: mov r10, qword ptr [rbp - 0x98]
    r10 = v3463;

    // 0x1813b78a3: add rdx, r13
    rdx = v4672;

    // 0x1813b78b0: sub rsi, rdx
    rsi = v5295;

    // 0x1813b78bb: mov r9, rax
    r9 = v5305;

    // 0x1813b78be: or rcx, rbx
    rcx = t140;

    // 0x1813b78c1: sete bl
    rbx = t141;

    // 0x1813b78ce: mov rax, r8
    rax = v5075;

    // 0x1813b78d1: xor rax, r14
    rax = t142;

    // 0x1813b78d4: imul rax, r14
    rax = t143;

    // 0x1813b78d8: mov rcx, rax
    rcx = v5333;

    // 0x1813b78db: shr rcx, 0x3c
    rcx = t144;

    // 0x1813b78df: mov r15, rax
    r15 = v5333;

    // 0x1813b78e2: shr r15, 0x20
    r15 = t145;

    // 0x1813b78e6: shr r15, cl
    r15 = t146;

    // 0x1813b78e9: and bl, r10b
    rbx = t147;

    // 0x1813b78ec: xor r15, rax
    r15 = t148;

    // 0x1813b78ef: imul r15, r14
    r15 = t149;

    // 0x1813b78f3: xor r15, rdi
    r15 = t150;

    // 0x1813b7906: mov rax, qword ptr [rbp - 0x28]
    rax = v3709;

    // 0x1813b790a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3681;

    // 0x1813b790e: lea rax, [rax + rcx]
    rax = t151;

    // 0x1813b7912: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4026;

    // 0x1813b7919: mov r15, qword ptr [rcx + rax]
    r15 = v3465;

    // 0x1813b791d: sete r14b
    r14 = t152;

    // 0x1813b792b: xor r8, r10
    r8 = t153;

    // 0x1813b792e: imul r8, r10
    r8 = t154;

    // 0x1813b7932: mov rcx, r8
    rcx = v5425;

    // 0x1813b7935: shr rcx, 0x3c
    rcx = t155;

    // 0x1813b7939: mov rax, r8
    rax = v5425;

    // 0x1813b793c: shr rax, 0x20
    rax = t156;

    // 0x1813b7940: shr rax, cl
    rax = t157;

    // 0x1813b7949: xor rax, r8
    rax = t158;

    // 0x1813b794c: imul rax, r10
    rax = t159;

    // 0x1813b7950: xor rax, rdi
    rax = t160;

    // 0x1813b7953: mov rcx, rax
    rcx = v5474;

    // 0x1813b7956: sub rcx, r13
    rcx = v5481;

    // 0x1813b7959: sub rcx, r12
    rcx = v5483;

    // 0x1813b795c: sub rcx, r11
    rcx = v5491;

    // 0x1813b795f: sub rcx, rsi
    rcx = v5499;

    // 0x1813b796c: add rdi, rcx
    rdi = t161;

    // 0x1813b796f: add rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x1813b7973: add rdx, rsi
    rdx = v5525;

    // 0x1813b7987: add rcx, rdi
    rcx = v5543;

    // 0x1813b798a: mov rdi, rcx
    rdi = v5555;

    // 0x1813b7991: mov r11, qword ptr [rbp - 0x58]
    r11 = v3735;

    // 0x1813b79a4: and ecx, dword ptr [rbp - 0x40]
    rcx = t162;

    // 0x1813b79a7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2818;

    // 0x1813b79ae: sub rcx, rdx
    rcx = t163;

    // 0x1813b79b1: mov rsi, r14
    rsi = v5456;

    // 0x1813b79b4: mov r8, r9
    r8 = v5311;

    // 0x1813b79bb: or rsi, r9
    rsi = v5311;

    // 0x1813b79c2: add rcx, rdx
    rcx = v5603;

    // 0x1813b79c5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4420;

    // 0x1813b79c9: or rdx, qword ptr [rbp - 0x88]
    rdx = t164;

    // 0x1813b79d9: mov r13, qword ptr [rbp - 0x70]
    r13 = v4935;

    // 0x1813b79dd: or r13, qword ptr [rbp - 0x10]
    r13 = v5008;

    // 0x1813b79e8: or rdx, qword ptr [rbp - 0x90]
    rdx = t165;

    // 0x1813b79ef: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1813b79fc: setne cl
    rcx = t166;

    // 0x1813b7a19: or cl, r9b
    rcx = t167;

    // 0x1813b7a1c: and cl, bl
    rcx = t168;

    // 0x1813b7a1e: mov rdi, r13
    rdi = v5679;

    // 0x1813b7a21: or rdi, r8
    rdi = v5615;

    // 0x1813b7a24: movzx r9d, cl
    r9 = t169;

    // 0x1813b7a28: or rdi, r9
    rdi = v5772;

    // 0x1813b7a2b: or r9, r13
    r9 = v5772;

    // 0x1813b7a2e: mov rcx, qword ptr [rbp - 0x38]
    rcx = t170;

    // 0x1813b7a32: imul rcx, r9
    rcx = t171;

    // 0x1813b7a36: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2982;

    // 0x1813b7a3d: xor rdx, rbx
    rdx = t172;

    // 0x1813b7a40: sub rdx, r15
    rdx = t173;

    // 0x1813b7a43: sub rdx, rcx
    rdx = t174;

    // 0x1813b7a46: add rcx, r15
    rcx = t175;

    // 0x1813b7a4d: add rdx, rcx
    rdx = v5819;

    // 0x1813b7a55: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2969;

    // 0x1813b7a5c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3034;

    // 0x1813b7a63: sub r10, rdx
    r10 = t176;

    // 0x1813b7a66: imul r10, r9
    r10 = t177;

    // 0x1813b7a77: sub rcx, rdx
    rcx = t178;

    // 0x1813b7a7a: add rdx, r10
    rdx = t179;

    // 0x1813b7a7d: sub rcx, r10
    rcx = t180;

    // 0x1813b7a8a: add r10, rcx
    r10 = t181;

    // 0x1813b7a91: add r10, rdx
    r10 = v5883;

    // 0x1813b7a9c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3544;

    // 0x1813b7aa0: mov rdx, r8
    rdx = v5932;

    // 0x1813b7aa3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3021;

    // 0x1813b7aaa: sub rdx, rcx
    rdx = t182;

    // 0x1813b7ab1: add rdx, rcx
    rdx = v5936;

    // 0x1813b7ab4: sub rcx, rbx
    rcx = t183;

    // 0x1813b7abb: add rcx, rbx
    rcx = v5794;

    // 0x1813b7adc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3049;

    // 0x1813b7ae0: mov r11, rbx
    r11 = v6015;

    // 0x1813b7ae3: shr r11, cl
    r11 = t184;

    // 0x1813b7ae6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3008;

    // 0x1813b7aed: sub r11, rcx
    r11 = t185;

    // 0x1813b7af4: add r11, rcx
    r11 = v6026;

    // 0x1813b7b07: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2844;

    // 0x1813b7b0e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3062;

    // 0x1813b7b15: sub rcx, rdx
    rcx = v6070;

    // 0x1813b7b18: or rdi, r14
    rdi = v5774;

    // 0x1813b7b1b: imul rdi, rcx
    rdi = t186;

    // 0x1813b7b1f: add rdi, rdx
    rdi = v6089;

    // 0x1813b7b2a: mov rdx, rbx
    rdx = v6015;

    // 0x1813b7b2d: sub rdx, r8
    rdx = t187;

    // 0x1813b7b30: imul rdx, r9
    rdx = t188;

    // 0x1813b7b34: sub r15, r8
    r15 = t189;

    // 0x1813b7b37: sub r15, rdx
    r15 = t190;

    // 0x1813b7b3e: add r15, rdx
    r15 = v6122;

    // 0x1813b7b41: add r15, r8
    r15 = t191;

    // 0x1813b7b56: add rcx, qword ptr [rbp - 0x20]
    rcx = t192;

    // 0x1813b7b5a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4500;

    // 0x1813b7b65: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x1813b7b6c: sub r10, rcx
    r10 = v6191;

    // 0x1813b7b80: add rdx, rcx
    rdx = v6185;

    // 0x1813b7b83: sub rax, rdx
    rax = v5474;

    // 0x1813b7b90: add rcx, rax
    rcx = t193;

    // 0x1813b7b93: add rdx, rsi
    rdx = v6189;

    // 0x1813b7ba7: add rax, rcx
    rax = v6257;

    // 0x1813b7bbc: add rax, qword ptr [rbp - 0x68]
    rax = t194;

    // 0x1813b7bc5: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2831;

    // 0x1813b7bcc: mov rdx, rsi
    rdx = v6189;

    // 0x1813b7bdf: add rcx, rax
    rcx = v6316;

    // 0x1813b7bf4: mov rax, qword ptr [rbp - 0xb0]
    rax = v4127;

    // 0x1813b7c17: add rdx, rsi
    rdx = v6357;

    // 0x1813b7c1f: sub rsi, rdx
    rsi = v6353;

    // 0x1813b7c2c: add rdi, rsi
    rdi = v6379;

    // 0x1813b7c33: sub rsi, rdi
    rsi = v6371;

    // 0x1813b7c40: add rax, rsi
    rax = v6401;

    // 0x1813b7c47: sub rsi, rax
    rsi = v6393;

    // 0x1813b7c54: add r9, rsi
    r9 = v6423;

    // 0x1813b7c5c: sub rsi, r9
    rsi = v6415;

    // 0x1813b7c69: add r10, rsi
    r10 = v6445;

    // 0x1813b7c70: add rcx, r11
    rcx = v6302;

    // 0x1813b7c73: add rcx, rdx
    rcx = v6459;

    // 0x1813b7c76: add rcx, rdi
    rcx = v6467;

    // 0x1813b7c79: add rcx, rax
    rcx = v6475;

    // 0x1813b7c7c: add rcx, r9
    rcx = v6483;

    // 0x1813b7c7f: add rcx, r10
    rcx = v6491;

    // 0x1813b7c9a: pop rbp
    rbp = v2057;

    // 0x1816a7eda: mov rbp, rsp
    rbp = v6538;

    // 0x1816a7ee4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816a7ef1: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6269;

    // 0x1816a7f14: mov rcx, r15
    rcx = v6588;

    // 0x1816a7f86: or rdi, r13
    rdi = v6712;

    // 0x1816a7f89: imul r8, rdi
    r8 = v6608;

    // 0x1816a7f9a: mov rdx, rax
    rdx = v6560;

    // 0x1816a7f9d: mov r10, rax
    r10 = v6560;

    // 0x1816a7fa0: xor r10, r9
    r10 = t195;

    // 0x1816a7fa3: imul r10, r9
    r10 = t196;

    // 0x1816a7fa7: mov rcx, r10
    rcx = v6757;

    // 0x1816a7faa: shr rcx, 0x3c
    rcx = t197;

    // 0x1816a7fae: mov r11, r10
    r11 = v6757;

    // 0x1816a7fb1: shr r11, 0x20
    r11 = t198;

    // 0x1816a7fb5: shr r11, cl
    r11 = t199;

    // 0x1816a7fbb: xor r11, r10
    r11 = t200;

    // 0x1816a7fbe: imul r11, r9
    r11 = t201;

    // 0x1816a7fcc: mov r9, rax
    r9 = v6560;

    // 0x1816a7fcf: xor r9, r8
    r9 = t202;

    // 0x1816a7fd2: imul r9, r8
    r9 = t203;

    // 0x1816a7fd6: mov rcx, r9
    rcx = v6816;

    // 0x1816a7fd9: shr rcx, 0x3c
    rcx = t204;

    // 0x1816a7fdd: mov r10, r9
    r10 = v6816;

    // 0x1816a7fe0: shr r10, 0x20
    r10 = t205;

    // 0x1816a7fe4: shr r10, cl
    r10 = t206;

    // 0x1816a7fe7: xor r10, r9
    r10 = t207;

    // 0x1816a7fea: imul r10, r8
    r10 = t208;

    // 0x1816a7fee: xor r10, r11
    r10 = t209;

    // 0x1816a7ff1: mov rbx, r11
    rbx = v6801;

    // 0x1816a7ffe: xor r8, r10
    r8 = t210;

    // 0x1816a800b: mov r10, rax
    r10 = v6560;

    // 0x1816a8012: xor r10, r9
    r10 = t211;

    // 0x1816a8015: imul r10, r9
    r10 = t212;

    // 0x1816a8019: mov rcx, r10
    rcx = v6896;

    // 0x1816a801c: shr rcx, 0x3c
    rcx = t213;

    // 0x1816a8020: mov r11, r10
    r11 = v6896;

    // 0x1816a8023: shr r11, 0x20
    r11 = t214;

    // 0x1816a8027: shr r11, cl
    r11 = t215;

    // 0x1816a802a: xor r11, r10
    r11 = t216;

    // 0x1816a802d: imul r11, r9
    r11 = t217;

    // 0x1816a8031: xor r11, rbx
    r11 = t218;

    // 0x1816a8034: mov rax, rbx
    rax = v6863;

    // 0x1816a8045: xor rcx, r11
    rcx = t219;

    // 0x1816a804a: or rcx, r8
    rcx = t220;

    // 0x1816a804d: sete bl
    rbx = t221;

    // 0x1816a805a: xor rdx, r8
    rdx = t222;

    // 0x1816a805d: imul rdx, r8
    rdx = t223;

    // 0x1816a8061: mov rcx, rdx
    rcx = v6990;

    // 0x1816a8064: shr rcx, 0x3c
    rcx = t224;

    // 0x1816a8068: mov r10, rdx
    r10 = v6990;

    // 0x1816a806b: shr r10, 0x20
    r10 = t225;

    // 0x1816a806f: shr r10, cl
    r10 = t226;

    // 0x1816a8072: xor r10, rdx
    r10 = t227;

    // 0x1816a8075: imul r10, r8
    r10 = t228;

    // 0x1816a8079: xor r10, rax
    r10 = t229;

    // 0x1816a808f: sete r8b
    r8 = t230;

    // 0x1816a8093: and r8d, ebx
    r8 = t231;

    // 0x1816a80a7: imul rcx, r8
    rcx = t232;

    // 0x1816a80ab: add rcx, qword ptr [r12 + 0x50]
    rcx = t233;

    // 0x1816a80b7: mov rcx, qword ptr [r12]
    rcx = v5563;

    // 0x1816a80c2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v5639;

    // 0x1816a80cb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5831;

    // 0x1816a80d4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5913;

    // 0x1816a80e0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v5970;

    // 0x1816a80ef: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816a80fb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1816a8103: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6040;

    // 0x1816a8112: mov rax, qword ptr [r12 + 0xf0]
    rax = v5950;

    // 0x1816a811e: mov r9, qword ptr [r12 + 0x120]
    r9 = v6093;

    // 0x1816a8126: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816a8132: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1816a8141: mov rcx, qword ptr [r12 + 0x178]
    rcx = v6154;

    // 0x1816a815e: mov rcx, rdi
    rcx = v6725;

    // 0x1816a8161: imul rcx, r15
    rcx = v6588;

    // 0x1816a817a: mov rax, qword ptr [rbp - 8]
    rax = v6564;

    // 0x1816a8191: imul rsi, rdi
    rsi = v7304;

    // 0x1816a81b6: mov rdx, r10
    rdx = v7173;

    // 0x1816a81e3: mov r8, qword ptr [rbp - 0x10]
    r8 = v6682;

    // 0x1816a81eb: sub rcx, rsi
    rcx = v7393;

    // 0x1816a81fb: mov rcx, r9
    rcx = v7201;

    // 0x1816a81fe: mov r14, r9
    r14 = v7201;

    // 0x1816a8201: sub rcx, rdi
    rcx = t234;

    // 0x1816a8208: mov rcx, qword ptr [rcx + rdi]
    rcx = v6562;

    // 0x1816a8213: add rsi, rdi
    rsi = v7356;

    // 0x1816a821a: mov rbx, r13
    rbx = v6663;

    // 0x1816a821d: mov r9, qword ptr [rdx + rsi]
    r9 = v6562;

    // 0x1816a8245: mov r13, rax
    r13 = v7285;

    // 0x1816a824c: mov rcx, rdi
    rcx = v7356;

    // 0x1816a824f: mov r15, r10
    r15 = v7173;

    // 0x1816a8259: mov rdx, rcx
    rdx = v7526;

    // 0x1816a825c: mov r10, rcx
    r10 = v7526;

    // 0x1816a826f: mov rdx, rcx
    rdx = v7548;

    // 0x1816a828a: sub rsi, rdx
    rsi = v7582;

    // 0x1816a829a: sub rcx, rdx
    rcx = v7548;

    // 0x1816a82a0: add r12, rdx
    r12 = v7616;

    // 0x1816a82a7: sub rcx, rdi
    rcx = v7608;

    // 0x1816a82aa: add r12, rdi
    r12 = v7624;

    // 0x1816a82b1: mov r8, rbx
    r8 = v7466;

    // 0x1816a82b8: add r12, rcx
    r12 = v7644;

    // 0x1816a82bb: mov rcx, r9
    rcx = v7468;

    // 0x1816a82be: mov rdi, r14
    rdi = v7427;

    // 0x1816a82c8: or rcx, r14
    rcx = t235;

    // 0x1816a82cb: lea r15, [r9 + r14]
    r15 = t236;

    // 0x1816a82d3: mov rdx, r15
    rdx = v7699;

    // 0x1816a82d6: sub r15, rcx
    r15 = t237;

    // 0x1816a82d9: mov r14, qword ptr [rbp - 0x98]
    r14 = v6562;

    // 0x1816a82e0: and r14, qword ptr [rbp - 0x20]
    r14 = t238;

    // 0x1816a82ee: mov rcx, rdi
    rcx = v7679;

    // 0x1816a82f1: and rcx, rax
    rcx = t239;

    // 0x1816a82f4: and rdx, rax
    rdx = t240;

    // 0x1816a82fb: shr rdi, 0x23
    rdi = t241;

    // 0x1816a8302: or ebx, edi
    rbx = t242;

    // 0x1816a8307: adc r9d, edi
    r9 = t243;

    // 0x1816a830a: and r15, rax
    r15 = t244;

    // 0x1816a8310: sbb r9d, ebx
    r9 = t245;

    // 0x1816a8313: shl r9, 0x23
    r9 = t246;

    // 0x1816a8317: sub r15, r14
    r15 = t247;

    // 0x1816a8321: add r15, r9
    r15 = t248;

    // 0x1816a8348: mov rax, rcx
    rax = v7878;

    // 0x1816a835f: sub rdx, rax
    rdx = v7901;

    // 0x1816a836f: sub rcx, rax
    rcx = v7878;

    // 0x1816a8372: mov r9, qword ptr [rbp - 0x68]
    r9 = v7173;

    // 0x1816a8376: mov rdx, rdi
    rdx = v7861;

    // 0x1816a837c: add rdx, rax
    rdx = v7939;

    // 0x1816a837f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6682;

    // 0x1816a8387: sub rcx, rsi
    rcx = v7927;

    // 0x1816a838a: add rdx, rsi
    rdx = v7947;

    // 0x1816a8391: add rdx, rcx
    rdx = v7969;

    // 0x1816a83be: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6560;

    // 0x1816a83c2: or eax, edx
    rax = t249;

    // 0x1816a83c4: lea r9d, [rcx + rdx]
    r9 = t250;

    // 0x1816a83c8: mov rsi, rdx
    rsi = v8040;

    // 0x1816a83cb: mov rdx, rcx
    rdx = v8030;

    // 0x1816a83ce: mov ecx, r9d
    rcx = t250;

    // 0x1816a83d1: sub r9d, eax
    r9 = t251;

    // 0x1816a83d8: add r15, r14
    r15 = v7724;

    // 0x1816a83e1: mov rax, rdx
    rax = v8055;

    // 0x1816a83e7: and ecx, r8d
    rcx = t252;

    // 0x1816a83ea: and r9d, r8d
    r9 = t253;

    // 0x1816a83ed: mov rbx, rsi
    rbx = v8053;

    // 0x1816a83f0: mov r11, rsi
    r11 = v8053;

    // 0x1816a83f3: shr rbx, 0x18
    rbx = t254;

    // 0x1816a83f7: mov rdi, rax
    rdi = v8082;

    // 0x1816a83fa: mov r13, rax
    r13 = v8082;

    // 0x1816a840e: lea r10d, [rdi + rbx]
    r10 = t255;

    // 0x1816a8412: or edi, ebx
    rdi = t256;

    // 0x1816a8418: seta sil
    rsi = t257;

    // 0x1816a8421: seta dl
    rdx = t258;

    // 0x1816a8424: add r10d, esi
    r10 = t259;

    // 0x1816a8427: mov ecx, r10d
    rcx = t259;

    // 0x1816a842a: and ecx, r8d
    rcx = t260;

    // 0x1816a842d: sub r10d, edi
    r10 = t261;

    // 0x1816a8430: sub r10d, edx
    r10 = t262;

    // 0x1816a8433: and r8d, r10d
    r8 = t263;

    // 0x1816a8436: shl r10, 0x18
    r10 = t264;

    // 0x1816a843a: or r9, r10
    r9 = t265;

    // 0x1816a843d: mov r10, r11
    r10 = v8109;

    // 0x1816a8440: shr r10, 0x30
    r10 = t266;

    // 0x1816a844b: or r11d, r10d
    r11 = t267;

    // 0x1816a8453: seta al
    rax = t268;

    // 0x1816a8456: add ebx, esi
    rbx = t269;

    // 0x1816a8461: sete r14b
    r14 = t270;

    // 0x1816a8465: and r14d, esi
    r14 = t271;

    // 0x1816a8468: or r14d, eax
    r14 = t272;

    // 0x1816a8470: seta al
    rax = t273;

    // 0x1816a8481: add edi, edx
    rdi = t274;

    // 0x1816a8483: neg edi
    rdi = t275;

    // 0x1816a848d: sete cl
    rcx = t276;

    // 0x1816a8490: and ecx, edx
    rcx = t277;

    // 0x1816a8492: or ecx, eax
    rcx = t278;

    // 0x1816a8494: add ecx, r11d
    rcx = t279;

    // 0x1816a8497: add r13d, r10d
    r13 = t280;

    // 0x1816a849a: add r13d, r14d
    r13 = t281;

    // 0x1816a849d: sub r13d, ecx
    r13 = t282;

    // 0x1816a84aa: and rdx, r9
    rdx = t283;

    // 0x1816a84ad: shl r13, 0x30
    r13 = t284;

    // 0x1816a84b1: or rdx, r13
    rdx = t285;

    // 0x1816a84be: mov r14, qword ptr [rbp - 8]
    r14 = v6564;

    // 0x1816a84e1: mov rax, rdi
    rax = v8508;

    // 0x1816a84e4: mov r8, qword ptr [rbp - 0x18]
    r8 = v6560;

    // 0x1816a84e8: or rax, r8
    rax = t286;

    // 0x1816a84eb: lea rcx, [rdi + r8]
    rcx = t287;

    // 0x1816a84ef: mov rsi, rcx
    rsi = v8538;

    // 0x1816a84f2: sub rcx, rax
    rcx = t288;

    // 0x1816a84f5: mov rax, rdi
    rax = v8508;

    // 0x1816a8505: and rsi, r10
    rsi = t289;

    // 0x1816a8508: mov r9, r8
    r9 = v8529;

    // 0x1816a850b: shr r9, 0x23
    r9 = t290;

    // 0x1816a8515: or ebx, r9d
    rbx = t291;

    // 0x1816a851b: adc edi, r9d
    rdi = t292;

    // 0x1816a851e: and rcx, r10
    rcx = t293;

    // 0x1816a8524: sbb edi, ebx
    rdi = t294;

    // 0x1816a8526: shl rdi, 0x23
    rdi = t295;

    // 0x1816a852a: or rdi, rcx
    rdi = t296;

    // 0x1816a852d: sub rdi, rdx
    rdi = t297;

    // 0x1816a8530: mov r15, qword ptr [rbp - 0x10]
    r15 = v6682;

    // 0x1816a8538: add rdi, rdx
    rdi = v8469;

    // 0x1816a8545: mov rdx, r8
    rdx = v8529;

    // 0x1816a8548: xor rdx, rax
    rdx = t298;

    // 0x1816a854b: imul rdx, rax
    rdx = t299;

    // 0x1816a854f: mov rcx, rdx
    rcx = v8682;

    // 0x1816a8552: shr rcx, 0x3c
    rcx = t300;

    // 0x1816a8556: mov rsi, rdx
    rsi = v8682;

    // 0x1816a8559: shr rsi, 0x20
    rsi = t301;

    // 0x1816a855d: shr rsi, cl
    rsi = t302;

    // 0x1816a8560: xor rsi, rdx
    rsi = t303;

    // 0x1816a8563: mov r10, rsi
    r10 = v8711;

    // 0x1816a8570: mov r9, r8
    r9 = v8529;

    // 0x1816a8573: xor r9, rsi
    r9 = t304;

    // 0x1816a8576: imul r9, rsi
    r9 = t305;

    // 0x1816a857a: mov rcx, r9
    rcx = v8731;

    // 0x1816a857d: shr rcx, 0x3c
    rcx = t306;

    // 0x1816a8581: mov rdx, r9
    rdx = v8731;

    // 0x1816a8584: shr rdx, 0x20
    rdx = t307;

    // 0x1816a8588: shr rdx, cl
    rdx = t308;

    // 0x1816a858b: imul r10, rax
    r10 = t309;

    // 0x1816a858f: xor r10, qword ptr [rbp - 0x28]
    r10 = t310;

    // 0x1816a8593: mov r11, r10
    r11 = v8764;

    // 0x1816a859d: xor rdx, r9
    rdx = t311;

    // 0x1816a85a0: imul rdx, rsi
    rdx = t312;

    // 0x1816a85ae: mov r9, r8
    r9 = v8529;

    // 0x1816a85b1: xor r9, rsi
    r9 = t313;

    // 0x1816a85b4: imul r9, rsi
    r9 = t314;

    // 0x1816a85b8: mov rcx, r9
    rcx = v8806;

    // 0x1816a85bb: shr rcx, 0x3c
    rcx = t315;

    // 0x1816a85bf: mov rax, r9
    rax = v8806;

    // 0x1816a85c2: shr rax, 0x20
    rax = t316;

    // 0x1816a85c6: shr rax, cl
    rax = t317;

    // 0x1816a85c9: xor rax, r9
    rax = t318;

    // 0x1816a85cc: imul rax, rsi
    rax = t319;

    // 0x1816a85d0: xor rdx, rax
    rdx = t320;

    // 0x1816a85dd: mov r9, r8
    r9 = v8529;

    // 0x1816a85e0: xor r9, rsi
    r9 = t321;

    // 0x1816a85e3: imul r9, rsi
    r9 = t322;

    // 0x1816a85e7: mov rcx, r9
    rcx = v8864;

    // 0x1816a85ea: shr rcx, 0x3c
    rcx = t323;

    // 0x1816a85ee: mov r10, r9
    r10 = v8864;

    // 0x1816a85f1: shr r10, 0x20
    r10 = t324;

    // 0x1816a85f5: shr r10, cl
    r10 = t325;

    // 0x1816a8602: xor rcx, rdx
    rcx = t326;

    // 0x1816a8605: xor r10, r9
    r10 = t327;

    // 0x1816a8608: imul r10, rsi
    r10 = t328;

    // 0x1816a860c: xor r10, rax
    r10 = t329;

    // 0x1816a8619: xor r9, r10
    r9 = t330;

    // 0x1816a861c: or r9, rcx
    r9 = t331;

    // 0x1816a8629: mov rsi, r8
    rsi = v8529;

    // 0x1816a862c: xor rsi, rdx
    rsi = t332;

    // 0x1816a862f: imul rsi, rdx
    rsi = t333;

    // 0x1816a8633: mov rcx, rsi
    rcx = v8947;

    // 0x1816a8636: shr rcx, 0x3c
    rcx = t334;

    // 0x1816a863a: mov r10, rsi
    r10 = v8947;

    // 0x1816a863d: shr r10, 0x20
    r10 = t335;

    // 0x1816a8641: shr r10, cl
    r10 = t336;

    // 0x1816a8644: xor r10, rsi
    r10 = t337;

    // 0x1816a8647: imul r10, rdx
    r10 = t338;

    // 0x1816a864b: xor r10, rax
    r10 = t339;

    // 0x1816a8658: xor rcx, r10
    rcx = t340;

    // 0x1816a8665: add rsi, r11
    rsi = t341;

    // 0x1816a8668: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t342;

    // 0x1816a8673: mov r12, r14
    r12 = v8478;

    // 0x1816a8676: mov r11, qword ptr [rbp - 0x50]
    r11 = v7509;

    // 0x1816a868b: sub rdx, rsi
    rdx = t343;

    // 0x1816a8692: or rcx, r9
    rcx = t344;

    // 0x1816a869a: sete cl
    rcx = t345;

    // 0x1816a86a0: mov rbx, rcx
    rbx = v9066;

    // 0x1816a86b1: xor r8, r9
    r8 = t346;

    // 0x1816a86b4: imul r8, r9
    r8 = t347;

    // 0x1816a86b8: mov rcx, r8
    rcx = v9095;

    // 0x1816a86bb: shr rcx, 0x3c
    rcx = t348;

    // 0x1816a86bf: mov r10, r8
    r10 = v9095;

    // 0x1816a86c2: shr r10, 0x20
    r10 = t349;

    // 0x1816a86c6: shr r10, cl
    r10 = t350;

    // 0x1816a86c9: xor r10, r8
    r10 = t351;

    // 0x1816a86cc: imul r10, r9
    r10 = t352;

    // 0x1816a86d0: xor r10, rax
    r10 = t353;

    // 0x1816a86d3: add rdx, rsi
    rdx = v9013;

    // 0x1816a86d6: sub r10, rdx
    r10 = t354;

    // 0x1816a86e3: add r11, r10
    r11 = t355;

    // 0x1816a86ea: add r11, rdx
    r11 = v9142;

    // 0x1816a86f7: mov rax, qword ptr [rbp - 0xa8]
    rax = v7216;

    // 0x1816a86fe: mov r9, rax
    r9 = v9182;

    // 0x1816a8701: xor r9, rdx
    r9 = v9180;

    // 0x1816a8708: mov rcx, r9
    rcx = v9193;

    // 0x1816a870f: mov rsi, r9
    rsi = v9193;

    // 0x1816a8723: mov rbx, rax
    rbx = v9182;

    // 0x1816a8726: mov r14, rax
    r14 = v9182;

    // 0x1816a8729: xor rbx, r10
    rbx = v9222;

    // 0x1816a8730: mov rcx, rbx
    rcx = v9235;

    // 0x1816a8737: mov rax, rbx
    rax = v9235;

    // 0x1816a8769: mov r9, r14
    r9 = v9226;

    // 0x1816a876c: xor r9, rsi
    r9 = v9302;

    // 0x1816a8773: mov rcx, r9
    rcx = v9313;

    // 0x1816a877a: mov r10, r9
    r10 = v9313;

    // 0x1816a879e: mov r10, r15
    r10 = v8657;

    // 0x1816a87a4: mov rbx, r11
    rbx = v9172;

    // 0x1816a87a7: neg rbx
    rbx = t356;

    // 0x1816a87b4: sub r8, r11
    r8 = t357;

    // 0x1816a87d6: mov r10, r14
    r10 = v9226;

    // 0x1816a87d9: mov r15, r14
    r15 = v9226;

    // 0x1816a87dc: xor r10, r9
    r10 = v9433;

    // 0x1816a87e3: mov rcx, r10
    rcx = v9446;

    // 0x1816a87ea: mov r14, r10
    r14 = v9446;

    // 0x1816a881b: mov r14, r9
    r14 = v9509;

    // 0x1816a882c: mov r9, r15
    r9 = v9437;

    // 0x1816a882f: xor r9, rdx
    r9 = v9529;

    // 0x1816a8836: mov rcx, r9
    rcx = v9540;

    // 0x1816a883d: mov r10, r9
    r10 = v9540;

    // 0x1816a885e: mov r9, rbx
    r9 = v9382;

    // 0x1816a8861: sub r9, r8
    r9 = v9597;

    // 0x1816a8864: add rsi, r9
    rsi = t358;

    // 0x1816a886b: add r8, rsi
    r8 = v9615;

    // 0x1816a8875: sub rbx, r8
    rbx = v9382;

    // 0x1816a8882: mov r12, qword ptr [rbp - 0x60]
    r12 = v7468;

    // 0x1816a8886: mov r14, r12
    r14 = v9648;

    // 0x1816a8890: mov rcx, r14
    rcx = v9659;

    // 0x1816a8897: mov r13, r14
    r13 = v9659;

    // 0x1816a88ab: add r8, rbx
    r8 = t359;

    // 0x1816a88bf: mov rbx, r12
    rbx = v9648;

    // 0x1816a88c9: mov rcx, rbx
    rcx = v9720;

    // 0x1816a88d0: mov r14, rbx
    r14 = v9720;

    // 0x1816a88fb: mov r14, r12
    r14 = v9648;

    // 0x1816a8905: mov rcx, r14
    rcx = v9787;

    // 0x1816a890c: mov r15, r14
    r15 = v9787;

    // 0x1816a892d: mov rax, qword ptr [rbp - 8]
    rax = v6564;

    // 0x1816a8933: mov rax, qword ptr [rbp - 0x40]
    rax = v7466;

    // 0x1816a8957: mov r14, r12
    r14 = v9648;

    // 0x1816a895a: mov rdx, r12
    rdx = v9648;

    // 0x1816a8964: mov rcx, r14
    rcx = v9895;

    // 0x1816a896b: mov r15, r14
    r15 = v9895;

    // 0x1816a897f: mov r12, qword ptr [rbp - 0x58]
    r12 = v7981;

    // 0x1816a89ad: mov r14, rax
    r14 = v9980;

    // 0x1816a89c1: mov rcx, rdx
    rcx = v9998;

    // 0x1816a89c8: mov rbx, rdx
    rbx = v9998;

    // 0x1816a89dc: add rbx, r9
    rbx = t360;

    // 0x1816a89df: sub rbx, rsi
    rbx = v10045;

    // 0x1816a89e2: sub rbx, r8
    rbx = v10053;

    // 0x1816a89ef: add rax, rbx
    rax = t361;

    // 0x1816a89f2: add r11, qword ptr [rbp - 0xd0]
    r11 = t362;

    // 0x1816a89f9: add r11, qword ptr [rbp - 0xd8]
    r11 = v10079;

    // 0x1816a8a00: add r11, r8
    r11 = v10087;

    // 0x1816a8a0d: add rcx, r11
    rcx = t363;

    // 0x1816a8a10: mov rdi, rcx
    rdi = v10105;

    // 0x1816a8a13: mov rsi, qword ptr [rbp - 8]
    rsi = v6564;

    // 0x1816a8a1f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8082;

    // 0x1816a8a2d: add rdi, rax
    rdi = v10113;

    // 0x1816a8a3e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7108;

    // 0x1816a8a42: imul rax, rdi
    rax = t364;

    // 0x1816a8a46: sub rax, rdx
    rax = t365;

    // 0x1816a8a49: mov r9, qword ptr [rbp - 0x28]
    r9 = v9023;

    // 0x1816a8a51: add rax, rdx
    rax = v10136;

    // 0x1816a8a54: sub rdi, rax
    rdi = t366;

    // 0x1816a8a5e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8508;

    // 0x1816a8a65: mov rdx, rdi
    rdx = v10196;

    // 0x1816a8a68: mov r10, qword ptr [rbp - 0x50]
    r10 = v9066;

    // 0x1816a8a73: sub rsi, rdx
    rsi = v10237;

    // 0x1816a8a76: mov r15, qword ptr [rbp - 0x18]
    r15 = v9400;

    // 0x1816a8a82: mov r8, rsi
    r8 = v10255;

    // 0x1816a8a85: sub rdi, rcx
    rdi = v10196;

    // 0x1816a8a88: add rcx, rax
    rcx = v10188;

    // 0x1816a8a8b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7203;

    // 0x1816a8a8f: sub rsi, rax
    rsi = t367;

    // 0x1816a8a92: sub rsi, rdx
    rsi = v10281;

    // 0x1816a8a95: sub rsi, r8
    rsi = v10289;

    // 0x1816a8a98: mov rax, rdi
    rax = v10263;

    // 0x1816a8a9b: mov r11, qword ptr [rbp - 0x10]
    r11 = v9509;

    // 0x1816a8aa3: add rcx, rax
    rcx = v10271;

    // 0x1816a8aa6: sub rsi, rax
    rsi = v10297;

    // 0x1816a8aa9: sub rdi, rax
    rdi = v10263;

    // 0x1816a8aac: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9856;

    // 0x1816a8ab7: add rcx, rsi
    rcx = v10313;

    // 0x1816a8aba: mov rax, rdi
    rax = v10329;

    // 0x1816a8abd: sub rax, rsi
    rax = v10351;

    // 0x1816a8ac4: mov r12, r14
    r12 = v9987;

    // 0x1816a8acb: add rax, rcx
    rax = v10343;

    // 0x1816a8adc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7121;

    // 0x1816a8ae0: imul rcx, rdi
    rcx = t368;

    // 0x1816a8ae4: mov rax, qword ptr [rbp - 0x48]
    rax = v7160;

    // 0x1816a8ae8: sub rcx, rax
    rcx = t369;

    // 0x1816a8aef: mov r14, r9
    r14 = v10182;

    // 0x1816a8af2: add rax, rcx
    rax = v10405;

    // 0x1816a8af5: sub rdi, rax
    rdi = t370;

    // 0x1816a8af8: mov r8, rax
    r8 = v10421;

    // 0x1816a8afb: mov rdx, r10
    rdx = v10231;

    // 0x1816a8b02: add rcx, rdx
    rcx = v10441;

    // 0x1816a8b0c: mov r9, r15
    r9 = v10253;

    // 0x1816a8b13: sub rdi, rax
    rdi = v10429;

    // 0x1816a8b16: add rax, r8
    rax = v10437;

    // 0x1816a8b19: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7173;

    // 0x1816a8b1d: sub rsi, r8
    rsi = t371;

    // 0x1816a8b32: add rsi, r8
    rsi = t372;

    // 0x1816a8b35: sub rsi, rdx
    rsi = v10515;

    // 0x1816a8b38: sub rsi, rcx
    rsi = v10523;

    // 0x1816a8b3b: mov rcx, r11
    rcx = v10307;

    // 0x1816a8b3e: mov r8, r11
    r8 = v10307;

    // 0x1816a8b45: sub rsi, rcx
    rsi = v10531;

    // 0x1816a8b52: add rdx, rsi
    rdx = t373;

    // 0x1816a8b55: add rax, rcx
    rax = v10477;

    // 0x1816a8b58: mov rsi, rdi
    rsi = v10469;

    // 0x1816a8b5b: sub rsi, rcx
    rsi = v10573;

    // 0x1816a8b62: add rax, rdx
    rax = v10565;

    // 0x1816a8b65: sub rsi, rdx
    rsi = v10575;

    // 0x1816a8b6c: add rsi, rax
    rsi = v10587;

    // 0x1816a8b73: mov r11, qword ptr [rbp - 0x38]
    r11 = v7134;

    // 0x1816a8b77: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7147;

    // 0x1816a8b7e: sub r11, rcx
    r11 = t374;

    // 0x1816a8b81: mov rax, r10
    rax = v10231;

    // 0x1816a8b84: or rax, r14
    rax = v10419;

    // 0x1816a8b8f: mov r15, qword ptr [rbp - 0x20]
    r15 = v7188;

    // 0x1816a8b93: xor r15, rcx
    r15 = t375;

    // 0x1816a8b9a: add rcx, rax
    rcx = v10628;

    // 0x1816a8ba4: sub r15, rcx
    r15 = t376;

    // 0x1816a8bab: add rax, r15
    rax = v10709;

    // 0x1816a8bae: sub r11, rax
    r11 = v10630;

    // 0x1816a8bb1: mov rdx, r11
    rdx = v10721;

    // 0x1816a8bb8: mov r11, qword ptr [rbp - 0x60]
    r11 = v7468;

    // 0x1816a8bbf: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7229;

    // 0x1816a8bc6: and eax, ecx
    rax = t377;

    // 0x1816a8bc8: add eax, eax
    rax = t378;

    // 0x1816a8bca: lea r10d, [r11 + rcx]
    r10 = t379;

    // 0x1816a8bce: mov r9, r11
    r9 = v10742;

    // 0x1816a8bd1: mov rsi, rcx
    rsi = v10746;

    // 0x1816a8bd4: mov r14d, r10d
    r14 = t379;

    // 0x1816a8bd7: sub r10d, eax
    r10 = t380;

    // 0x1816a8bda: mov rax, r11
    rax = v10742;

    // 0x1816a8be1: mov rdi, rcx
    rdi = v10746;

    // 0x1816a8be4: shr rdi, 0x1b
    rdi = t381;

    // 0x1816a8be8: and edi, eax
    rdi = t382;

    // 0x1816a8bea: mov r11, rdx
    r11 = v10729;

    // 0x1816a8bfd: and r14d, r8d
    r14 = t383;

    // 0x1816a8c00: and r10d, r8d
    r10 = t384;

    // 0x1816a8c03: mov rdx, rsi
    rdx = v10770;

    // 0x1816a8c06: shr rdx, 0x1c
    rdx = t385;

    // 0x1816a8c0a: mov rax, r9
    rax = v10768;

    // 0x1816a8c16: add eax, edx
    rax = t386;

    // 0x1816a8c1e: seta r9b
    r9 = t387;

    // 0x1816a8c28: seta r13b
    r13 = t388;

    // 0x1816a8c2c: add eax, r9d
    rax = t389;

    // 0x1816a8c2f: mov r14d, eax
    r14 = t389;

    // 0x1816a8c32: sub eax, edi
    rax = t390;

    // 0x1816a8c34: sub eax, r13d
    rax = t391;

    // 0x1816a8c37: mov r12d, eax
    r12 = t391;

    // 0x1816a8c3a: shl rax, 0x1c
    rax = t392;

    // 0x1816a8c3e: or r10, rax
    r10 = t393;

    // 0x1816a8c41: mov r8, rsi
    r8 = v10770;

    // 0x1816a8c44: mov rcx, rsi
    rcx = v10770;

    // 0x1816a8c47: shr rcx, 0x37
    rcx = t394;

    // 0x1816a8c4b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7468;

    // 0x1816a8c4f: mov rax, rsi
    rax = v10968;

    // 0x1816a8c5d: and r14d, eax
    r14 = t395;

    // 0x1816a8c60: and r12d, eax
    r12 = t396;

    // 0x1816a8c63: shr r8, 0x38
    r8 = t397;

    // 0x1816a8c67: mov rax, rsi
    rax = v10968;

    // 0x1816a8c71: seta bl
    rbx = t398;

    // 0x1816a8c74: add edx, r9d
    rdx = t399;

    // 0x1816a8c7d: sete dl
    rdx = t400;

    // 0x1816a8c80: and r9b, dl
    r9 = t401;

    // 0x1816a8c83: or r9b, bl
    r9 = t402;

    // 0x1816a8c89: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5702;

    // 0x1816a8c90: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10147;

    // 0x1816a8c97: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10378;

    // 0x1816a8c9f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10607;

    // 0x1816a8ca7: seta dl
    rdx = t403;

    // 0x1816a8caa: add edi, r13d
    rdi = t404;

    // 0x1816a8cad: neg edi
    rdi = t405;

    // 0x1816a8cb5: sete bl
    rbx = t406;

    // 0x1816a8cb8: and r13b, bl
    r13 = t407;

    // 0x1816a8cbb: or r13b, dl
    r13 = t408;

    // 0x1816a8cbe: add r13b, cl
    r13 = t408;

    // 0x1816a8cc1: add al, r8b
    rax = t409;

    // 0x1816a8cc4: add al, r9b
    rax = t410;

    // 0x1816a8cc7: sub al, r13b
    rax = t411;

    // 0x1816a8cca: movzx eax, al
    rax = t412;

    // 0x1816a8ccd: shl rax, 0x38
    rax = t413;

    // 0x1816a8cdb: and r10, rdi
    r10 = t414;

    // 0x1816a8cde: or r10, rax
    r10 = t415;

    // 0x1816a8ce5: add r15, qword ptr [rbp - 0x88]
    r15 = v10682;

    // 0x1816a8cec: add r15, r11
    r15 = v11224;

    // 0x1816a8cef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10721;

    // 0x1816a8cf3: sub rcx, r11
    rcx = v11240;

    // 0x1816a8cf6: sub r10, r15
    r10 = t416;

    // 0x1816a8cf9: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9856;

    // 0x1816a8d04: sub rcx, r10
    rcx = v11242;

    // 0x1816a8d07: add r10, r15
    r10 = v11232;

    // 0x1816a8d0a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9987;

    // 0x1816a8d12: add r10, rcx
    r10 = v11272;

    // 0x1816a8d15: mov rdx, qword ptr [rbp - 8]
    rdx = v6564;

    // 0x1816a8d21: mov r9, qword ptr [rbp - 0x20]
    r9 = v7188;

    // 0x1816a8d25: shr r9, cl
    r9 = t417;

    // 0x1816a8d2f: mov r15, r14
    r15 = v11070;

    // 0x1816a8d32: mov r14, qword ptr [rbp - 0x100]
    r14 = v7175;

    // 0x1816a8d39: sub r14, r9
    r14 = t418;

    // 0x1816a8d3c: mov rax, r14
    rax = v11337;

    // 0x1816a8d3f: mov r13, qword ptr [rbp - 0x48]
    r13 = v10640;

    // 0x1816a8d47: add r9, rax
    r9 = v11315;

    // 0x1816a8d4a: mov rcx, rdx
    rcx = v11294;

    // 0x1816a8d56: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7468;

    // 0x1816a8d5d: sub rdx, r9
    rdx = t419;

    // 0x1816a8d65: add r9, rdx
    r9 = v11353;

    // 0x1816a8d68: add rdx, rax
    rdx = v11349;

    // 0x1816a8d6b: sub r14, rdx
    r14 = v11337;

    // 0x1816a8d6e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7441;

    // 0x1816a8d7f: mov rcx, r14
    rcx = v11419;

    // 0x1816a8d87: mov r8, rdx
    r8 = v11427;

    // 0x1816a8d8a: mov r11, rdx
    r11 = v11427;

    // 0x1816a8d9c: mov r10, r8
    r10 = v11474;

    // 0x1816a8db1: sete bl
    rbx = t420;

    // 0x1816a8dc3: sub rax, r9
    rax = t421;

    // 0x1816a8dc6: sub rax, rcx
    rax = v11545;

    // 0x1816a8dc9: add rax, rdx
    rax = v11553;

    // 0x1816a8dcc: lea rdx, [r9 + rcx]
    rdx = v11403;

    // 0x1816a8dd0: mov rdi, r14
    rdi = v11419;

    // 0x1816a8dd3: sub rdi, rcx
    rdi = v11571;

    // 0x1816a8dda: mov r10, r12
    r10 = v11258;

    // 0x1816a8ddd: add rdx, rax
    rdx = v11569;

    // 0x1816a8de0: sub rdi, rax
    rdi = v11573;

    // 0x1816a8de7: add rdi, rdx
    rdi = v11587;

    // 0x1816a8df1: mov rax, qword ptr [rbp - 0xf8]
    rax = v7427;

    // 0x1816a8df8: sub rax, qword ptr [rbp - 0x68]
    rax = t422;

    // 0x1816a8dfc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8002;

    // 0x1816a8e03: sub rax, rdx
    rax = t423;

    // 0x1816a8e10: add rcx, rax
    rcx = t424;

    // 0x1816a8e13: mov rdi, r13
    rdi = v11347;

    // 0x1816a8e16: mov rax, qword ptr [rbp - 0xc8]
    rax = v7052;

    // 0x1816a8e1d: or rdi, rax
    rdi = v11658;

    // 0x1816a8e20: imul rdi, rcx
    rdi = t425;

    // 0x1816a8e24: add rdx, rdi
    rdx = t426;

    // 0x1816a8e2e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v8480;

    // 0x1816a8e35: sub r8, rdx
    r8 = t427;

    // 0x1816a8e42: add rdx, r8
    rdx = t428;

    // 0x1816a8e4f: imul r14, rax
    r14 = t429;

    // 0x1816a8e5d: add r11, r14
    r11 = t430;

    // 0x1816a8e65: sub r14, r11
    r14 = v11712;

    // 0x1816a8e72: add rax, r14
    rax = t431;

    // 0x1816a8e7a: mov r12, rax
    r12 = v11748;

    // 0x1816a8e86: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7188;

    // 0x1816a8e8a: mov r9, qword ptr [rbp - 0x70]
    r9 = v10664;

    // 0x1816a8e8e: sub rbx, r9
    rbx = t432;

    // 0x1816a8e99: mov rax, qword ptr [rbp - 0x18]
    rax = v9400;

    // 0x1816a8ea5: add rdi, rdx
    rdi = v11667;

    // 0x1816a8ea8: sub rcx, rdi
    rcx = t433;

    // 0x1816a8eab: mov rdx, rcx
    rdx = v11815;

    // 0x1816a8eae: mov r8, qword ptr [rbp - 0x10]
    r8 = v9509;

    // 0x1816a8eb6: sub r14, r12
    r14 = v11730;

    // 0x1816a8ec3: add r12, r14
    r12 = t434;

    // 0x1816a8eca: sub r14, r12
    r14 = v11831;

    // 0x1816a8ed7: add r13, r14
    r13 = t435;

    // 0x1816a8ede: mov rax, r10
    rax = v11585;

    // 0x1816a8ee1: or r8, r10
    r8 = v11585;

    // 0x1816a8ee4: mov r10, qword ptr [rbp - 0x118]
    r10 = v6712;

    // 0x1816a8eeb: or r10, r15
    r10 = v11884;

    // 0x1816a8eee: or r10, r8
    r10 = v11886;

    // 0x1816a8ef1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9987;

    // 0x1816a8ef5: or r10, rsi
    r10 = v11893;

    // 0x1816a8ef8: imul r10, rbx
    r10 = v11773;

    // 0x1816a8efc: add r10, r9
    r10 = t436;

    // 0x1816a8eff: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5702;

    // 0x1816a8f0d: mov r10, qword ptr [rbp - 0x78]
    r10 = v10497;

    // 0x1816a8f11: sub r10, qword ptr [rbp - 0x90]
    r10 = t437;

    // 0x1816a8f18: sub r10, qword ptr [rbp - 0x20]
    r10 = v11936;

    // 0x1816a8f1c: sub r10, rdx
    r10 = v11944;

    // 0x1816a8f29: add r9, r10
    r9 = t438;

    // 0x1816a8f2c: add rdi, qword ptr [rbp - 0xc0]
    rdi = t439;

    // 0x1816a8f33: sub rcx, rdx
    rcx = v11815;

    // 0x1816a8f36: add rdi, rdx
    rdi = v11970;

    // 0x1816a8f3d: mov r10, rax
    r10 = v11875;

    // 0x1816a8f40: sub rcx, r9
    rcx = v11978;

    // 0x1816a8f43: add rdi, r9
    rdi = v11986;

    // 0x1816a8f46: mov rax, rsi
    rax = v11900;

    // 0x1816a8f4d: add rdi, rcx
    rdi = v12008;

    // 0x1816a8f57: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7724;

    // 0x1816a8f5e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7216;

    // 0x1816a8f65: sub rdx, rcx
    rdx = t440;

    // 0x1816a8f68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10640;

    // 0x1816a8f70: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7840;

    // 0x1816a8f77: sub rdi, rsi
    rdi = v12059;

    // 0x1816a8f7f: add rcx, rsi
    rcx = v12041;

    // 0x1816a8f82: sub rdx, rsi
    rdx = v12045;

    // 0x1816a8f85: add rcx, rdi
    rcx = v12073;

    // 0x1816a8f88: sub rdx, rdi
    rdx = v12081;

    // 0x1816a8f8b: or r8, rax
    r8 = v12016;

    // 0x1816a8f92: add rdx, rcx
    rdx = v12089;

    // 0x1816a8f9c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6633;

    // 0x1816a8fa3: or rcx, r15
    rcx = v12135;

    // 0x1816a8fa6: or rcx, rax
    rcx = v12137;

    // 0x1816a8fa9: mov rdi, rax
    rdi = v12016;

    // 0x1816a8fac: mov rax, qword ptr [rbp - 0xb0]
    rax = v7229;

    // 0x1816a8fb3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11206;

    // 0x1816a8fb7: sub rax, rdx
    rax = t441;

    // 0x1816a8fba: imul rax, rcx
    rax = v12157;

    // 0x1816a8fbe: add rax, rdx
    rax = t442;

    // 0x1816a8fd2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8764;

    // 0x1816a8fd9: sub rax, rcx
    rax = t443;

    // 0x1816a8fe1: add rcx, qword ptr [rbp - 0xd0]
    rcx = t444;

    // 0x1816a8fe8: mov rdx, rcx
    rdx = v12204;

    // 0x1816a8ff5: add rcx, rdx
    rcx = t445;

    // 0x1816a8ff8: add rcx, rax
    rcx = v12216;

    // 0x1816a9002: sub r14, r13
    r14 = v11853;

    // 0x1816a900f: add rax, r14
    rax = t446;

    // 0x1816a9016: sub r14, rax
    r14 = v12243;

    // 0x1816a9023: add rcx, r14
    rcx = t447;

    // 0x1816a902a: add r11, qword ptr [rbp - 0x110]
    r11 = v7076;

    // 0x1816a9031: add r11, qword ptr [rbp - 8]
    r11 = v12287;

    // 0x1816a9035: add r11, r12
    r11 = v12295;

    // 0x1816a9038: add r11, r13
    r11 = v12303;

    // 0x1816a903b: add r11, rax
    r11 = v12311;

    // 0x1816a903e: add r11, rcx
    r11 = v12319;

    // 0x1816a904b: add rax, r11
    rax = t448;

    // 0x1816a904e: add rax, qword ptr [rbp - 0x58]
    rax = t449;

    // 0x1816a9052: mov r12, rbx
    r12 = v11921;

    // 0x1816a905c: pop rbp
    rbp = v6533;

    // 0x1803af234: mov rsp, r12
    rsp = v12353;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11085;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11098;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11286;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5970;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11607;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11913;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12022;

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
    rax = v12116;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12169;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005d0ce: mov r13, rdx
    r13 = v12397;

    // 0x18005d0d1: mov r15, rcx
    r15 = v12395;

    // 0x18005d0de: imul rdx, rax
    rdx = t450;

    // 0x18005d0e2: mov rsi, rdx
    rsi = v12569;

    // 0x18005d0e5: shr rsi, 0x20
    rsi = t451;

    // 0x18005d0e9: mov rcx, rdx
    rcx = v12569;

    // 0x18005d0ec: shr rcx, 0x3c
    rcx = t452;

    // 0x18005d0f0: shr rsi, cl
    rsi = t453;

    // 0x18005d0f8: xor rsi, rdx
    rsi = t454;

    // 0x18005d0fb: imul rsi, rax
    rsi = t455;

    // 0x18005d0ff: xor rsi, r13
    rsi = t456;

    // 0x18005d102: shl r9, 0x33
    r9 = t457;

    // 0x18005d106: or r9, qword ptr [rsp + 0xc8]
    r9 = t458;

    // 0x18005d113: mov rbx, qword ptr [r9]
    rbx = 0x0;

    // 0x18005d11a: mov bpl, 1
    rbp = t459;

    // 0x18005d130: movabs rdi, 0x7fffffffff
    rdi = 0x7fffffffff;

    // 0x18005d144: imul rax, rsi
    rax = t460;

    // 0x18005d152: xor r12, r13
    r12 = t461;

    // 0x18005d155: xor r12, rax
    r12 = t462;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    rbp = t463;

    // 0x18005d168: imul rax, rsi
    rax = t464;

    // 0x18005d173: sub r13, rax
    r13 = t465;

    // 0x18005d176: mov r14, rcx
    r14 = v12654;

    // 0x18005d179: lea rdx, [rcx + 0x20]
    rdx = 0x20;

    // 0x18005d17d: mov r8, r15
    r8 = v12565;

    // 0x18005d180: mov r9, r8
    r9 = v12727;

    // 0x18005d183: and r9, rdi
    r9 = t466;

    // 0x18005d186: shr r8, 0x27
    r8 = t467;

    // 0x18005d18a: mov rcx, r12
    rcx = v12695;

    // 0x18005d18d: call r13
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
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
    *(uint8_t*)0x7fff001fee7f = t475;
    *(uint8_t*)0x7fff001fee7e = t476;
    *(uint8_t*)0x7fff001fee7d = t477;
    *(uint8_t*)0x7fff001fee7c = t478;
    *(uint8_t*)0x7fff001fee7b = t479;
    *(uint8_t*)0x7fff001fee7a = t480;
    *(uint8_t*)0x7fff001fee79 = t481;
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
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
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
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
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
    *(uint8_t*)0x7fff001feee7 = t503;
    *(uint8_t*)0x7fff001feee6 = t504;
    *(uint8_t*)0x7fff001feee5 = t505;
    *(uint8_t*)0x7fff001feee4 = t506;
    *(uint8_t*)0x7fff001feee3 = t507;
    *(uint8_t*)0x7fff001feee2 = t508;
    *(uint8_t*)0x7fff001feee1 = t509;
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
    *(uint8_t*)0x7fff001feeff = t510;
    *(uint8_t*)0x7fff001feefe = t511;
    *(uint8_t*)0x7fff001feefd = t512;
    *(uint8_t*)0x7fff001feefc = t513;
    *(uint8_t*)0x7fff001feefb = t514;
    *(uint8_t*)0x7fff001feefa = t515;
    *(uint8_t*)0x7fff001feef9 = t516;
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
    *(uint8_t*)0x7fff001fef0f = t517;
    *(uint8_t*)0x7fff001fef0e = t518;
    *(uint8_t*)0x7fff001fef0d = t519;
    *(uint8_t*)0x7fff001fef0c = t520;
    *(uint8_t*)0x7fff001fef0b = t521;
    *(uint8_t*)0x7fff001fef0a = t522;
    *(uint8_t*)0x7fff001fef09 = t523;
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
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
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
    *(uint8_t*)0x7fff001fef7f = t538;
    *(uint8_t*)0x7fff001fef7e = t539;
    *(uint8_t*)0x7fff001fef7d = t540;
    *(uint8_t*)0x7fff001fef7c = t541;
    *(uint8_t*)0x7fff001fef7b = t542;
    *(uint8_t*)0x7fff001fef7a = t543;
    *(uint8_t*)0x7fff001fef79 = t544;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t545;
    *(uint8_t*)0x7fff001fefbe = t546;
    *(uint8_t*)0x7fff001fefbd = t547;
    *(uint8_t*)0x7fff001fefbc = t548;
    *(uint8_t*)0x7fff001fefbb = t549;
    *(uint8_t*)0x7fff001fefba = t550;
    *(uint8_t*)0x7fff001fefb9 = t551;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ef801: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18001db5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18001db70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813b709e: push rbp
    *(uint8_t*)0x7fff001fee37 = t545;
    *(uint8_t*)0x7fff001fee36 = t546;
    *(uint8_t*)0x7fff001fee35 = t547;
    *(uint8_t*)0x7fff001fee34 = t548;
    *(uint8_t*)0x7fff001fee33 = t549;
    *(uint8_t*)0x7fff001fee32 = t550;
    *(uint8_t*)0x7fff001fee31 = t551;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813b70ad: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1813b70b6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t552;
    *(uint8_t*)0x7fff001fee1e = t553;
    *(uint8_t*)0x7fff001fee1d = t554;
    *(uint8_t*)0x7fff001fee1c = t555;
    *(uint8_t*)0x7fff001fee1b = t556;
    *(uint8_t*)0x7fff001fee1a = t557;
    *(uint8_t*)0x7fff001fee19 = t558;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1813b70bf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t559;
    *(uint8_t*)0x7fff001fed7e = t560;
    *(uint8_t*)0x7fff001fed7d = t561;
    *(uint8_t*)0x7fff001fed7c = t562;
    *(uint8_t*)0x7fff001fed7b = t563;
    *(uint8_t*)0x7fff001fed7a = t564;
    *(uint8_t*)0x7fff001fed79 = t565;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1813b70cb: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x1813b70ef: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t566;
    *(uint8_t*)0x7fff001fed4e = t567;
    *(uint8_t*)0x7fff001fed4d = t568;
    *(uint8_t*)0x7fff001fed4c = t569;
    *(uint8_t*)0x7fff001fed4b = t570;
    *(uint8_t*)0x7fff001fed4a = t571;
    *(uint8_t*)0x7fff001fed49 = t572;
    *(uint64_t*)0x7fff001fed48 = v2844;

    // 0x1813b7102: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x909313486fcdf704;

    // 0x1813b7108: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x1813b7118: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc1880ace74a30c04;

    // 0x1813b711f: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1813b712c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc1880ace74a30c03;

    // 0x1813b7144: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x1813b7150: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t580;
    *(uint8_t*)0x7fff001fed5e = t581;
    *(uint8_t*)0x7fff001fed5d = t582;
    *(uint8_t*)0x7fff001fed5c = t583;
    *(uint8_t*)0x7fff001fed5b = t584;
    *(uint8_t*)0x7fff001fed5a = t585;
    *(uint8_t*)0x7fff001fed59 = t586;
    *(uint64_t*)0x7fff001fed58 = v2969;

    // 0x1813b715f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t587;
    *(uint8_t*)0x7fff001fed6e = t588;
    *(uint8_t*)0x7fff001fed6d = t589;
    *(uint8_t*)0x7fff001fed6c = t590;
    *(uint8_t*)0x7fff001fed6b = t591;
    *(uint8_t*)0x7fff001fed6a = t592;
    *(uint8_t*)0x7fff001fed69 = t593;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x1813b716e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2995;

    // 0x1813b717a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t594;
    *(uint8_t*)0x7fff001fed46 = t595;
    *(uint8_t*)0x7fff001fed45 = t596;
    *(uint8_t*)0x7fff001fed44 = t597;
    *(uint8_t*)0x7fff001fed43 = t598;
    *(uint8_t*)0x7fff001fed42 = t599;
    *(uint8_t*)0x7fff001fed41 = t600;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x1813b7189: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t601;
    *(uint8_t*)0x7fff001fed56 = t602;
    *(uint8_t*)0x7fff001fed55 = t603;
    *(uint8_t*)0x7fff001fed54 = t604;
    *(uint8_t*)0x7fff001fed53 = t605;
    *(uint8_t*)0x7fff001fed52 = t606;
    *(uint8_t*)0x7fff001fed51 = t607;
    *(uint64_t*)0x7fff001fed50 = v3021;

    // 0x1813b7198: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t608;
    *(uint8_t*)0x7fff001fed66 = t609;
    *(uint8_t*)0x7fff001fed65 = t610;
    *(uint8_t*)0x7fff001fed64 = t611;
    *(uint8_t*)0x7fff001fed63 = t612;
    *(uint8_t*)0x7fff001fed62 = t613;
    *(uint8_t*)0x7fff001fed61 = t614;
    *(uint64_t*)0x7fff001fed60 = v3034;

    // 0x1813b71af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t615;
    *(uint8_t*)0x7fff001fedf6 = t616;
    *(uint8_t*)0x7fff001fedf5 = t617;
    *(uint8_t*)0x7fff001fedf4 = t618;
    *(uint8_t*)0x7fff001fedf3 = t619;
    *(uint8_t*)0x7fff001fedf2 = t620;
    *(uint8_t*)0x7fff001fedf1 = t621;
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x1813b71cd: cmp r11d, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b71ea: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b722e: mov dword ptr [r14 + r11], r13d
    *(uint32_t*)0x7fff001fed30 = 0x70cfa75b;

    // 0x1813b7239: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3062;

    // 0x1813b7246: cmp r11d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b725c: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b728b: cmp r14d, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b729e: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b72d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6d508bab4f1e48f4;

    // 0x1813b72de: mov qword ptr [r13 + r11], rcx
    *(uint8_t*)0x7fff001fed37 = t622;
    *(uint8_t*)0x7fff001fed36 = t623;
    *(uint8_t*)0x7fff001fed35 = t624;
    *(uint8_t*)0x7fff001fed34 = t625;
    *(uint8_t*)0x7fff001fed33 = t626;
    *(uint8_t*)0x7fff001fed32 = t627;
    *(uint8_t*)0x7fff001fed31 = t628;
    *(uint64_t*)0x7fff001fed30 = v3465;

    // 0x1813b7318: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3463;

    // 0x1813b7323: mov eax, edi
    *(bytes<0>*)<sym> = t629;

    // 0x1813b7325: and eax, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x1813b7327: lea r8d, [rdi + 8]
    *(bytes<0>*)<sym> = t631;

    // 0x1813b732b: and r8d, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x1813b7331: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t633;
    *(uint8_t*)0x7fff001fedee = t634;
    *(uint8_t*)0x7fff001feded = t635;
    *(uint8_t*)0x7fff001fedec = t636;
    *(uint8_t*)0x7fff001fedeb = t637;
    *(uint8_t*)0x7fff001fedea = t638;
    *(uint8_t*)0x7fff001fede9 = t639;
    *(uint64_t*)0x7fff001fede8 = v3544;

    // 0x1813b7339: mov r10d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1813b733c: and r10d, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x1813b733f: cmp r8d, eax
    *(bytes<0>*)<sym> = t642;

    // 0x1813b7342: adc ecx, 0
    *(bytes<0>*)<sym> = t643;

    // 0x1813b7345: and ebx, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1813b7355: cmp ebx, r10d
    *(bytes<0>*)<sym> = t645;

    // 0x1813b735d: movzx eax, al
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1813b7371: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v3681;

    // 0x1813b737c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t659;
    *(uint8_t*)0x7fff001fee0a = t660;
    *(uint8_t*)0x7fff001fee09 = t661;
    *(uint64_t*)0x7fff001fee08 = v3709;

    // 0x1813b748d: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4026;

    // 0x1813b74d4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8db795d9fab4c2f;

    // 0x1813b74e5: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4127;

    // 0x1813b7580: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t662;
    *(uint8_t*)0x7fff001feda6 = t663;
    *(uint8_t*)0x7fff001feda5 = t664;
    *(uint8_t*)0x7fff001feda4 = t665;
    *(uint8_t*)0x7fff001feda3 = t666;
    *(uint8_t*)0x7fff001feda2 = t667;
    *(uint8_t*)0x7fff001feda1 = t668;
    *(uint64_t*)0x7fff001feda0 = v4300;

    // 0x1813b75a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t669;
    *(uint8_t*)0x7fff001fedae = t670;
    *(uint8_t*)0x7fff001fedad = t671;
    *(uint8_t*)0x7fff001fedac = t672;
    *(uint8_t*)0x7fff001fedab = t673;
    *(uint8_t*)0x7fff001fedaa = t674;
    *(uint8_t*)0x7fff001feda9 = t675;
    *(uint64_t*)0x7fff001feda8 = v4340;

    // 0x1813b75e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t676;
    *(uint8_t*)0x7fff001fedb6 = t677;
    *(uint8_t*)0x7fff001fedb5 = t678;
    *(uint8_t*)0x7fff001fedb4 = t679;
    *(uint8_t*)0x7fff001fedb3 = t680;
    *(uint8_t*)0x7fff001fedb2 = t681;
    *(uint8_t*)0x7fff001fedb1 = t682;
    *(uint64_t*)0x7fff001fedb0 = v4420;

    // 0x1813b75f7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4448;

    // 0x1813b7622: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4500;

    // 0x1813b7655: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t683;
    *(uint8_t*)0x7fff001fee16 = t684;
    *(uint8_t*)0x7fff001fee15 = t685;
    *(uint8_t*)0x7fff001fee14 = t686;
    *(uint8_t*)0x7fff001fee13 = t687;
    *(uint8_t*)0x7fff001fee12 = t688;
    *(uint8_t*)0x7fff001fee11 = t689;
    *(uint64_t*)0x7fff001fee10 = v4569;

    // 0x1813b7662: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1813b7767: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3735;

    // 0x1813b7785: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4935;

    // 0x1813b77be: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5008;

    // 0x1813b77cc: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t690;
    *(uint8_t*)0x7fff001fedce = t691;
    *(uint8_t*)0x7fff001fedcd = t692;
    *(uint8_t*)0x7fff001fedcc = t693;
    *(uint8_t*)0x7fff001fedcb = t694;
    *(uint8_t*)0x7fff001fedca = t695;
    *(uint8_t*)0x7fff001fedc9 = t696;
    *(uint64_t*)0x7fff001fedc8 = v5037;

    // 0x1813b7903: cmp r15, rax
    *(bytes<0>*)<sym> = t697;

    // 0x1813b798d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1813b79a4: and ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t698;

    // 0x1813b79b7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v5311;

    // 0x1813b79d5: sub qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t699;
    *(uint8_t*)0x7fff001fedfe = t700;
    *(uint8_t*)0x7fff001fedfd = t701;
    *(uint8_t*)0x7fff001fedfc = t702;
    *(uint8_t*)0x7fff001fedfb = t703;
    *(uint8_t*)0x7fff001fedfa = t704;
    *(uint8_t*)0x7fff001fedf9 = t705;
    *(uint64_t*)0x7fff001fedf8 = t170;

    // 0x1813b79f3: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v5563;

    // 0x1813b79f7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t706;
    *(uint8_t*)0x7fff001fee7e = t707;
    *(uint8_t*)0x7fff001fee7d = t708;
    *(uint8_t*)0x7fff001fee7c = t709;
    *(uint8_t*)0x7fff001fee7b = t710;
    *(uint8_t*)0x7fff001fee7a = t711;
    *(uint8_t*)0x7fff001fee79 = t712;
    *(uint64_t*)0x7fff001fee78 = v5639;

    // 0x1813b7a24: movzx r9d, cl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1813b7a50: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t715;
    *(uint8_t*)0x7fff001feebe = t716;
    *(uint8_t*)0x7fff001feebd = t717;
    *(uint8_t*)0x7fff001feebc = t718;
    *(uint8_t*)0x7fff001feebb = t719;
    *(uint8_t*)0x7fff001feeba = t720;
    *(uint8_t*)0x7fff001feeb9 = t721;
    *(uint64_t*)0x7fff001feeb8 = v5831;

    // 0x1813b7a94: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t722;
    *(uint8_t*)0x7fff001feec6 = t723;
    *(uint8_t*)0x7fff001feec5 = t724;
    *(uint8_t*)0x7fff001feec4 = t725;
    *(uint8_t*)0x7fff001feec3 = t726;
    *(uint8_t*)0x7fff001feec2 = t727;
    *(uint8_t*)0x7fff001feec1 = t728;
    *(uint64_t*)0x7fff001feec0 = v5913;

    // 0x1813b7abe: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t729;
    *(uint8_t*)0x7fff001feee6 = t730;
    *(uint8_t*)0x7fff001feee5 = t731;
    *(uint8_t*)0x7fff001feee4 = t732;
    *(uint8_t*)0x7fff001feee3 = t733;
    *(uint8_t*)0x7fff001feee2 = t734;
    *(uint8_t*)0x7fff001feee1 = t735;
    *(uint64_t*)0x7fff001feee0 = v5970;

    // 0x1813b7af7: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t736;
    *(uint8_t*)0x7fff001fef0e = t737;
    *(uint8_t*)0x7fff001fef0d = t738;
    *(uint8_t*)0x7fff001fef0c = t739;
    *(uint8_t*)0x7fff001fef0b = t740;
    *(uint8_t*)0x7fff001fef0a = t741;
    *(uint8_t*)0x7fff001fef09 = t742;
    *(uint64_t*)0x7fff001fef08 = v6040;

    // 0x1813b7aff: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t743;
    *(uint8_t*)0x7fff001fef36 = t744;
    *(uint8_t*)0x7fff001fef35 = t745;
    *(uint8_t*)0x7fff001fef34 = t746;
    *(uint8_t*)0x7fff001fef33 = t747;
    *(uint8_t*)0x7fff001fef32 = t748;
    *(uint8_t*)0x7fff001fef31 = t749;
    *(uint64_t*)0x7fff001fef30 = v5950;

    // 0x1813b7b22: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t750;
    *(uint8_t*)0x7fff001fef66 = t751;
    *(uint8_t*)0x7fff001fef65 = t752;
    *(uint8_t*)0x7fff001fef64 = t753;
    *(uint8_t*)0x7fff001fef63 = t754;
    *(uint8_t*)0x7fff001fef62 = t755;
    *(uint8_t*)0x7fff001fef61 = t756;
    *(uint64_t*)0x7fff001fef60 = v6093;

    // 0x1813b7b44: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v6154;

    // 0x1813b7baa: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6269;

    // 0x1813b7be2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6324;

    // 0x1816a7ed9: push rbp
    *(uint8_t*)0x7fff001fee37 = t764;
    *(uint8_t*)0x7fff001fee36 = t765;
    *(uint8_t*)0x7fff001fee35 = t766;
    *(uint8_t*)0x7fff001fee34 = t767;
    *(uint8_t*)0x7fff001fee33 = t768;
    *(uint8_t*)0x7fff001fee32 = t769;
    *(uint8_t*)0x7fff001fee31 = t770;
    *(uint64_t*)0x7fff001fee30 = v6533;

    // 0x1816a7ef9: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6564;

    // 0x1816a7f33: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7cccaa2a767714db;

    // 0x1816a7f3a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6633;

    // 0x1816a7f4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7cccaa2a767714dc;

    // 0x1816a7f61: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb104b543193a082a;

    // 0x1816a7f68: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6682;

    // 0x1816a7f78: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb104b543193a0829;

    // 0x1816a7f7f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6712;

    // 0x1816a800e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t771;
    *(uint8_t*)0x7fff001fee1e = t772;
    *(uint8_t*)0x7fff001fee1d = t773;
    *(uint8_t*)0x7fff001fee1c = t774;
    *(uint8_t*)0x7fff001fee1b = t775;
    *(uint8_t*)0x7fff001fee1a = t776;
    *(uint8_t*)0x7fff001fee19 = t777;
    *(uint64_t*)0x7fff001fee18 = v6560;

    // 0x1816a8037: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t778;
    *(uint8_t*)0x7fff001fee0e = t779;
    *(uint8_t*)0x7fff001fee0d = t780;
    *(uint8_t*)0x7fff001fee0c = t781;
    *(uint8_t*)0x7fff001fee0b = t782;
    *(uint8_t*)0x7fff001fee0a = t783;
    *(uint8_t*)0x7fff001fee09 = t784;
    *(uint64_t*)0x7fff001fee08 = v6863;

    // 0x1816a8086: cmp r10, rcx
    *(bytes<0>*)<sym> = t785;

    // 0x1816a8093: and r8d, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x1816a8096: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t787;
    *(uint8_t*)0x7fff001fed6e = t788;
    *(uint8_t*)0x7fff001fed6d = t789;
    *(uint8_t*)0x7fff001fed6c = t790;
    *(uint8_t*)0x7fff001fed6b = t791;
    *(uint8_t*)0x7fff001fed6a = t792;
    *(uint8_t*)0x7fff001fed69 = t793;
    *(uint64_t*)0x7fff001fed68 = v7052;

    // 0x1816a80b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t794;
    *(uint8_t*)0x7fff001fed26 = t795;
    *(uint8_t*)0x7fff001fed25 = t796;
    *(uint8_t*)0x7fff001fed24 = t797;
    *(uint8_t*)0x7fff001fed23 = t798;
    *(uint8_t*)0x7fff001fed22 = t799;
    *(uint8_t*)0x7fff001fed21 = t800;
    *(uint64_t*)0x7fff001fed20 = v7076;

    // 0x1816a80bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xd0;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0xa8;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x45;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v7095;

    // 0x1816a80c7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t801;
    *(uint8_t*)0x7fff001fedb6 = t802;
    *(uint8_t*)0x7fff001fedb5 = t803;
    *(uint8_t*)0x7fff001fedb4 = t804;
    *(uint8_t*)0x7fff001fedb3 = t805;
    *(uint8_t*)0x7fff001fedb2 = t806;
    *(uint8_t*)0x7fff001fedb1 = t807;
    *(uint64_t*)0x7fff001fedb0 = v7108;

    // 0x1816a80d0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t808;
    *(uint8_t*)0x7fff001fee06 = t809;
    *(uint8_t*)0x7fff001fee05 = t810;
    *(uint8_t*)0x7fff001fee04 = t811;
    *(uint8_t*)0x7fff001fee03 = t812;
    *(uint8_t*)0x7fff001fee02 = t813;
    *(uint8_t*)0x7fff001fee01 = t814;
    *(uint64_t*)0x7fff001fee00 = v7121;

    // 0x1816a80dc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t815;
    *(uint8_t*)0x7fff001fedfe = t816;
    *(uint8_t*)0x7fff001fedfd = t817;
    *(uint8_t*)0x7fff001fedfc = t818;
    *(uint8_t*)0x7fff001fedfb = t819;
    *(uint8_t*)0x7fff001fedfa = t820;
    *(uint8_t*)0x7fff001fedf9 = t821;
    *(uint64_t*)0x7fff001fedf8 = v7134;

    // 0x1816a80e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t822;
    *(uint8_t*)0x7fff001fedae = t823;
    *(uint8_t*)0x7fff001fedad = t824;
    *(uint8_t*)0x7fff001fedac = t825;
    *(uint8_t*)0x7fff001fedab = t826;
    *(uint8_t*)0x7fff001fedaa = t827;
    *(uint8_t*)0x7fff001feda9 = t828;
    *(uint64_t*)0x7fff001feda8 = v7147;

    // 0x1816a80f7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t829;
    *(uint8_t*)0x7fff001fedee = t830;
    *(uint8_t*)0x7fff001feded = t831;
    *(uint8_t*)0x7fff001fedec = t832;
    *(uint8_t*)0x7fff001fedeb = t833;
    *(uint8_t*)0x7fff001fedea = t834;
    *(uint8_t*)0x7fff001fede9 = t835;
    *(uint64_t*)0x7fff001fede8 = v7160;

    // 0x1816a810b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t836;
    *(uint8_t*)0x7fff001fed36 = t837;
    *(uint8_t*)0x7fff001fed35 = t838;
    *(uint8_t*)0x7fff001fed34 = t839;
    *(uint8_t*)0x7fff001fed33 = t840;
    *(uint8_t*)0x7fff001fed32 = t841;
    *(uint8_t*)0x7fff001fed31 = t842;
    *(uint64_t*)0x7fff001fed30 = v7175;

    // 0x1816a811a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t843;
    *(uint8_t*)0x7fff001fee16 = t844;
    *(uint8_t*)0x7fff001fee15 = t845;
    *(uint8_t*)0x7fff001fee14 = t846;
    *(uint8_t*)0x7fff001fee13 = t847;
    *(uint8_t*)0x7fff001fee12 = t848;
    *(uint8_t*)0x7fff001fee11 = t849;
    *(uint64_t*)0x7fff001fee10 = v7188;

    // 0x1816a812e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t850;
    *(uint8_t*)0x7fff001fedbe = t851;
    *(uint8_t*)0x7fff001fedbd = t852;
    *(uint8_t*)0x7fff001fedbc = t853;
    *(uint8_t*)0x7fff001fedbb = t854;
    *(uint8_t*)0x7fff001fedba = t855;
    *(uint8_t*)0x7fff001fedb9 = t856;
    *(uint64_t*)0x7fff001fedb8 = v7203;

    // 0x1816a813a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7216;

    // 0x1816a8149: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t857;
    *(uint8_t*)0x7fff001fed86 = t858;
    *(uint8_t*)0x7fff001fed85 = t859;
    *(uint8_t*)0x7fff001fed84 = t860;
    *(uint8_t*)0x7fff001fed83 = t861;
    *(uint8_t*)0x7fff001fed82 = t862;
    *(uint8_t*)0x7fff001fed81 = t863;
    *(uint64_t*)0x7fff001fed80 = v7229;

    // 0x1816a815a: mov qword ptr [rcx + rsi], r14
    *(uint64_t*)0x7fff001fed08 = v6562;

    // 0x1816a8165: mov qword ptr [rcx + r14], r14
    *(uint64_t*)0x7fff001fed08 = v6562;

    // 0x1816a8169: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6562;

    // 0x1816a81a5: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v6562;

    // 0x1816a820c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v7441;

    // 0x1816a8221: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v5702;

    // 0x1816a8242: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb6f5f9bc042ef78a;

    // 0x1816a8252: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v7173;

    // 0x1816a8276: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v7509;

    // 0x1816a82b4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7466;

    // 0x1816a82c1: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t864;
    *(uint8_t*)0x7fff001fed3e = t865;
    *(uint8_t*)0x7fff001fed3d = t866;
    *(uint8_t*)0x7fff001fed3c = t867;
    *(uint8_t*)0x7fff001fed3b = t868;
    *(uint8_t*)0x7fff001fed3a = t869;
    *(uint8_t*)0x7fff001fed39 = t870;
    *(uint64_t*)0x7fff001fed38 = v7427;

    // 0x1816a82cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v7468;

    // 0x1816a8302: or ebx, edi
    *(bytes<0>*)<sym> = t871;

    // 0x1816a8304: cmp rdx, rcx
    *(bytes<0>*)<sym> = t872;

    // 0x1816a8307: adc r9d, edi
    *(bytes<0>*)<sym> = t873;

    // 0x1816a830d: cmp rdx, r15
    *(bytes<0>*)<sym> = t874;

    // 0x1816a8310: sbb r9d, ebx
    *(bytes<0>*)<sym> = t875;

    // 0x1816a831a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t876;
    *(uint8_t*)0x7fff001fed9e = t877;
    *(uint8_t*)0x7fff001fed9d = t878;
    *(uint8_t*)0x7fff001fed9c = t879;
    *(uint8_t*)0x7fff001fed9b = t880;
    *(uint8_t*)0x7fff001fed9a = t881;
    *(uint8_t*)0x7fff001fed99 = t882;
    *(uint64_t*)0x7fff001fed98 = v7724;

    // 0x1816a8324: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t883;
    *(uint8_t*)0x7fff001fed2e = t884;
    *(uint8_t*)0x7fff001fed2d = t885;
    *(uint8_t*)0x7fff001fed2c = t886;
    *(uint8_t*)0x7fff001fed2b = t887;
    *(uint8_t*)0x7fff001fed2a = t888;
    *(uint8_t*)0x7fff001fed29 = t889;
    *(uint64_t*)0x7fff001fed28 = v7840;

    // 0x1816a8394: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7981;

    // 0x1816a83a5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8002;

    // 0x1816a83c2: or eax, edx
    *(bytes<0>*)<sym> = t890;

    // 0x1816a83c4: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t891;

    // 0x1816a83d1: sub r9d, eax
    *(bytes<0>*)<sym> = t892;

    // 0x1816a83e7: and ecx, r8d
    *(bytes<0>*)<sym> = t893;

    // 0x1816a83ea: and r9d, r8d
    *(bytes<0>*)<sym> = t894;

    // 0x1816a83fd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v8082;

    // 0x1816a840e: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t895;

    // 0x1816a8412: or edi, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x1816a8416: cmp edx, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x1816a841e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t898;

    // 0x1816a8424: add r10d, esi
    *(bytes<0>*)<sym> = t899;

    // 0x1816a842a: and ecx, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x1816a842d: sub r10d, edi
    *(bytes<0>*)<sym> = t901;

    // 0x1816a8430: sub r10d, edx
    *(bytes<0>*)<sym> = t902;

    // 0x1816a8433: and r8d, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x1816a844b: or r11d, r10d
    *(bytes<0>*)<sym> = t904;

    // 0x1816a8450: cmp r14d, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x1816a8456: add ebx, esi
    *(bytes<0>*)<sym> = t906;

    // 0x1816a845b: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t907;

    // 0x1816a8465: and r14d, esi
    *(bytes<0>*)<sym> = t908;

    // 0x1816a8468: or r14d, eax
    *(bytes<0>*)<sym> = t909;

    // 0x1816a846d: cmp r8d, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x1816a847d: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff02f = t911;
    *(uint8_t*)0x7fff001ff02e = t912;
    *(uint8_t*)0x7fff001ff02d = t913;
    *(uint8_t*)0x7fff001ff02c = t914;
    *(uint8_t*)0x7fff001ff02b = t915;
    *(uint8_t*)0x7fff001ff02a = t916;
    *(uint8_t*)0x7fff001ff029 = t917;
    *(uint64_t*)0x7fff001ff028 = v8072;

    // 0x1816a8481: add edi, edx
    *(bytes<0>*)<sym> = t918;

    // 0x1816a8483: neg edi
    *(bytes<0>*)<sym> = t919;

    // 0x1816a8487: test edi, 0xffffff
    *(bytes<0>*)<sym> = t920;

    // 0x1816a8490: and ecx, edx
    *(bytes<0>*)<sym> = t921;

    // 0x1816a8492: or ecx, eax
    *(bytes<0>*)<sym> = t922;

    // 0x1816a8494: add ecx, r11d
    *(bytes<0>*)<sym> = t923;

    // 0x1816a8497: add r13d, r10d
    *(bytes<0>*)<sym> = t904;

    // 0x1816a849a: add r13d, r14d
    *(bytes<0>*)<sym> = t924;

    // 0x1816a849d: sub r13d, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x1816a84c5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd5;
    *(uint8_t*)0x7fff001fed4e = 0xeb;
    *(uint8_t*)0x7fff001fed4d = 0x8c;
    *(uint8_t*)0x7fff001fed4c = 0x59;
    *(uint8_t*)0x7fff001fed4b = 0xa0;
    *(uint8_t*)0x7fff001fed4a = 0x29;
    *(uint8_t*)0x7fff001fed49 = 0xbf;
    *(uint64_t*)0x7fff001fed48 = v8480;

    // 0x1816a84dd: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v8508;

    // 0x1816a8515: or ebx, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x1816a8518: cmp rsi, rax
    *(bytes<0>*)<sym> = t927;

    // 0x1816a851b: adc edi, r9d
    *(bytes<0>*)<sym> = t928;

    // 0x1816a8521: cmp rsi, rcx
    *(bytes<0>*)<sym> = t929;

    // 0x1816a8524: sbb edi, ebx
    *(bytes<0>*)<sym> = t930;

    // 0x1816a8596: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t931;
    *(uint8_t*)0x7fff001fed56 = t932;
    *(uint8_t*)0x7fff001fed55 = t933;
    *(uint8_t*)0x7fff001fed54 = t934;
    *(uint8_t*)0x7fff001fed53 = t935;
    *(uint8_t*)0x7fff001fed52 = t936;
    *(uint8_t*)0x7fff001fed51 = t937;
    *(uint64_t*)0x7fff001fed50 = v8764;

    // 0x1816a867d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9023;

    // 0x1816a86a3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9066;

    // 0x1816a87bb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9400;

    // 0x1816a8808: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x86f736d5f26876bc;

    // 0x1816a881e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9509;

    // 0x1816a886e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9619;

    // 0x1816a893c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9856;

    // 0x1816a8983: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001ff027 = t938;
    *(uint8_t*)0x7fff001ff026 = t939;
    *(uint8_t*)0x7fff001ff025 = t940;
    *(uint8_t*)0x7fff001ff024 = t941;
    *(uint8_t*)0x7fff001ff023 = t942;
    *(uint8_t*)0x7fff001ff022 = t943;
    *(uint8_t*)0x7fff001ff021 = t944;
    *(uint64_t*)0x7fff001ff020 = v8663;

    // 0x1816a899d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb7368c98c43552f4;

    // 0x1816a8a30: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t945;
    *(uint8_t*)0x7fff001fedde = t946;
    *(uint8_t*)0x7fff001feddd = t947;
    *(uint8_t*)0x7fff001feddc = t948;
    *(uint8_t*)0x7fff001feddb = t949;
    *(uint8_t*)0x7fff001fedda = t950;
    *(uint8_t*)0x7fff001fedd9 = t951;
    *(uint64_t*)0x7fff001fedd8 = v10147;

    // 0x1816a8ac7: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9987;

    // 0x1816a8ace: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10378;

    // 0x1816a8b2e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x17;
    *(uint8_t*)0x7fff001fedbe = 0xdc;
    *(uint8_t*)0x7fff001fedbd = 0xf5;
    *(uint8_t*)0x7fff001fedbc = 0x52;
    *(uint8_t*)0x7fff001fedbb = 0xc3;
    *(uint8_t*)0x7fff001fedba = 0x7b;
    *(uint8_t*)0x7fff001fedb9 = 0x9c;
    *(uint64_t*)0x7fff001fedb8 = v10497;

    // 0x1816a8b6f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t952;
    *(uint8_t*)0x7fff001fee06 = t953;
    *(uint8_t*)0x7fff001fee05 = t954;
    *(uint8_t*)0x7fff001fee04 = t955;
    *(uint8_t*)0x7fff001fee03 = t956;
    *(uint8_t*)0x7fff001fee02 = t957;
    *(uint8_t*)0x7fff001fee01 = t958;
    *(uint64_t*)0x7fff001fee00 = v10607;

    // 0x1816a8b87: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10640;

    // 0x1816a8b96: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t959;
    *(uint8_t*)0x7fff001fedc6 = t960;
    *(uint8_t*)0x7fff001fedc5 = t961;
    *(uint8_t*)0x7fff001fedc4 = t962;
    *(uint8_t*)0x7fff001fedc3 = t963;
    *(uint8_t*)0x7fff001fedc2 = t964;
    *(uint8_t*)0x7fff001fedc1 = t965;
    *(uint64_t*)0x7fff001fedc0 = v10664;

    // 0x1816a8b9d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t966;
    *(uint8_t*)0x7fff001fedae = t967;
    *(uint8_t*)0x7fff001fedad = t968;
    *(uint8_t*)0x7fff001fedac = t969;
    *(uint8_t*)0x7fff001fedab = t970;
    *(uint8_t*)0x7fff001fedaa = t971;
    *(uint8_t*)0x7fff001feda9 = t972;
    *(uint64_t*)0x7fff001feda8 = v10682;

    // 0x1816a8bb4: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t973;
    *(uint8_t*)0x7fff001fedfe = t974;
    *(uint8_t*)0x7fff001fedfd = t975;
    *(uint8_t*)0x7fff001fedfc = t976;
    *(uint8_t*)0x7fff001fedfb = t977;
    *(uint8_t*)0x7fff001fedfa = t978;
    *(uint8_t*)0x7fff001fedf9 = t979;
    *(uint64_t*)0x7fff001fedf8 = v10721;

    // 0x1816a8bc6: and eax, ecx
    *(bytes<0>*)<sym> = t980;

    // 0x1816a8bc8: add eax, eax
    *(bytes<0>*)<sym> = t981;

    // 0x1816a8bca: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t982;

    // 0x1816a8bd7: sub r10d, eax
    *(bytes<0>*)<sym> = t983;

    // 0x1816a8be8: and edi, eax
    *(bytes<0>*)<sym> = t984;

    // 0x1816a8bfd: and r14d, r8d
    *(bytes<0>*)<sym> = t985;

    // 0x1816a8c00: and r10d, r8d
    *(bytes<0>*)<sym> = t986;

    // 0x1816a8c16: add eax, edx
    *(bytes<0>*)<sym> = t987;

    // 0x1816a8c1b: cmp ecx, r14d
    *(bytes<0>*)<sym> = t988;

    // 0x1816a8c25: cmp r10d, r14d
    *(bytes<0>*)<sym> = t989;

    // 0x1816a8c2c: add eax, r9d
    *(bytes<0>*)<sym> = t990;

    // 0x1816a8c32: sub eax, edi
    *(bytes<0>*)<sym> = t991;

    // 0x1816a8c34: sub eax, r13d
    *(bytes<0>*)<sym> = t992;

    // 0x1816a8c5d: and r14d, eax
    *(bytes<0>*)<sym> = t993;

    // 0x1816a8c60: and r12d, eax
    *(bytes<0>*)<sym> = t994;

    // 0x1816a8c6e: cmp ebx, r14d
    *(bytes<0>*)<sym> = t995;

    // 0x1816a8c74: add edx, r9d
    *(bytes<0>*)<sym> = t996;

    // 0x1816a8c77: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t997;

    // 0x1816a8c86: cmp r12d, r14d
    *(bytes<0>*)<sym> = t998;

    // 0x1816a8c94: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = t999;
    *(uint8_t*)0x7fff001fee46 = t1000;
    *(uint8_t*)0x7fff001fee45 = t1001;
    *(uint8_t*)0x7fff001fee44 = t1002;
    *(uint8_t*)0x7fff001fee43 = t1003;
    *(uint8_t*)0x7fff001fee42 = t1004;
    *(uint8_t*)0x7fff001fee41 = t1005;
    *(uint64_t*)0x7fff001fee40 = v11072;

    // 0x1816a8c9b: mov qword ptr [r14 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11085;

    // 0x1816a8ca3: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t1006;
    *(uint8_t*)0x7fff001feebe = t1007;
    *(uint8_t*)0x7fff001feebd = t1008;
    *(uint8_t*)0x7fff001feebc = t1009;
    *(uint8_t*)0x7fff001feebb = t1010;
    *(uint8_t*)0x7fff001feeba = t1011;
    *(uint8_t*)0x7fff001feeb9 = t1012;
    *(uint64_t*)0x7fff001feeb8 = v11098;

    // 0x1816a8caa: add edi, r13d
    *(bytes<0>*)<sym> = t1013;

    // 0x1816a8cad: neg edi
    *(bytes<0>*)<sym> = t1014;

    // 0x1816a8caf: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t1015;

    // 0x1816a8cca: movzx eax, al
    *(bytes<0>*)<sym> = t1016;
    *(bytes<0>*)<sym> = t1017;

    // 0x1816a8ce1: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t1018;
    *(uint8_t*)0x7fff001fee06 = t1019;
    *(uint8_t*)0x7fff001fee05 = t1020;
    *(uint8_t*)0x7fff001fee04 = t1021;
    *(uint8_t*)0x7fff001fee03 = t1022;
    *(uint8_t*)0x7fff001fee02 = t1023;
    *(uint8_t*)0x7fff001fee01 = t1024;
    *(uint64_t*)0x7fff001fee00 = v11206;

    // 0x1816a8d28: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t1025;
    *(uint8_t*)0x7fff001feec6 = t1026;
    *(uint8_t*)0x7fff001feec5 = t1027;
    *(uint8_t*)0x7fff001feec4 = t1028;
    *(uint8_t*)0x7fff001feec3 = t1029;
    *(uint8_t*)0x7fff001feec2 = t1030;
    *(uint8_t*)0x7fff001feec1 = t1031;
    *(uint64_t*)0x7fff001feec0 = v11286;

    // 0x1816a8d93: cmp eax, 0x50
    *(bytes<0>*)<sym> = 0x400;

    // 0x1816a8daa: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1816a8dea: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1032;
    *(uint8_t*)0x7fff001fef0e = t1033;
    *(uint8_t*)0x7fff001fef0d = t1034;
    *(uint8_t*)0x7fff001fef0c = t1035;
    *(uint8_t*)0x7fff001fef0b = t1036;
    *(uint8_t*)0x7fff001fef0a = t1037;
    *(uint8_t*)0x7fff001fef09 = t1038;
    *(uint64_t*)0x7fff001fef08 = v11607;

    // 0x1816a8e27: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1039;
    *(uint8_t*)0x7fff001feda6 = t1040;
    *(uint8_t*)0x7fff001feda5 = t1041;
    *(uint8_t*)0x7fff001feda4 = t1042;
    *(uint8_t*)0x7fff001feda3 = t1043;
    *(uint8_t*)0x7fff001feda2 = t1044;
    *(uint8_t*)0x7fff001feda1 = t1045;
    *(uint64_t*)0x7fff001feda0 = v11671;

    // 0x1816a8e7d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11748;

    // 0x1816a8ea1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11792;

    // 0x1816a8f06: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t1046;
    *(uint8_t*)0x7fff001fef36 = t1047;
    *(uint8_t*)0x7fff001fef35 = t1048;
    *(uint8_t*)0x7fff001fef34 = t1049;
    *(uint8_t*)0x7fff001fef33 = t1050;
    *(uint8_t*)0x7fff001fef32 = t1051;
    *(uint8_t*)0x7fff001fef31 = t1052;
    *(uint64_t*)0x7fff001fef30 = v11913;

    // 0x1816a8f50: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1053;
    *(uint8_t*)0x7fff001fef66 = t1054;
    *(uint8_t*)0x7fff001fef65 = t1055;
    *(uint8_t*)0x7fff001fef64 = t1056;
    *(uint8_t*)0x7fff001fef63 = t1057;
    *(uint8_t*)0x7fff001fef62 = t1058;
    *(uint8_t*)0x7fff001fef61 = t1059;
    *(uint64_t*)0x7fff001fef60 = v12022;

    // 0x1816a8f95: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1060;
    *(uint8_t*)0x7fff001fefb6 = t1061;
    *(uint8_t*)0x7fff001fefb5 = t1062;
    *(uint8_t*)0x7fff001fefb4 = t1063;
    *(uint8_t*)0x7fff001fefb3 = t1064;
    *(uint8_t*)0x7fff001fefb2 = t1065;
    *(uint8_t*)0x7fff001fefb1 = t1066;
    *(uint64_t*)0x7fff001fefb0 = v12116;

    // 0x1816a8fc1: mov qword ptr [rbx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1067;
    *(uint8_t*)0x7fff001fefbe = t1068;
    *(uint8_t*)0x7fff001fefbd = t1069;
    *(uint8_t*)0x7fff001fefbc = t1070;
    *(uint8_t*)0x7fff001fefbb = t1071;
    *(uint8_t*)0x7fff001fefba = t1072;
    *(uint8_t*)0x7fff001fefb9 = t1073;
    *(uint64_t*)0x7fff001fefb8 = v12169;

    // 0x1816a8ffb: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1074;
    *(uint8_t*)0x7fff001fefde = t1075;
    *(uint8_t*)0x7fff001fefdd = t1076;
    *(uint8_t*)0x7fff001fefdc = t1077;
    *(uint8_t*)0x7fff001fefdb = t1078;
    *(uint8_t*)0x7fff001fefda = t1079;
    *(uint8_t*)0x7fff001fefd9 = t1080;
    *(uint64_t*)0x7fff001fefd8 = v12224;

    // 0x1803af237: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x1803af23c;

    // 0x1803af244: call 0x18005d0be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x1803af249;

    // 0x18005d0be: push r15
    *(uint8_t*)0x7fff001feff7 = t1081;
    *(uint8_t*)0x7fff001feff6 = t1082;
    *(uint8_t*)0x7fff001feff5 = t1083;
    *(uint8_t*)0x7fff001feff4 = t1084;
    *(uint8_t*)0x7fff001feff3 = t1085;
    *(uint8_t*)0x7fff001feff2 = t1086;
    *(uint8_t*)0x7fff001feff1 = t1087;
    *(uint64_t*)0x7fff001feff0 = v12403;

    // 0x18005d0c0: push r14
    *(uint8_t*)0x7fff001fefef = t1088;
    *(uint8_t*)0x7fff001fefee = t1089;
    *(uint8_t*)0x7fff001fefed = t1090;
    *(uint8_t*)0x7fff001fefec = t1091;
    *(uint8_t*)0x7fff001fefeb = t1092;
    *(uint8_t*)0x7fff001fefea = t1093;
    *(uint8_t*)0x7fff001fefe9 = t1094;
    *(uint64_t*)0x7fff001fefe8 = v12407;

    // 0x18005d0c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t1095;
    *(uint8_t*)0x7fff001fefe6 = t1096;
    *(uint8_t*)0x7fff001fefe5 = t1097;
    *(uint8_t*)0x7fff001fefe4 = t1098;
    *(uint8_t*)0x7fff001fefe3 = t1099;
    *(uint8_t*)0x7fff001fefe2 = t1100;
    *(uint8_t*)0x7fff001fefe1 = t1101;
    *(uint64_t*)0x7fff001fefe0 = v12427;

    // 0x18005d0c4: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12417;

    // 0x18005d0c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1102;
    *(uint8_t*)0x7fff001fefd6 = t1103;
    *(uint8_t*)0x7fff001fefd5 = t1104;
    *(uint8_t*)0x7fff001fefd4 = t1105;
    *(uint8_t*)0x7fff001fefd3 = t1106;
    *(uint8_t*)0x7fff001fefd2 = t1107;
    *(uint8_t*)0x7fff001fefd1 = t1108;
    *(uint64_t*)0x7fff001fefd0 = v12423;

    // 0x18005d0c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t1109;
    *(uint8_t*)0x7fff001fefce = t1110;
    *(uint8_t*)0x7fff001fefcd = t1111;
    *(uint8_t*)0x7fff001fefcc = t1112;
    *(uint8_t*)0x7fff001fefcb = t1113;
    *(uint8_t*)0x7fff001fefca = t1114;
    *(uint8_t*)0x7fff001fefc9 = t1115;
    *(uint64_t*)0x7fff001fefc8 = v12381;

    // 0x18005d0c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1116;
    *(uint8_t*)0x7fff001fefc6 = t1117;
    *(uint8_t*)0x7fff001fefc5 = t1118;
    *(uint8_t*)0x7fff001fefc4 = t1119;
    *(uint8_t*)0x7fff001fefc3 = t1120;
    *(uint8_t*)0x7fff001fefc2 = t1121;
    *(uint8_t*)0x7fff001fefc1 = t1122;
    *(uint64_t*)0x7fff001fefc0 = v12437;

    // 0x18005d0c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t1123;
    *(uint8_t*)0x7fff001fefbe = t1124;
    *(uint8_t*)0x7fff001fefbd = t1125;
    *(uint8_t*)0x7fff001fefbc = t1126;
    *(uint8_t*)0x7fff001fefbb = t1127;
    *(uint8_t*)0x7fff001fefba = t1128;
    *(uint8_t*)0x7fff001fefb9 = t1129;
    *(uint64_t*)0x7fff001fefb8 = v12415;

    // 0x18005d0f3: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12387;

    // 0x18005d10e: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fef97 = t1130;
    *(uint8_t*)0x7fff001fef96 = t1131;
    *(uint8_t*)0x7fff001fef95 = t1132;
    *(uint8_t*)0x7fff001fef94 = t1133;
    *(uint8_t*)0x7fff001fef93 = t1134;
    *(uint8_t*)0x7fff001fef92 = t1135;
    *(uint8_t*)0x7fff001fef91 = t1136;
    *(uint64_t*)0x7fff001fef90 = v12634;

    // 0x18005d11d: cmp byte ptr [rcx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005d121: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = t1137;
    *(uint8_t*)0x7fff001fef9e = t1138;
    *(uint8_t*)0x7fff001fef9d = t1139;
    *(uint8_t*)0x7fff001fef9c = t1140;
    *(uint8_t*)0x7fff001fef9b = t1141;
    *(uint8_t*)0x7fff001fef9a = t1142;
    *(uint8_t*)0x7fff001fef99 = t1143;
    *(uint64_t*)0x7fff001fef98 = v12563;

    // 0x18005d158: imul ebp, esi, 0xb7752ab
    *(bytes<0>*)<sym> = t1144;

    // 0x18005d18d: call r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0xd1;
    *(uint64_t*)0x7fff001fef58 = 0x18005d190;

    // 0xab9caf17ef6f4880: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0xab9caf17ef6f4882: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0xab9caf17ef6f4884: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0xab9caf17ef6f4886: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0xab9caf17ef6f4888: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0xab9caf17ef6f488a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0xab9caf17ef6f488c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0xab9caf17ef6f488e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0xab9caf17ef6f4890: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0xab9caf17ef6f4892: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0xab9caf17ef6f4894: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0xab9caf17ef6f4896: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0xab9caf17ef6f4898: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0xab9caf17ef6f489a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0xab9caf17ef6f489c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0xab9caf17ef6f489e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0xab9caf17ef6f48a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0xab9caf17ef6f48a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0xab9caf17ef6f48a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0xab9caf17ef6f48a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0xab9caf17ef6f48a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xab9caf17ef6f48aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xab9caf17ef6f48ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xab9caf17ef6f48ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xab9caf17ef6f48b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xab9caf17ef6f48b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0xab9caf17ef6f48b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0xab9caf17ef6f48b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0xab9caf17ef6f48b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0xab9caf17ef6f48ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0xab9caf17ef6f48bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0xab9caf17ef6f48be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0xab9caf17ef6f48c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0xab9caf17ef6f48c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0xab9caf17ef6f48c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0xab9caf17ef6f48c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0xab9caf17ef6f48c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0xab9caf17ef6f48ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0xab9caf17ef6f48cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0xab9caf17ef6f48ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0xab9caf17ef6f48d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;
```
