# Devirtualized pseudocode — chain driver_140462c9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462c9a` |
| seed | `0xaf111dfd5a3d6288` |
| insns_emulated | `4000` |
| expected_insns | `1587` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25826` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1529 |
| raw mem_writes | 6143 |
| stmts after lifting | 3124 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25828
```

## CSE common sub-expressions

```
    t1 = (v4584 ^ v4580)
    t2 = (v4586 * v4580)
    t3 = (v4597 >> 0x3c)
    t4 = (v4606 >> 0x20)
    t5 = (v4608 >> (zext<64>(extract<7:0>(v4599)) & 0x3f))
    t6 = (v4615 ^ v4593)
    t7 = (v4640 * v4580)
    t8 = (v4653 ^ v4651)
    t9 = (v4655 * v4651)
   t10 = (v4666 >> 0x3c)
   t11 = (v4675 >> 0x20)
   t12 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t13 = (v4684 ^ v4662)
   t14 = (v4691 * v4651)
   t15 = (v4698 ^ v4647)
   t16 = (v4711 ^ v4709)
   t17 = (v4713 * v4709)
   t18 = (v4724 >> 0x3c)
   t19 = (v4733 >> 0x20)
   t20 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t21 = (v4749 ^ v4702)
   t22 = (v4742 ^ v4720)
   t23 = (v4758 * v4709)
   t24 = (v4765 ^ v4647)
   t25 = (v4776 ^ v4769)
   t26 = (v4778 | v4751)
   t27 = (v4794 ^ v4792)
   t28 = (v4796 * v4792)
   t29 = (v4807 >> 0x3c)
   t30 = (v4816 >> 0x20)
   t31 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t32 = (v4825 ^ v4803)
   t33 = (v4832 * v4792)
   t34 = (v4839 ^ v4647)
   t35 = (v4850 ^ v4843)
   t36 = (v4852 | v4785)
   t37 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4889)
   t39 = (v4901 ^ v4899)
   t40 = (v4903 * v4899)
   t41 = (v4914 >> 0x3c)
   t42 = (v4923 >> 0x20)
   t43 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t44 = (v4932 ^ v4910)
   t45 = (v4939 * v4899)
   t46 = (v4946 ^ v4647)
   t47 = (v4957 - v4576)
   t48 = (v4981 + v4973)
   t49 = (v4993 ^ v4991)
   t50 = (v4995 * v4991)
   t51 = (v5006 >> 0x3c)
   t52 = (v5015 >> 0x20)
   t53 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
   t54 = (v5024 ^ v5002)
   t55 = (v5040 ^ v5038)
   t56 = (v5042 * v5038)
   t57 = (v5053 >> 0x3c)
   t58 = (v5062 >> 0x20)
   t59 = (v5064 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t60 = (v5031 * v4991)
   t61 = (v5071 ^ v5049)
   t62 = (v5082 * v5038)
   t63 = (v5078 ^ v5089)
   t64 = (v5102 ^ v5100)
   t65 = (v5104 * v5100)
   t66 = (v5115 >> 0x3c)
   t67 = (v5124 >> 0x20)
   t68 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t69 = (v5140 ^ v5093)
   t70 = (v5133 ^ v5111)
   t71 = (v5149 * v5100)
   t72 = (v5156 ^ v5089)
   t73 = (v5167 ^ v5160)
   t74 = (v5169 | v5142)
   t75 = (v5185 ^ v5183)
   t76 = (v5187 * v5183)
   t77 = (v5198 >> 0x3c)
   t78 = (v5207 >> 0x20)
   t79 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t80 = (v5216 ^ v5194)
   t81 = (v5223 * v5183)
   t82 = (v5230 ^ v5089)
   t83 = (v5241 ^ v5234)
   t84 = (v4983 * v4897)
   t85 = (v5278 - v5263)
   t86 = (v5243 | v5176)
   t87 = concat(0x0, ((v5316 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5322)
   t89 = (v5334 ^ v5332)
   t90 = (v5336 * v5332)
   t91 = (v5347 >> 0x3c)
   t92 = (v5356 >> 0x20)
   t93 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
   t94 = (v5365 ^ v5343)
   t95 = (v5372 * v5332)
   t96 = (v5379 ^ v5089)
   t97 = (v5392 - v4576)
   t98 = (v5408 - v5263)
   t99 = (v5416 - v5296)
  t100 = (v5432 + v5424)
  t101 = (v5458 + v5263)
  t102 = (v5466 + v5296)
  t103 = (v5434 * v5330)
  t104 = (v5474 + v5523)
  t105 = (v5620 - v5630)
  t106 = (v5250 | v5650)
  t107 = (v5668 | v5510)
  t108 = (v5642 * v5675)
  t109 = (v5682 + v5634)
  t110 = (v5718 & v4582)
  t111 = (v5720 + v5720)
  t112 = (v5735 + v4582)
  t113 = (v5737 - v5727)
  t114 = (v5755 + v5527)
  t115 = (v5757 + 0x13249)
  t116 = (v5527 + v5755)
  t117 = (v5797 - v5799)
  t118 = (v5817 & v5815)
  t119 = (v5745 & v5815)
  t120 = (v5833 >> 0x27)
  t121 = (v4582 >> 0x26)
  t122 = zext<?>(v5849)
  t123 = zext<?>(v5865)
  t124 = (v5747 & v5815)
  t125 = zext<?>(v5889)
  t126 = zext<?>(v5898)
  t127 = (v5899 << 0x27)
  t128 = (v5874 - v5799)
  t129 = (v5914 + v5907)
  t130 = (v5930 + v5950)
  t131 = (v5942 - v5950)
  t132 = (v5962 * v5686)
  t133 = (v5970 + v5954)
  t134 = zext<?>(v5999)
  t135 = zext<?>(v6007)
  t136 = zext<?>(v6020)
  t137 = zext<?>(v6025)
  t138 = zext<?>(v6033)
  t139 = (v6059 >> 0x1a)
  t140 = zext<?>(v6068)
  t141 = zext<?>(v6071)
  t142 = zext<?>(v6079)
  t143 = zext<?>(v6082)
  t144 = concat(0x0, (((~(v6116) & ~(v6120)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6151)
  t146 = zext<?>(v6167)
  t147 = zext<?>(v6176)
  t148 = (v6168 << 0x1a)
  t149 = (v5997 >> 0x34)
  t150 = zext<?>(v6214)
  t151 = concat(0x0, (((~(v6286) & ~(v6290)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6335)
  t153 = zext<?>(v6344)
  t154 = concat(0x0, ((v6365 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6369)
  t156 = zext<?>(v6377)
  t157 = zext<?>(v6385)
  t158 = zext<?>(v6394)
  t159 = zext<?>(v6411)
  t160 = (v6420 & v6191)
  t161 = (v6412 << 0x34)
  t162 = (v6422 | v6429)
  t163 = (v6463 - v6436)
  t164 = (v6480 | v6489)
  t165 = (v6465 * v6509)
  t166 = (v6516 + v6436)
  t167 = (v6543 * v6509)
  t168 = (v6574 - v6436)
  t169 = (v6576 * v6509)
  t170 = (v6584 + v6436)
  t171 = (v6482 * v6611)
  t172 = (v5383 + v6644)
  t173 = (v6658 - v6654)
  t174 = (v6674 + v6666)
  t175 = (v6676 * v6694)
  t176 = (v6686 + v6696)
  t177 = (v6814 * v4897)
  t178 = (v6694 | v5294)
  t179 = (v6804 - v6822)
  t180 = (v6833 + v6796)
  t181 = (v6841 * v6826)
  t182 = (v6853 + v6855)
  t183 = (v6857 + 0x13249)
  t184 = (v6889 + v6822)
  t185 = (v6897 + v6849)
  t186 = (v6913 + v6905)
  t187 = (v6915 + v6865)
  t188 = (v7009 ^ v7007)
  t189 = concat(0x0, (((~(v7043) & ~(v7047)) == 1) ? 0x1 : 0x0))
  t190 = (v7087 - v7011)
  t191 = (v7097 + v7089)
  t192 = (v7099 * v7049)
  t193 = (v7011 + v7055)
  t194 = (v7124 + v7120)
  t195 = (v7494 ^ v7007)
  t196 = (v7515 - v7496)
  t197 = zext<?>(v7653)
  t198 = concat(extract<63:8>(v7654), extract<7:0>(v7007))
  t199 = concat(0x0, (0x1 & extract<7:0>(v7007)))
  t200 = concat(0x0, ((0x1 & extract<7:0>(v7007)) ^ 0x1))
  t201 = zext<?>(v7722)
  t202 = (v7517 + v7507)
  t203 = (v7725 * v7723)
  t204 = (v7517 + v7733)
  t205 = (v7741 - v7727)
  t206 = (v7496 + v7140)
  t207 = (v7757 + v7727)
  t208 = (v7749 * v7049)
  t209 = (v7765 + v7773)
  t210 = (v7800 ^ v7007)
  t211 = (v7819 - v7802)
  t212 = (v7829 + v7821)
  t213 = (v7839 ^ v7007)
  t214 = (v7848 - v7841)
  t215 = (v7507 + v7850)
  t216 = (v7858 * v7731)
  t217 = (v7809 - v7841)
  t218 = (v7870 - v7866)
  t219 = (v7907 + v7899)
  t220 = (v7878 - v7140)
  t221 = (v7909 + v7917)
  t222 = (v7925 * v7049)
  t223 = concat(0x0, (((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0))
  t224 = (v7850 + v7733)
  t225 = (v7956 - v7933)
  t226 = (v7964 - v7866)
  t227 = (v7841 + v7140)
  t228 = (v7980 + v7866)
  t229 = (v7999 + v7933)
  t230 = (v7972 * v7954)
  t231 = (v8007 + v8015)
  t232 = (v8044 ^ v7007)
  t233 = (v8053 - v8046)
  t234 = (v8063 ^ v7007)
  t235 = (v8055 + v7811)
  t236 = (v7811 - v8065)
  t237 = (v8082 + v8074)
  t238 = (v8072 * v7731)
  t239 = (v8065 - v8046)
  t240 = (v8109 - v8092)
  t241 = (v8131 + v8117)
  t242 = (v8055 + v7068)
  t243 = (v8046 + v7005)
  t244 = (v8139 * v7049)
  t245 = (v8147 - v8163)
  t246 = (v8167 - v8092)
  t247 = (v8155 + v8092)
  t248 = (v8183 + v8163)
  t249 = (v8175 * v8019)
  t250 = (v8191 + v8199)
  t251 = (v8222 ^ v7007)
  t252 = (v8231 ^ v7007)
  t253 = (v8233 - v8224)
  t254 = (v8250 + v8242)
  t255 = (v8224 + v7140)
  t256 = (v8268 + v8260)
  t257 = (v8252 * v7049)
  t258 = (v8270 + v8278)
  t259 = (v8679 * v8096)
  t260 = zext<?>(v8699)
  t261 = concat(extract<63:8>(v8700), 0x0)
  t262 = zext<?>(v8709)
  t263 = zext<?>(v8725)
  t264 = (v8746 - v8691)
  t265 = (v8748 * v8726)
  t266 = (v8764 ^ v8760)
  t267 = (v8766 * v8760)
  t268 = (v8777 >> 0x3c)
  t269 = (v8786 >> 0x20)
  t270 = (v8788 >> (zext<64>(extract<7:0>(v8779)) & 0x3f))
  t271 = (v8802 - v8691)
  t272 = (v8804 - v8756)
  t273 = (v8795 ^ v8773)
  t274 = (v8820 * v8760)
  t275 = (v8833 ^ v8831)
  t276 = (v8835 * v8831)
  t277 = (v8846 >> 0x3c)
  t278 = (v8855 >> 0x20)
  t279 = (v8857 >> (zext<64>(extract<7:0>(v8848)) & 0x3f))
  t280 = (v8864 ^ v8842)
  t281 = (v8871 * v8831)
  t282 = (v8878 ^ v8827)
  t283 = (v8891 ^ v8889)
  t284 = (v8893 * v8889)
  t285 = (v8904 >> 0x3c)
  t286 = (v8913 >> 0x20)
  t287 = (v8915 >> (zext<64>(extract<7:0>(v8906)) & 0x3f))
  t288 = (v8929 ^ v8882)
  t289 = (v8922 ^ v8900)
  t290 = (v8938 * v8889)
  t291 = (v8945 ^ v8827)
  t292 = (v8956 ^ v8949)
  t293 = (v8958 | v8931)
  t294 = (v8974 ^ v8972)
  t295 = (v8976 * v8972)
  t296 = (v8987 >> 0x3c)
  t297 = (v8996 >> 0x20)
  t298 = (v8998 >> (zext<64>(extract<7:0>(v8989)) & 0x3f))
  t299 = (v9005 ^ v8983)
  t300 = (v9012 * v8972)
  t301 = (v9019 ^ v8827)
  t302 = (v9030 ^ v9023)
  t303 = (v9032 | v8965)
  t304 = concat(0x0, ((v9063 == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v9069)
  t306 = (v9081 ^ v9079)
  t307 = (v9083 * v9079)
  t308 = (v9094 >> 0x3c)
  t309 = (v9103 >> 0x20)
  t310 = (v9105 >> (zext<64>(extract<7:0>(v9096)) & 0x3f))
  t311 = (v9112 ^ v9090)
  t312 = (v9119 * v9079)
  t313 = (v9126 ^ v8827)
  t314 = (v9130 - v8691)
  t315 = (v9137 - v8756)
  t316 = (v9161 + v9153)
  t317 = (v9173 ^ v9171)
  t318 = (v9175 * v9171)
  t319 = (v9186 >> 0x3c)
  t320 = (v9195 >> 0x20)
  t321 = (v9197 >> (zext<64>(extract<7:0>(v9188)) & 0x3f))
  t322 = (v9204 ^ v9182)
  t323 = (v9220 ^ v9218)
  t324 = (v9222 * v9218)
  t325 = (v9233 >> 0x3c)
  t326 = (v9242 >> 0x20)
  t327 = (v9244 >> (zext<64>(extract<7:0>(v9235)) & 0x3f))
  t328 = (v9211 * v9171)
  t329 = (v9251 ^ v9229)
  t330 = (v9262 * v9218)
  t331 = (v9258 ^ v9269)
  t332 = (v9282 ^ v9280)
  t333 = (v9284 * v9280)
  t334 = (v9295 >> 0x3c)
  t335 = (v9304 >> 0x20)
  t336 = (v9306 >> (zext<64>(extract<7:0>(v9297)) & 0x3f))
  t337 = (v9320 ^ v9273)
  t338 = (v9313 ^ v9291)
  t339 = (v9329 * v9280)
  t340 = (v9336 ^ v9269)
  t341 = (v9347 ^ v9340)
  t342 = (v9349 | v9322)
  t343 = (v9365 ^ v9363)
  t344 = (v9367 * v9363)
  t345 = (v9378 >> 0x3c)
  t346 = (v9387 >> 0x20)
  t347 = (v9389 >> (zext<64>(extract<7:0>(v9380)) & 0x3f))
  t348 = (v9396 ^ v9374)
  t349 = (v9403 * v9363)
  t350 = (v9410 ^ v9269)
  t351 = (v9421 ^ v9414)
  t352 = (v9163 * v9077)
  t353 = zext<?>(v9449)
  t354 = concat(extract<63:8>(v9450), ((((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8712)))
  t355 = (v9459 - v9443)
  t356 = zext<?>(v9476)
  t357 = (v9467 * v9477)
  t358 = (v9423 | v9356)
  t359 = concat(0x0, ((v9499 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9505)
  t361 = (v9517 ^ v9515)
  t362 = (v9519 * v9515)
  t363 = (v9530 >> 0x3c)
  t364 = (v9539 >> 0x20)
  t365 = (v9541 >> (zext<64>(extract<7:0>(v9532)) & 0x3f))
  t366 = (v9548 ^ v9526)
  t367 = (v9555 * v9515)
  t368 = (v9562 ^ v9269)
  t369 = (v9573 - v8691)
  t370 = (v9575 - v8756)
  t371 = (v9591 - v9443)
  t372 = (v9599 - v9479)
  t373 = (v9615 + v9607)
  t374 = (v8691 + v6966)
  t375 = (v9625 + v8756)
  t376 = (v9641 + v9443)
  t377 = (v9649 + v9479)
  t378 = zext<?>(v9667)
  t379 = concat(extract<63:8>(v9668), (extract<7:0>(v9665) ^ 0x59))
  t380 = concat(extract<63:8>(v9668), ((extract<7:0>(v9665) ^ 0x59) + 0xfc))
  t381 = (v9617 * v9513)
  t382 = (v9657 + v9707)
  t383 = (v9738 * v9721)
  t384 = (v9757 ^ v9665)
  t385 = (v9759 + v7140)
  t386 = (v9774 - v9753)
  t387 = (v9790 + v9782)
  t388 = (v9802 - v9753)
  t389 = (v9792 * v9812)
  t390 = (v9800 + v9814)
  t391 = (v9804 - v9814)
  t392 = (v9430 | v9834)
  t393 = (v9852 | v9694)
  t394 = (v9826 * v9859)
  t395 = (v9866 + v9818)
  t396 = (v9902 & v8762)
  t397 = (v9904 + v9904)
  t398 = (v9919 + v8762)
  t399 = (v9921 - v9911)
  t400 = (v9939 + v9711)
  t401 = (v9941 + 0x13249)
  t402 = (v9711 + v9939)
  t403 = (v9981 - v9983)
  t404 = (v9993 * v9985)
  t405 = (v10001 & v9999)
  t406 = (v9929 & v9999)
  t407 = (v10017 >> 0x27)
  t408 = (v8762 >> 0x26)
  t409 = zext<?>(v10033)
  t410 = zext<?>(v10049)
  t411 = (v9931 & v9999)
  t412 = zext<?>(v10073)
  t413 = zext<?>(v10082)
  t414 = (v10083 << 0x27)
  t415 = (v10058 - v9983)
  t416 = (v10098 + v10091)
  t417 = (v9995 + v9983)
  t418 = (v10106 - v9995)
  t419 = (v10124 - v9995)
  t420 = (v10116 * v9812)
  t421 = (v10114 + v10134)
  t422 = (v10126 - v10134)
  t423 = (v10146 * v9870)
  t424 = (v10154 + v10138)
  t425 = zext<?>(v10183)
  t426 = zext<?>(v10191)
  t427 = zext<?>(v10204)
  t428 = zext<?>(v10209)
  t429 = zext<?>(v10217)
  t430 = (v10243 >> 0x1a)
  t431 = zext<?>(v10252)
  t432 = zext<?>(v10255)
  t433 = zext<?>(v10263)
  t434 = zext<?>(v10266)
  t435 = concat(0x0, (((~(v10300) & ~(v10304)) == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v10335)
  t437 = zext<?>(v10351)
  t438 = zext<?>(v10360)
  t439 = (v10352 << 0x1a)
  t440 = (v10181 >> 0x34)
  t441 = zext<?>(v10398)
  t442 = concat(0x0, (((~(v10470) & ~(v10474)) == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v10519)
  t444 = zext<?>(v10528)
  t445 = concat(0x0, ((v10549 == 1) ? 0x1 : 0x0))
  t446 = zext<?>(v10553)
  t447 = zext<?>(v10561)
  t448 = zext<?>(v10569)
  t449 = zext<?>(v10578)
  t450 = zext<?>(v10595)
  t451 = (v10604 & v10375)
  t452 = (v10596 << 0x34)
  t453 = (v10606 | v10613)
  t454 = concat(extract<63:8>(v10627), ~(extract<7:0>(v10627)))
  t455 = concat(extract<63:8>(v10627), (~(extract<7:0>(v10627)) | ((v7022 == 1) ? 0x1 : 0x0)))
  t456 = zext<?>(v10639)
  t457 = zext<?>(v10642)
  t458 = (v10650 - v10620)
  t459 = zext<?>(v10660)
  t460 = (v10661 | v10668)
  t461 = (v10668 | v10677)
  t462 = (v10679 | v10686)
  t463 = (v10652 * v10697)
  t464 = (v10704 + v10620)
  t465 = (v10731 * v10697)
  t466 = (v10762 - v10620)
  t467 = (v10764 * v10697)
  t468 = (v10772 + v10620)
  t469 = (v10670 * v10799)
  t470 = (v10830 + v10832)
  t471 = (v10834 * v9834)
  t472 = (v9566 + v10832)
  t473 = (v10846 - v10842)
  t474 = (v10862 + v10854)
  t475 = (v10872 + v10842)
  t476 = (v10864 * v10882)
  t477 = (v10874 + v10884)
  t478 = (v10907 + v10832)
  t479 = (v10942 * v10686)
  t480 = -(v10950)
  t481 = (v10962 + v10954)
  t482 = (v10964 * v10677)
  t483 = (v10954 - v10972)
  t484 = (v10976 + v10984)
  t485 = (v11000 + v10992)
  t486 = (v11002 * v9077)
  t487 = (v10882 | v9477)
  t488 = (v10992 - v11010)
  t489 = (v11021 + v10984)
  t490 = (v11029 * v11014)
  t491 = (v11041 + v11043)
  t492 = (v11045 + 0x13249)
  t493 = (v11061 + v10972)
  t494 = (v11077 + v11010)
  t495 = (v11085 + v11037)
  t496 = (v11101 + v11093)
  t497 = (v11103 + v11053)
  t498 = (v11285 * v11283)
  t499 = (v11291 >> 0x20)
  t500 = (v11300 >> 0x3c)
  t501 = (v11293 >> (zext<64>(extract<7:0>(v11302)) & 0x3f))
  t502 = (v11309 ^ v11287)
  t503 = (v11318 * v11283)
  t504 = (v11325 ^ v11279)
  t505 = (v11281 << 0x30)
  t506 = (v11336 | v11175)
  t507 = (v11350 * v11329)
  t508 = -(v11352)
  t509 = (v11368 * v11329)
  t510 = (v11374 ^ v11279)
  t511 = (v11376 ^ v11370)
  t512 = (v11390 * v11329)
  t513 = (v11396 - v11392)
  t514 = extract<63:56>(v2048)
  t515 = extract<55:48>(v2048)
  t516 = extract<47:40>(v2048)
  t517 = extract<39:32>(v2048)
  t518 = extract<31:24>(v2048)
  t519 = extract<23:16>(v2048)
  t520 = extract<15:8>(v2048)
  t521 = extract<63:56>(v2050)
  t522 = extract<55:48>(v2050)
  t523 = extract<47:40>(v2050)
  t524 = extract<39:32>(v2050)
  t525 = extract<31:24>(v2050)
  t526 = extract<23:16>(v2050)
  t527 = extract<15:8>(v2050)
  t528 = extract<63:56>(v2054)
  t529 = extract<55:48>(v2054)
  t530 = extract<47:40>(v2054)
  t531 = extract<39:32>(v2054)
  t532 = extract<31:24>(v2054)
  t533 = extract<23:16>(v2054)
  t534 = extract<15:8>(v2054)
  t535 = extract<63:56>(v2058)
  t536 = extract<55:48>(v2058)
  t537 = extract<47:40>(v2058)
  t538 = extract<39:32>(v2058)
  t539 = extract<31:24>(v2058)
  t540 = extract<23:16>(v2058)
  t541 = extract<15:8>(v2058)
  t542 = extract<63:56>(v2056)
  t543 = extract<55:48>(v2056)
  t544 = extract<47:40>(v2056)
  t545 = extract<39:32>(v2056)
  t546 = extract<31:24>(v2056)
  t547 = extract<23:16>(v2056)
  t548 = extract<15:8>(v2056)
  t549 = extract<63:56>(v2051)
  t550 = extract<55:48>(v2051)
  t551 = extract<47:40>(v2051)
  t552 = extract<39:32>(v2051)
  t553 = extract<31:24>(v2051)
  t554 = extract<23:16>(v2051)
  t555 = extract<15:8>(v2051)
  t556 = extract<63:56>(v2053)
  t557 = extract<55:48>(v2053)
  t558 = extract<47:40>(v2053)
  t559 = extract<39:32>(v2053)
  t560 = extract<31:24>(v2053)
  t561 = extract<23:16>(v2053)
  t562 = extract<15:8>(v2053)
  t563 = extract<63:56>(v2055)
  t564 = extract<55:48>(v2055)
  t565 = extract<47:40>(v2055)
  t566 = extract<39:32>(v2055)
  t567 = extract<31:24>(v2055)
  t568 = extract<23:16>(v2055)
  t569 = extract<15:8>(v2055)
  t570 = extract<63:56>(v2057)
  t571 = extract<55:48>(v2057)
  t572 = extract<47:40>(v2057)
  t573 = extract<39:32>(v2057)
  t574 = extract<31:24>(v2057)
  t575 = extract<23:16>(v2057)
  t576 = extract<15:8>(v2057)
  t577 = extract<63:56>(v2403)
  t578 = extract<55:48>(v2403)
  t579 = extract<47:40>(v2403)
  t580 = extract<39:32>(v2403)
  t581 = extract<31:24>(v2403)
  t582 = extract<23:16>(v2403)
  t583 = extract<15:8>(v2403)
  t584 = extract<63:56>(v2059)
  t585 = extract<55:48>(v2059)
  t586 = extract<47:40>(v2059)
  t587 = extract<39:32>(v2059)
  t588 = extract<31:24>(v2059)
  t589 = extract<23:16>(v2059)
  t590 = extract<15:8>(v2059)
  t591 = extract<63:56>(v2049)
  t592 = extract<55:48>(v2049)
  t593 = extract<47:40>(v2049)
  t594 = extract<39:32>(v2049)
  t595 = extract<31:24>(v2049)
  t596 = extract<23:16>(v2049)
  t597 = extract<15:8>(v2049)
  t598 = extract<63:56>(v2805)
  t599 = extract<55:48>(v2805)
  t600 = extract<47:40>(v2805)
  t601 = extract<39:32>(v2805)
  t602 = extract<31:24>(v2805)
  t603 = extract<23:16>(v2805)
  t604 = extract<15:8>(v2805)
  t605 = extract<63:56>(v2818)
  t606 = extract<55:48>(v2818)
  t607 = extract<47:40>(v2818)
  t608 = extract<39:32>(v2818)
  t609 = extract<31:24>(v2818)
  t610 = extract<23:16>(v2818)
  t611 = extract<15:8>(v2818)
  t612 = extract<63:56>(v2933)
  t613 = extract<55:48>(v2933)
  t614 = extract<47:40>(v2933)
  t615 = extract<39:32>(v2933)
  t616 = extract<31:24>(v2933)
  t617 = extract<23:16>(v2933)
  t618 = extract<15:8>(v2933)
  t619 = extract<63:56>(v2968)
  t620 = extract<55:48>(v2968)
  t621 = extract<47:40>(v2968)
  t622 = extract<39:32>(v2968)
  t623 = extract<31:24>(v2968)
  t624 = extract<23:16>(v2968)
  t625 = extract<15:8>(v2968)
  t626 = extract<63:56>(v2994)
  t627 = extract<55:48>(v2994)
  t628 = extract<47:40>(v2994)
  t629 = extract<39:32>(v2994)
  t630 = extract<31:24>(v2994)
  t631 = extract<23:16>(v2994)
  t632 = extract<15:8>(v2994)
  t633 = extract<63:56>(v3007)
  t634 = extract<55:48>(v3007)
  t635 = extract<47:40>(v3007)
  t636 = extract<39:32>(v3007)
  t637 = extract<31:24>(v3007)
  t638 = extract<23:16>(v3007)
  t639 = extract<15:8>(v3007)
  t640 = extract<63:56>(v3020)
  t641 = extract<55:48>(v3020)
  t642 = extract<47:40>(v3020)
  t643 = extract<39:32>(v3020)
  t644 = extract<31:24>(v3020)
  t645 = extract<23:16>(v3020)
  t646 = extract<15:8>(v3020)
  t647 = extract<63:56>(v3033)
  t648 = extract<55:48>(v3033)
  t649 = extract<47:40>(v3033)
  t650 = extract<39:32>(v3033)
  t651 = extract<31:24>(v3033)
  t652 = extract<23:16>(v3033)
  t653 = extract<15:8>(v3033)
  t654 = (extract<31:0>(v4887) & 0x1)
  t655 = extract<63:56>(v4897)
  t656 = extract<55:48>(v4897)
  t657 = extract<47:40>(v4897)
  t658 = extract<39:32>(v4897)
  t659 = extract<31:24>(v4889)
  t660 = extract<23:16>(v4889)
  t661 = extract<15:8>(v4889)
  t662 = (extract<31:0>(v5320) & 0x1)
  t663 = extract<63:56>(v5330)
  t664 = extract<55:48>(v5330)
  t665 = extract<47:40>(v5330)
  t666 = extract<39:32>(v5330)
  t667 = extract<31:24>(v5322)
  t668 = extract<23:16>(v5322)
  t669 = extract<15:8>(v5322)
  t670 = extract<63:56>(v5675)
  t671 = extract<55:48>(v5675)
  t672 = extract<47:40>(v5675)
  t673 = extract<39:32>(v5675)
  t674 = extract<31:24>(v5675)
  t675 = extract<23:16>(v5675)
  t676 = extract<15:8>(v5675)
  t677 = extract<63:56>(v5699)
  t678 = extract<55:48>(v5699)
  t679 = extract<47:40>(v5699)
  t680 = extract<39:32>(v5699)
  t681 = extract<31:24>(v5699)
  t682 = extract<23:16>(v5699)
  t683 = extract<15:8>(v5699)
  t684 = extract<63:56>(v5759)
  t685 = extract<55:48>(v5759)
  t686 = extract<47:40>(v5759)
  t687 = extract<39:32>(v5759)
  t688 = extract<31:24>(v5759)
  t689 = extract<23:16>(v5759)
  t690 = extract<15:8>(v5759)
  t691 = extract<63:56>(v5778)
  t692 = extract<55:48>(v5778)
  t693 = extract<47:40>(v5778)
  t694 = extract<39:32>(v5778)
  t695 = extract<31:24>(v5778)
  t696 = extract<23:16>(v5778)
  t697 = extract<15:8>(v5778)
  t698 = (extract<31:0>(v5842) & 0x117a25b)
  t699 = (v5826 - v5819)
  t700 = (extract<31:0>(v5835) + zext<?>(v5859))
  t701 = (v5826 - v5874)
  t702 = (v5865 - (v5849 + zext<?>(v5883)))
  t703 = (v5889 + 0x18bd12d)
  t704 = extract<63:56>(v5974)
  t705 = extract<55:48>(v5974)
  t706 = extract<47:40>(v5974)
  t707 = extract<39:32>(v5974)
  t708 = extract<31:24>(v5974)
  t709 = extract<23:16>(v5974)
  t710 = extract<15:8>(v5974)
  t711 = extract<31:0>(v5997)
  t712 = (v6020 & 0x3ffffff)
  t713 = (v6007 & 0x3ffffff)
  t714 = extract<31:0>(v6061)
  t715 = (v6068 & 0x3ffffff)
  t716 = -(v6033)
  t717 = (v6079 & 0x3ffffff)
  t718 = -(extract<31:0>(v6122))
  t719 = (0x3ffffff & v6167)
  t720 = extract<31:0>(v6198)
  t721 = (v6176 - v6151)
  t722 = extract<63:56>(v6294)
  t723 = extract<55:48>(v6294)
  t724 = extract<47:40>(v6294)
  t725 = extract<39:32>(v6294)
  t726 = extract<31:24>(v6294)
  t727 = extract<23:16>(v6294)
  t728 = extract<15:8>(v6294)
  t729 = extract<63:56>(v6307)
  t730 = extract<55:48>(v6307)
  t731 = extract<47:40>(v6307)
  t732 = extract<39:32>(v6307)
  t733 = extract<31:24>(v6307)
  t734 = extract<23:16>(v6307)
  t735 = extract<15:8>(v6307)
  t736 = extract<63:56>(v6320)
  t737 = extract<55:48>(v6320)
  t738 = extract<47:40>(v6320)
  t739 = extract<39:32>(v6320)
  t740 = extract<31:24>(v6320)
  t741 = extract<23:16>(v6320)
  t742 = extract<15:8>(v6320)
  t743 = (v6082 + extract<31:0>(v6122))
  t744 = -(v6335)
  t745 = (v6344 & 0x3ffffff)
  t746 = (extract<31:0>(v6367) & extract<31:0>(v6122))
  t747 = (v6369 | extract<31:0>(v6333))
  t748 = (v6377 + v6214)
  t749 = (v6394 - v6385)
  t750 = extract<63:56>(v6520)
  t751 = extract<55:48>(v6520)
  t752 = extract<47:40>(v6520)
  t753 = extract<39:32>(v6520)
  t754 = extract<31:24>(v6520)
  t755 = extract<23:16>(v6520)
  t756 = extract<15:8>(v6520)
  t757 = extract<63:56>(v6555)
  t758 = extract<55:48>(v6555)
  t759 = extract<47:40>(v6555)
  t760 = extract<39:32>(v6555)
  t761 = extract<31:24>(v6555)
  t762 = extract<23:16>(v6555)
  t763 = extract<15:8>(v6555)
  t764 = extract<63:56>(v6588)
  t765 = extract<55:48>(v6588)
  t766 = extract<47:40>(v6588)
  t767 = extract<39:32>(v6588)
  t768 = extract<31:24>(v6588)
  t769 = extract<23:16>(v6588)
  t770 = extract<15:8>(v6588)
  t771 = extract<63:56>(v6623)
  t772 = extract<55:48>(v6623)
  t773 = extract<47:40>(v6623)
  t774 = extract<39:32>(v6623)
  t775 = extract<31:24>(v6623)
  t776 = extract<23:16>(v6623)
  t777 = extract<15:8>(v6623)
  t778 = extract<63:56>(v6700)
  t779 = extract<55:48>(v6700)
  t780 = extract<47:40>(v6700)
  t781 = extract<39:32>(v6700)
  t782 = extract<31:24>(v6700)
  t783 = extract<23:16>(v6700)
  t784 = extract<15:8>(v6700)
  t785 = extract<63:56>(v6939)
  t786 = extract<55:48>(v6939)
  t787 = extract<47:40>(v6939)
  t788 = extract<39:32>(v6939)
  t789 = extract<31:24>(v6939)
  t790 = extract<23:16>(v6939)
  t791 = extract<15:8>(v6939)
  t792 = extract<63:56>(v6966)
  t793 = extract<55:48>(v6966)
  t794 = extract<47:40>(v6966)
  t795 = extract<39:32>(v6966)
  t796 = extract<31:24>(v6966)
  t797 = extract<23:16>(v6966)
  t798 = extract<15:8>(v6966)
  t799 = extract<63:56>(v6979)
  t800 = extract<55:48>(v6979)
  t801 = extract<47:40>(v6979)
  t802 = extract<39:32>(v6979)
  t803 = extract<31:24>(v6979)
  t804 = extract<23:16>(v6979)
  t805 = extract<15:8>(v6979)
  t806 = extract<63:56>(v6992)
  t807 = extract<55:48>(v6992)
  t808 = extract<47:40>(v6992)
  t809 = extract<39:32>(v6992)
  t810 = extract<31:24>(v6992)
  t811 = extract<23:16>(v6992)
  t812 = extract<15:8>(v6992)
  t813 = (v7007 - v7018)
  t814 = ((v7022 == 1) ? 0x1 : 0x0)
  t815 = (v7007 - v7032)
  t816 = extract<63:56>(v7107)
  t817 = extract<55:48>(v7107)
  t818 = extract<47:40>(v7107)
  t819 = extract<39:32>(v7107)
  t820 = extract<31:24>(v7107)
  t821 = extract<23:16>(v7107)
  t822 = extract<15:8>(v7107)
  t823 = extract<63:56>(v7142)
  t824 = extract<55:48>(v7142)
  t825 = extract<47:40>(v7142)
  t826 = extract<39:32>(v7142)
  t827 = extract<31:24>(v7142)
  t828 = extract<23:16>(v7142)
  t829 = extract<15:8>(v7142)
  t830 = extract<63:56>(v7168)
  t831 = extract<55:48>(v7168)
  t832 = extract<47:40>(v7168)
  t833 = extract<39:32>(v7168)
  t834 = extract<31:24>(v7168)
  t835 = extract<23:16>(v7168)
  t836 = extract<15:8>(v7168)
  t837 = extract<63:56>(v7181)
  t838 = extract<55:48>(v7181)
  t839 = extract<47:40>(v7181)
  t840 = extract<39:32>(v7181)
  t841 = extract<31:24>(v7181)
  t842 = extract<23:16>(v7181)
  t843 = extract<15:8>(v7181)
  t844 = extract<63:56>(v7194)
  t845 = extract<55:48>(v7194)
  t846 = extract<47:40>(v7194)
  t847 = extract<39:32>(v7194)
  t848 = extract<31:24>(v7194)
  t849 = extract<23:16>(v7194)
  t850 = extract<15:8>(v7194)
  t851 = extract<63:56>(v7207)
  t852 = extract<55:48>(v7207)
  t853 = extract<47:40>(v7207)
  t854 = extract<39:32>(v7207)
  t855 = extract<31:24>(v7207)
  t856 = extract<23:16>(v7207)
  t857 = extract<15:8>(v7207)
  t858 = extract<31:0>(v7007)
  t859 = ((0x1 & extract<7:0>(v7007)) ^ 0x1)
  t860 = zext<?>(v7721)
  t861 = (v7007 - v7937)
  t862 = extract<63:56>(v7731)
  t863 = extract<55:48>(v7731)
  t864 = extract<47:40>(v7731)
  t865 = extract<39:32>(v7731)
  t866 = extract<31:24>(v7722)
  t867 = extract<23:16>(v7722)
  t868 = extract<15:8>(v7722)
  t869 = extract<63:56>(v8203)
  t870 = extract<55:48>(v8203)
  t871 = extract<47:40>(v8203)
  t872 = extract<39:32>(v8203)
  t873 = extract<31:24>(v8203)
  t874 = extract<23:16>(v8203)
  t875 = extract<15:8>(v8203)
  t876 = extract<63:56>(v8282)
  t877 = extract<55:48>(v8282)
  t878 = extract<47:40>(v8282)
  t879 = extract<39:32>(v8282)
  t880 = extract<31:24>(v8282)
  t881 = extract<23:16>(v8282)
  t882 = extract<15:8>(v8282)
  t883 = extract<31:0>(v7049)
  t884 = extract<31:0>(v8240)
  t885 = extract<63:56>(v8240)
  t886 = extract<55:48>(v8240)
  t887 = extract<47:40>(v8240)
  t888 = extract<39:32>(v8240)
  t889 = extract<31:24>(v8240)
  t890 = extract<23:16>(v8240)
  t891 = extract<15:8>(v8240)
  t892 = (v8709 & extract<31:0>(v7049))
  t893 = extract<63:56>(v8726)
  t894 = extract<55:48>(v8726)
  t895 = extract<47:40>(v8726)
  t896 = extract<39:32>(v8726)
  t897 = extract<31:24>(v8725)
  t898 = extract<23:16>(v8725)
  t899 = extract<15:8>(v8725)
  t900 = (extract<31:0>(v9067) & extract<31:0>(v8744))
  t901 = extract<63:56>(v9077)
  t902 = extract<55:48>(v9077)
  t903 = extract<47:40>(v9077)
  t904 = extract<39:32>(v9077)
  t905 = extract<31:24>(v9069)
  t906 = extract<23:16>(v9069)
  t907 = extract<15:8>(v9069)
  t908 = extract<31:0>(v9447)
  t909 = ((((~(v7948) & ~(v7952)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8712))
  t910 = zext<?>(v9475)
  t911 = extract<63:56>(v9477)
  t912 = extract<55:48>(v9477)
  t913 = extract<47:40>(v9477)
  t914 = extract<39:32>(v9477)
  t915 = extract<31:24>(v9476)
  t916 = extract<23:16>(v9476)
  t917 = extract<15:8>(v9476)
  t918 = (extract<31:0>(v9503) & extract<31:0>(v9447))
  t919 = extract<31:0>(v9665)
  t920 = extract<63:56>(v9513)
  t921 = extract<55:48>(v9513)
  t922 = extract<47:40>(v9513)
  t923 = extract<39:32>(v9513)
  t924 = extract<31:24>(v9505)
  t925 = extract<23:16>(v9505)
  t926 = extract<15:8>(v9505)
  t927 = extract<63:56>(v9731)
  t928 = extract<55:48>(v9731)
  t929 = extract<47:40>(v9731)
  t930 = extract<39:32>(v9731)
  t931 = extract<63:56>(v9834)
  t932 = extract<55:48>(v9834)
  t933 = extract<47:40>(v9834)
  t934 = extract<39:32>(v9834)
  t935 = extract<63:56>(v9859)
  t936 = extract<55:48>(v9859)
  t937 = extract<47:40>(v9859)
  t938 = extract<39:32>(v9859)
  t939 = extract<31:24>(v9859)
  t940 = extract<23:16>(v9859)
  t941 = extract<15:8>(v9859)
  t942 = extract<63:56>(v9883)
  t943 = extract<55:48>(v9883)
  t944 = extract<47:40>(v9883)
  t945 = extract<39:32>(v9883)
  t946 = extract<31:24>(v9883)
  t947 = extract<23:16>(v9883)
  t948 = extract<15:8>(v9883)
  t949 = extract<63:56>(v9943)
  t950 = extract<55:48>(v9943)
  t951 = extract<47:40>(v9943)
  t952 = extract<39:32>(v9943)
  t953 = extract<31:24>(v9943)
  t954 = extract<23:16>(v9943)
  t955 = extract<15:8>(v9943)
  t956 = extract<63:56>(v9962)
  t957 = extract<55:48>(v9962)
  t958 = extract<47:40>(v9962)
  t959 = extract<39:32>(v9962)
  t960 = extract<31:24>(v9962)
  t961 = extract<23:16>(v9962)
  t962 = extract<15:8>(v9962)
  t963 = (extract<31:0>(v10026) & 0x117a25b)
  t964 = (v10010 - v10003)
  t965 = (extract<31:0>(v10019) + zext<?>(v10043))
  t966 = (v10010 - v10058)
  t967 = (v10049 - (v10033 + zext<?>(v10067)))
  t968 = (v10073 + 0x18bd12d)
  t969 = extract<63:56>(v10158)
  t970 = extract<55:48>(v10158)
  t971 = extract<47:40>(v10158)
  t972 = extract<39:32>(v10158)
  t973 = extract<31:24>(v10158)
  t974 = extract<23:16>(v10158)
  t975 = extract<15:8>(v10158)
  t976 = extract<31:0>(v10181)
  t977 = (v10204 & 0x3ffffff)
  t978 = (v10191 & 0x3ffffff)
  t979 = extract<31:0>(v10245)
  t980 = (v10252 & 0x3ffffff)
  t981 = -(v10217)
  t982 = extract<63:56>(v10310)
  t983 = extract<55:48>(v10310)
  t984 = extract<47:40>(v10310)
  t985 = extract<39:32>(v10310)
  t986 = extract<31:24>(v10310)
  t987 = extract<23:16>(v10310)
  t988 = extract<15:8>(v10310)
  t989 = (v10263 & 0x3ffffff)
  t990 = -(extract<31:0>(v10306))
  t991 = (0x3ffffff & v10351)
  t992 = extract<31:0>(v10382)
  t993 = (v10360 - v10335)
  t994 = extract<63:56>(v10478)
  t995 = extract<55:48>(v10478)
  t996 = extract<47:40>(v10478)
  t997 = extract<39:32>(v10478)
  t998 = extract<31:24>(v10478)
  t999 = extract<23:16>(v10478)
  t1000 = extract<15:8>(v10478)
  t1001 = extract<63:56>(v10491)
  t1002 = extract<55:48>(v10491)
  t1003 = extract<47:40>(v10491)
  t1004 = extract<39:32>(v10491)
  t1005 = extract<31:24>(v10491)
  t1006 = extract<23:16>(v10491)
  t1007 = extract<15:8>(v10491)
  t1008 = extract<63:56>(v10504)
  t1009 = extract<55:48>(v10504)
  t1010 = extract<47:40>(v10504)
  t1011 = extract<39:32>(v10504)
  t1012 = extract<31:24>(v10504)
  t1013 = extract<23:16>(v10504)
  t1014 = extract<15:8>(v10504)
  t1015 = (v10266 + extract<31:0>(v10306))
  t1016 = -(v10519)
  t1017 = (v10528 & 0x3ffffff)
  t1018 = (extract<31:0>(v10551) & extract<31:0>(v10306))
  t1019 = (v10553 | extract<31:0>(v10517))
  t1020 = (v10561 + v10398)
  t1021 = (v10578 - v10569)
  t1022 = (~(extract<7:0>(v10627)) | ((v7022 == 1) ? 0x1 : 0x0))
  t1023 = zext<?>(v10638)
  t1024 = (v10639 & concat(v9747, v9748, v9749, v9750))
  t1025 = (v10642 & 0x1)
  t1026 = extract<63:56>(v10708)
  t1027 = extract<55:48>(v10708)
  t1028 = extract<47:40>(v10708)
  t1029 = extract<39:32>(v10708)
  t1030 = extract<31:24>(v10708)
  t1031 = extract<23:16>(v10708)
  t1032 = extract<15:8>(v10708)
  t1033 = extract<63:56>(v10743)
  t1034 = extract<55:48>(v10743)
  t1035 = extract<47:40>(v10743)
  t1036 = extract<39:32>(v10743)
  t1037 = extract<31:24>(v10743)
  t1038 = extract<23:16>(v10743)
  t1039 = extract<15:8>(v10743)
  t1040 = extract<63:56>(v10776)
  t1041 = extract<55:48>(v10776)
  t1042 = extract<47:40>(v10776)
  t1043 = extract<39:32>(v10776)
  t1044 = extract<31:24>(v10776)
  t1045 = extract<23:16>(v10776)
  t1046 = extract<15:8>(v10776)
  t1047 = extract<63:56>(v10811)
  t1048 = extract<55:48>(v10811)
  t1049 = extract<47:40>(v10811)
  t1050 = extract<39:32>(v10811)
  t1051 = extract<31:24>(v10811)
  t1052 = extract<23:16>(v10811)
  t1053 = extract<15:8>(v10811)
  t1054 = extract<63:56>(v10888)
  t1055 = extract<55:48>(v10888)
  t1056 = extract<47:40>(v10888)
  t1057 = extract<39:32>(v10888)
  t1058 = extract<31:24>(v10888)
  t1059 = extract<23:16>(v10888)
  t1060 = extract<15:8>(v10888)
  t1061 = extract<63:56>(v10909)
  t1062 = extract<55:48>(v10909)
  t1063 = extract<47:40>(v10909)
  t1064 = extract<39:32>(v10909)
  t1065 = extract<31:24>(v10909)
  t1066 = extract<23:16>(v10909)
  t1067 = extract<15:8>(v10909)
  t1068 = extract<63:56>(v11157)
  t1069 = extract<55:48>(v11157)
  t1070 = extract<47:40>(v11157)
  t1071 = extract<39:32>(v11157)
  t1072 = extract<31:24>(v11157)
  t1073 = extract<23:16>(v11157)
  t1074 = extract<15:8>(v11157)
  t1075 = extract<63:56>(v11165)
  t1076 = extract<55:48>(v11165)
  t1077 = extract<47:40>(v11165)
  t1078 = extract<39:32>(v11165)
  t1079 = extract<31:24>(v11165)
  t1080 = extract<23:16>(v11165)
  t1081 = extract<15:8>(v11165)
  t1082 = extract<63:56>(v11197)
  t1083 = extract<55:48>(v11197)
  t1084 = extract<47:40>(v11197)
  t1085 = extract<39:32>(v11197)
  t1086 = extract<31:24>(v11197)
  t1087 = extract<23:16>(v11197)
  t1088 = extract<15:8>(v11197)
  t1089 = extract<63:56>(v11195)
  t1090 = extract<55:48>(v11195)
  t1091 = extract<47:40>(v11195)
  t1092 = extract<39:32>(v11195)
  t1093 = extract<31:24>(v11195)
  t1094 = extract<23:16>(v11195)
  t1095 = extract<15:8>(v11195)
  t1096 = extract<7:0>(v11343)
  t1097 = (0x2 * extract<7:0>(v11343))
  t1098 = (0x3 * extract<7:0>(v11343))
  t1099 = (0x4 * extract<7:0>(v11343))
  t1100 = (0x5 * extract<7:0>(v11343))
  t1101 = (0x6 * extract<7:0>(v11343))
  t1102 = (0x7 * extract<7:0>(v11343))
  t1103 = (0x8 * extract<7:0>(v11343))
  t1104 = (0x9 * extract<7:0>(v11343))
  t1105 = (0xa * extract<7:0>(v11343))
  t1106 = (0xb * extract<7:0>(v11343))
  t1107 = (0xc * extract<7:0>(v11343))
  t1108 = (0xd * extract<7:0>(v11343))
  t1109 = (0xe * extract<7:0>(v11343))
  t1110 = (0xf * extract<7:0>(v11343))
  t1111 = (0x10 * extract<7:0>(v11343))
  t1112 = (0x11 * extract<7:0>(v11343))
  t1113 = (0x12 * extract<7:0>(v11343))
  t1114 = (0x13 * extract<7:0>(v11343))
  t1115 = (0x14 * extract<7:0>(v11343))
  t1116 = (0x15 * extract<7:0>(v11343))
  t1117 = (0x16 * extract<7:0>(v11343))
  t1118 = (0x17 * extract<7:0>(v11343))
  t1119 = (0x18 * extract<7:0>(v11343))
  t1120 = (0x19 * extract<7:0>(v11343))
  t1121 = (0x1a * extract<7:0>(v11343))
  t1122 = (0x1b * extract<7:0>(v11343))
  t1123 = (0x1c * extract<7:0>(v11343))
  t1124 = (0x1d * extract<7:0>(v11343))
  t1125 = (0x1e * extract<7:0>(v11343))
  t1126 = (0x1f * extract<7:0>(v11343))
  t1127 = (0x20 * extract<7:0>(v11343))
  t1128 = (0x21 * extract<7:0>(v11343))
  t1129 = (0x22 * extract<7:0>(v11343))
  t1130 = (0x23 * extract<7:0>(v11343))
  t1131 = (0x24 * extract<7:0>(v11343))
  t1132 = (0x25 * extract<7:0>(v11343))
  t1133 = (0x26 * extract<7:0>(v11343))
  t1134 = (0x27 * extract<7:0>(v11343))
  t1135 = (0x28 * extract<7:0>(v11343))
  t1136 = (0x29 * extract<7:0>(v11343))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14161058f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b308d5: mov rbp, rsp
    rbp = v2770;

    // 0x140b308df: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b308e7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b308f0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b308f9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b30901: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140b30942: mov rax, rsi
    rax = v2877;

    // 0x140b30945: mov rdx, rdi
    rdx = v2831;

    // 0x140b30953: mov rdi, rax
    rdi = v2894;

    // 0x140b30966: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b30975: imul r10, r9
    r10 = v2925;

    // 0x140b3097f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140b30987: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140b309a2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140b309b1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b309c0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b309cc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140b309f3: mov rbx, rax
    rbx = v3048;

    // 0x140b309f6: xor rbx, r10
    rbx = v3050;

    // 0x140b309fd: mov rcx, rbx
    rcx = v3061;

    // 0x140b30a04: mov r11, rbx
    r11 = v3061;

    // 0x140b30a1f: mov r12, rax
    r12 = v3048;

    // 0x140b30a22: xor r12, r15
    r12 = v3090;

    // 0x140b30a29: mov rcx, r12
    rcx = v3112;

    // 0x140b30a30: mov rdi, r12
    rdi = v3112;

    // 0x140b30a62: mov rbx, rax
    rbx = v3048;

    // 0x140b30a65: xor rbx, r11
    rbx = v3179;

    // 0x140b30a6c: mov rcx, rbx
    rcx = v3190;

    // 0x140b30a73: mov r15, rbx
    r15 = v3190;

    // 0x140b30a7a: shr r15, cl
    r15 = v3205;

    // 0x140b30a9e: mov r15, rax
    r15 = v3048;

    // 0x140b30aa1: xor r15, r11
    r15 = v3246;

    // 0x140b30aa8: mov rcx, r15
    rcx = v3257;

    // 0x140b30aaf: mov r12, r15
    r12 = v3257;

    // 0x140b30ab6: shr r12, cl
    r12 = v3272;

    // 0x140b30ae7: mov rdi, rdx
    rdi = v3329;

    // 0x140b30b00: mov rcx, rax
    rcx = v3048;

    // 0x140b30b03: mov r15, rax
    r15 = v3048;

    // 0x140b30b0a: mov r12, rax
    r12 = v3048;

    // 0x140b30b7d: mov rcx, rbx
    rcx = v3546;

    // 0x140b30b86: sub r11, rax
    r11 = v3564;

    // 0x140b30b8c: add r10, rax
    r10 = v3580;

    // 0x140b30b8f: imul r11, r9
    r11 = v3572;

    // 0x140b30bb5: mov r12, qword ptr [rbp - 0x10]
    r12 = v2831;

    // 0x140b30bbc: mov rax, rdx
    rax = v3634;

    // 0x140b30bf3: sub r12, rdi
    r12 = v3693;

    // 0x140b30bf6: mov r13, qword ptr [rbp - 0x18]
    r13 = v2981;

    // 0x140b30c02: add r15, rbx
    r15 = v3625;

    // 0x140b30c18: imul rax, r9
    rax = v3748;

    // 0x140b30c34: sub r11, rdi
    r11 = v3787;

    // 0x140b30c3e: add r10, rdi
    r10 = v3803;

    // 0x140b30c44: imul r11, rbx
    r11 = v3795;

    // 0x140b30c48: mov r15, rbx
    r15 = v3777;

    // 0x140b30c9f: mov rbx, rcx
    rbx = v3554;

    // 0x140b30ca9: sub rax, rdi
    rax = v3932;

    // 0x140b30cba: add rcx, r10
    rcx = v3952;

    // 0x140b30cc8: imul rcx, r9
    rcx = v3962;

    // 0x140b30ccf: sub rsi, rdi
    rsi = v3990;

    // 0x140b30cd2: add r12, rdi
    r12 = v3978;

    // 0x140b30cd8: imul rsi, r15
    rsi = v3998;

    // 0x140b30d00: mov r15, r8
    r15 = v2833;

    // 0x140b30d23: imul rsi, r9
    rsi = v4075;

    // 0x140b30d3b: mov rdx, r11
    rdx = v3865;

    // 0x140b30d3e: mov rdi, r11
    rdi = v3865;

    // 0x140b30d41: xor rdi, rsi
    rdi = v4124;

    // 0x140b30d48: mov rcx, rdi
    rcx = v4137;

    // 0x140b30d4f: mov rax, rdi
    rax = v4137;

    // 0x140b30d66: mov r10, r11
    r10 = v3865;

    // 0x140b30d69: xor r10, rdi
    r10 = v4173;

    // 0x140b30d70: mov rcx, r10
    rcx = v4184;

    // 0x140b30d77: mov r8, r10
    r8 = v4184;

    // 0x140b30d99: mov r10, r11
    r10 = v3865;

    // 0x140b30d9c: xor r10, rsi
    r10 = v4235;

    // 0x140b30da3: mov rcx, r10
    rcx = v4246;

    // 0x140b30daa: mov r11, r10
    r11 = v4246;

    // 0x140b30db1: shr r11, cl
    r11 = v4261;

    // 0x140b30de2: mov r10, rdx
    r10 = v4126;

    // 0x140b30dec: xor r10, rsi
    r10 = v4312;

    // 0x140b30df3: mov rcx, r10
    rcx = v4334;

    // 0x140b30dfa: mov r11, r10
    r11 = v4334;

    // 0x140b30e2e: mov r10, rdx
    r10 = v4126;

    // 0x140b30e31: xor r10, r8
    r10 = v4406;

    // 0x140b30e38: mov rcx, r10
    rcx = v4417;

    // 0x140b30e3f: mov r11, r10
    r11 = v4417;

    // 0x140b30e7c: sub r8, rdi
    r8 = v4500;

    // 0x140b30e83: add r8, rdi
    r8 = v4496;

    // 0x140b30e8f: mov r12, r15
    r12 = v4063;

    // 0x140b30e9d: mov rdx, r9
    rdx = v2875;

    // 0x140b30eaa: sub r9, r8
    r9 = v4566;

    // 0x140b30ead: imul r9, rax
    r9 = v4568;

    // 0x140b30ebb: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2933;

    // 0x140b30ec2: mov r10, rbx
    r10 = v4582;

    // 0x140b30ec5: xor r10, rsi
    r10 = t1;

    // 0x140b30ec8: imul r10, rsi
    r10 = t2;

    // 0x140b30ecc: mov rcx, r10
    rcx = v4593;

    // 0x140b30ecf: shr rcx, 0x3c
    rcx = t3;

    // 0x140b30ed3: mov rax, r10
    rax = v4593;

    // 0x140b30ed6: shr rax, 0x20
    rax = t4;

    // 0x140b30eda: shr rax, cl
    rax = t5;

    // 0x140b30ee7: sub r14, r8
    r14 = v4622;

    // 0x140b30eed: xor rax, r10
    rax = t6;

    // 0x140b30ef0: imul rax, rsi
    rax = t7;

    // 0x140b30efe: mov r11, rbx
    r11 = v4582;

    // 0x140b30f01: xor r11, r10
    r11 = t8;

    // 0x140b30f04: imul r11, r10
    r11 = t9;

    // 0x140b30f08: mov rcx, r11
    rcx = v4662;

    // 0x140b30f0b: shr rcx, 0x3c
    rcx = t10;

    // 0x140b30f0f: mov rsi, r11
    rsi = v4662;

    // 0x140b30f12: shr rsi, 0x20
    rsi = t11;

    // 0x140b30f16: shr rsi, cl
    rsi = t12;

    // 0x140b30f19: xor rsi, r11
    rsi = t13;

    // 0x140b30f1c: imul rsi, r10
    rsi = t14;

    // 0x140b30f20: xor rsi, rax
    rsi = t15;

    // 0x140b30f2d: mov r11, rbx
    r11 = v4582;

    // 0x140b30f30: xor r11, r10
    r11 = t16;

    // 0x140b30f33: imul r11, r10
    r11 = t17;

    // 0x140b30f37: mov rcx, r11
    rcx = v4720;

    // 0x140b30f3a: shr rcx, 0x3c
    rcx = t18;

    // 0x140b30f3e: mov r13, r11
    r13 = v4720;

    // 0x140b30f41: shr r13, 0x20
    r13 = t19;

    // 0x140b30f45: shr r13, cl
    r13 = t20;

    // 0x140b30f52: xor rcx, rsi
    rcx = t21;

    // 0x140b30f55: xor r13, r11
    r13 = t22;

    // 0x140b30f58: imul r13, r10
    r13 = t23;

    // 0x140b30f5c: xor r13, rax
    r13 = t24;

    // 0x140b30f69: xor rsi, r13
    rsi = t25;

    // 0x140b30f6c: or rsi, rcx
    rsi = t26;

    // 0x140b30f79: mov r11, rbx
    r11 = v4582;

    // 0x140b30f7c: xor r11, r10
    r11 = t27;

    // 0x140b30f7f: imul r11, r10
    r11 = t28;

    // 0x140b30f83: mov rcx, r11
    rcx = v4803;

    // 0x140b30f86: shr rcx, 0x3c
    rcx = t29;

    // 0x140b30f8a: mov r13, r11
    r13 = v4803;

    // 0x140b30f8d: shr r13, 0x20
    r13 = t30;

    // 0x140b30f91: shr r13, cl
    r13 = t31;

    // 0x140b30f94: xor r13, r11
    r13 = t32;

    // 0x140b30f97: imul r13, r10
    r13 = t33;

    // 0x140b30f9b: xor r13, rax
    r13 = t34;

    // 0x140b30fa8: xor rcx, r13
    rcx = t35;

    // 0x140b30fb3: mov rdi, r14
    rdi = v4632;

    // 0x140b30fba: or rcx, rsi
    rcx = t36;

    // 0x140b30fc2: sete cl
    rcx = t37;

    // 0x140b30fc5: and ecx, edx
    rcx = t38;

    // 0x140b30fc7: mov r15, rcx
    r15 = v4890;

    // 0x140b30fd4: mov rsi, rbx
    rsi = v4582;

    // 0x140b30fd7: xor rsi, rdx
    rsi = t39;

    // 0x140b30fda: imul rsi, rdx
    rsi = t40;

    // 0x140b30fde: mov rcx, rsi
    rcx = v4910;

    // 0x140b30fe1: shr rcx, 0x3c
    rcx = t41;

    // 0x140b30fe5: mov r10, rsi
    r10 = v4910;

    // 0x140b30fe8: shr r10, 0x20
    r10 = t42;

    // 0x140b30fec: shr r10, cl
    r10 = t43;

    // 0x140b30fef: xor r10, rsi
    r10 = t44;

    // 0x140b30ff2: imul r10, rdx
    r10 = t45;

    // 0x140b30ff6: xor r10, rax
    r10 = t46;

    // 0x140b30ff9: sub r10, r8
    r10 = v4950;

    // 0x140b30ffc: sub r10, r9
    r10 = t47;

    // 0x140b30fff: sub r10, rdi
    r10 = v4965;

    // 0x140b3100c: add rdx, r10
    rdx = t48;

    // 0x140b31019: mov rax, rbx
    rax = v4582;

    // 0x140b3101c: xor rax, rsi
    rax = t49;

    // 0x140b3101f: imul rax, rsi
    rax = t50;

    // 0x140b31023: mov rcx, rax
    rcx = v5002;

    // 0x140b31026: shr rcx, 0x3c
    rcx = t51;

    // 0x140b3102a: mov r10, rax
    r10 = v5002;

    // 0x140b3102d: shr r10, 0x20
    r10 = t52;

    // 0x140b31031: shr r10, cl
    r10 = t53;

    // 0x140b31034: xor r10, rax
    r10 = t54;

    // 0x140b31041: mov r13, rbx
    r13 = v4582;

    // 0x140b31044: xor r13, r11
    r13 = t55;

    // 0x140b31047: imul r13, r11
    r13 = t56;

    // 0x140b3104b: mov rcx, r13
    rcx = v5049;

    // 0x140b3104e: shr rcx, 0x3c
    rcx = t57;

    // 0x140b31052: mov rax, r13
    rax = v5049;

    // 0x140b31055: shr rax, 0x20
    rax = t58;

    // 0x140b31059: shr rax, cl
    rax = t59;

    // 0x140b3105c: imul r10, rsi
    r10 = t60;

    // 0x140b31060: xor rax, r13
    rax = t61;

    // 0x140b31063: imul rax, r11
    rax = t62;

    // 0x140b31067: xor r10, rax
    r10 = t63;

    // 0x140b31074: mov r11, rbx
    r11 = v4582;

    // 0x140b31077: xor r11, rsi
    r11 = t64;

    // 0x140b3107a: imul r11, rsi
    r11 = t65;

    // 0x140b3107e: mov rcx, r11
    rcx = v5111;

    // 0x140b31081: shr rcx, 0x3c
    rcx = t66;

    // 0x140b31085: mov r13, r11
    r13 = v5111;

    // 0x140b31088: shr r13, 0x20
    r13 = t67;

    // 0x140b3108c: shr r13, cl
    r13 = t68;

    // 0x140b31099: xor rcx, r10
    rcx = t69;

    // 0x140b3109c: xor r13, r11
    r13 = t70;

    // 0x140b3109f: imul r13, rsi
    r13 = t71;

    // 0x140b310a3: xor r13, rax
    r13 = t72;

    // 0x140b310b0: xor rsi, r13
    rsi = t73;

    // 0x140b310b3: or rsi, rcx
    rsi = t74;

    // 0x140b310c0: mov r11, rbx
    r11 = v4582;

    // 0x140b310c3: xor r11, r10
    r11 = t75;

    // 0x140b310c6: imul r11, r10
    r11 = t76;

    // 0x140b310ca: mov rcx, r11
    rcx = v5194;

    // 0x140b310cd: shr rcx, 0x3c
    rcx = t77;

    // 0x140b310d1: mov r13, r11
    r13 = v5194;

    // 0x140b310d4: shr r13, 0x20
    r13 = t78;

    // 0x140b310d8: shr r13, cl
    r13 = t79;

    // 0x140b310db: xor r13, r11
    r13 = t80;

    // 0x140b310de: imul r13, r10
    r13 = t81;

    // 0x140b310e2: xor r13, rax
    r13 = t82;

    // 0x140b310ef: xor rcx, r13
    rcx = t83;

    // 0x140b310f2: mov r13, r15
    r13 = v4897;

    // 0x140b310fc: imul rdx, r15
    rdx = t84;

    // 0x140b31100: mov r11, qword ptr [rbp - 0x28]
    r11 = v3777;

    // 0x140b3110a: sub r14, rdi
    r14 = v4632;

    // 0x140b3110d: sub r14, rdx
    r14 = t85;

    // 0x140b31114: imul r14, r12
    r14 = v5286;

    // 0x140b3111f: or rcx, rsi
    rcx = t86;

    // 0x140b31127: sete cl
    rcx = t87;

    // 0x140b3112a: and ecx, r11d
    rcx = t88;

    // 0x140b3112d: mov r10, rcx
    r10 = v5323;

    // 0x140b3113a: mov r11, rbx
    r11 = v4582;

    // 0x140b3113d: xor r11, rsi
    r11 = t89;

    // 0x140b31140: imul r11, rsi
    r11 = t90;

    // 0x140b31144: mov rcx, r11
    rcx = v5343;

    // 0x140b31147: shr rcx, 0x3c
    rcx = t91;

    // 0x140b3114b: mov r15, r11
    r15 = v5343;

    // 0x140b3114e: shr r15, 0x20
    r15 = t92;

    // 0x140b31152: shr r15, cl
    r15 = t93;

    // 0x140b31155: xor r15, r11
    r15 = t94;

    // 0x140b31158: imul r15, rsi
    r15 = t95;

    // 0x140b3115c: xor r15, rax
    r15 = t96;

    // 0x140b3115f: mov rcx, r15
    rcx = v5383;

    // 0x140b31162: sub rcx, r8
    rcx = v5390;

    // 0x140b31165: sub rcx, r9
    rcx = t97;

    // 0x140b31168: sub rcx, rdi
    rcx = v5400;

    // 0x140b3116b: sub rcx, rdx
    rcx = t98;

    // 0x140b3116e: sub rcx, r14
    rcx = t99;

    // 0x140b3117b: add rax, rcx
    rax = t100;

    // 0x140b3117e: add r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x140b31185: add r8, rdi
    r8 = v5450;

    // 0x140b31188: add r8, rdx
    r8 = t101;

    // 0x140b3118b: add r8, r14
    r8 = t102;

    // 0x140b3118e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4063;

    // 0x140b3119a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3610;

    // 0x140b311a1: mov r9, r10
    r9 = v5330;

    // 0x140b311ab: imul rax, r10
    rax = t103;

    // 0x140b311af: add r8, rax
    r8 = t104;

    // 0x140b311b2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x140b311b6: sub rdi, rdx
    rdi = v5535;

    // 0x140b311b9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3554;

    // 0x140b311bd: or rcx, qword ptr [rbp - 0x10]
    rcx = v4478;

    // 0x140b311c1: mov rax, rcx
    rax = v5547;

    // 0x140b311c4: mov r11, rcx
    r11 = v5547;

    // 0x140b311e0: sub rcx, rdx
    rcx = v5582;

    // 0x140b311e3: sub rcx, rax
    rcx = v5590;

    // 0x140b311f7: mov rdx, rdi
    rdx = v5537;

    // 0x140b311fa: sub rdx, rax
    rdx = v5618;

    // 0x140b311fd: mov r10, qword ptr [rbp - 0x18]
    r10 = v4546;

    // 0x140b31201: imul rsi, r10
    rsi = v5608;

    // 0x140b31205: add rcx, rsi
    rcx = v5630;

    // 0x140b31208: sub rdx, rsi
    rdx = t105;

    // 0x140b3120b: or r12, qword ptr [rbp - 0x20]
    r12 = v5294;

    // 0x140b31216: or r13, r12
    r13 = t106;

    // 0x140b31219: or r13, r9
    r13 = t107;

    // 0x140b3121c: imul rdx, r13
    rdx = t108;

    // 0x140b31220: mov r14, r13
    r14 = v5675;

    // 0x140b31227: add rdx, rcx
    rdx = t109;

    // 0x140b31238: and rcx, rbx
    rcx = t110;

    // 0x140b3123b: add rcx, rcx
    rcx = t111;

    // 0x140b31248: add rax, rbx
    rax = t112;

    // 0x140b3124b: mov rdx, rax
    rdx = v5737;

    // 0x140b3124e: sub rax, rcx
    rax = t113;

    // 0x140b3125b: lea rsi, [rcx + r8]
    rsi = t114;

    // 0x140b3125f: add rsi, 0x13249
    rsi = t115;

    // 0x140b3126a: add r8, rcx
    r8 = t116;

    // 0x140b31271: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2818;

    // 0x140b31275: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3007;

    // 0x140b3127c: sub rdi, r13
    rdi = t117;

    // 0x140b3127f: mov rcx, r11
    rcx = v5556;

    // 0x140b31290: mov r8, rbx
    r8 = v4582;

    // 0x140b31293: and r8, rsi
    r8 = t118;

    // 0x140b31296: and rdx, rsi
    rdx = t119;

    // 0x140b31299: mov r11, rbx
    r11 = v4582;

    // 0x140b3129c: shr r11, 0x27
    r11 = t120;

    // 0x140b312a0: shr rbx, 0x26
    rbx = t121;

    // 0x140b312a4: and ebx, 0x117a25b
    rbx = t122;

    // 0x140b312ad: adc r11d, 0
    r11 = t123;

    // 0x140b312b1: and rax, rsi
    rax = t124;

    // 0x140b312b7: sbb r11d, ebx
    r11 = t125;

    // 0x140b312ba: add r11d, 0x18bd12d
    r11 = t126;

    // 0x140b312c1: shl r11, 0x27
    r11 = t127;

    // 0x140b312c5: sub rax, r13
    rax = t128;

    // 0x140b312c8: add rax, r11
    rax = t129;

    // 0x140b312cb: lea rdx, [rcx + r13]
    rdx = v5799;

    // 0x140b312cf: sub rax, rcx
    rax = v5922;

    // 0x140b312d2: mov rsi, rdi
    rsi = v5801;

    // 0x140b312d5: sub rsi, rcx
    rsi = v5940;

    // 0x140b312d8: imul rax, r10
    rax = v5932;

    // 0x140b312dc: add rdx, rax
    rdx = t130;

    // 0x140b312df: sub rsi, rax
    rsi = t131;

    // 0x140b312e2: imul rsi, r14
    rsi = t132;

    // 0x140b312e6: add rsi, rdx
    rsi = t133;

    // 0x140b312ed: mov r10, qword ptr [rbp - 0x48]
    r10 = v3610;

    // 0x140b312f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v3020;

    // 0x140b312f8: or eax, r14d
    rax = t134;

    // 0x140b312fb: lea r9d, [r10 + r14]
    r9 = t135;

    // 0x140b312ff: mov ecx, r9d
    rcx = t135;

    // 0x140b31305: mov eax, r14d
    rax = t136;

    // 0x140b3130d: and eax, edx
    rax = t137;

    // 0x140b3130f: and ecx, edx
    rcx = t138;

    // 0x140b31319: mov r11, r10
    r11 = v5993;

    // 0x140b31320: mov r8, r14
    r8 = v5997;

    // 0x140b31323: shr r8, 0x1a
    r8 = t139;

    // 0x140b31327: mov esi, r8d
    rsi = t140;

    // 0x140b3132a: and esi, ebx
    rsi = t141;

    // 0x140b3132c: lea edx, [r11 + r8]
    rdx = t142;

    // 0x140b31330: or r8d, r11d
    r8 = t143;

    // 0x140b31341: seta dil
    rdi = t144;

    // 0x140b3134f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4105;

    // 0x140b31356: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4026;

    // 0x140b31361: add edx, r13d
    rdx = t142;

    // 0x140b31364: mov eax, edx
    rax = t142;

    // 0x140b31366: and eax, ebx
    rax = t145;

    // 0x140b3136b: sub edx, edi
    rdx = t146;

    // 0x140b3136d: and ebx, edx
    rbx = t147;

    // 0x140b3136f: shl rdx, 0x1a
    rdx = t148;

    // 0x140b31373: or r9, rdx
    r9 = v6184;

    // 0x140b31376: shr r14, 0x34
    r14 = t149;

    // 0x140b31381: or edx, r14d
    rdx = t150;

    // 0x140b313a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140b313ab: mov rax, qword ptr [rbp - 0x70]
    rax = v5759;

    // 0x140b313b3: mov rax, qword ptr [rbp - 0x30]
    rax = v5699;

    // 0x140b313bc: mov rax, qword ptr [rbp - 0x38]
    rax = v5974;

    // 0x140b313c5: seta cl
    rcx = t151;

    // 0x140b313c8: add r8d, edi
    r8 = t152;

    // 0x140b313cb: neg r8d
    r8 = t153;

    // 0x140b313d7: sete al
    rax = t154;

    // 0x140b313da: and eax, edi
    rax = t155;

    // 0x140b313dc: or eax, ecx
    rax = t156;

    // 0x140b313de: add eax, edx
    rax = t157;

    // 0x140b313e0: add r10d, r14d
    r10 = t158;

    // 0x140b313e3: add r10d, esi
    r10 = t158;

    // 0x140b313e6: sub r10d, eax
    r10 = t159;

    // 0x140b313f3: and rax, r9
    rax = t160;

    // 0x140b313f6: shl r10, 0x34
    r10 = t161;

    // 0x140b313fa: or rax, r10
    rax = t162;

    // 0x140b313fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4063;

    // 0x140b3140c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2968;

    // 0x140b31413: sub rdx, rax
    rdx = t163;

    // 0x140b31419: mov r14, qword ptr [rbp - 0x78]
    r14 = v5675;

    // 0x140b3141d: or rcx, r14
    rcx = v6480;

    // 0x140b31420: mov r9, qword ptr [rbp - 0x18]
    r9 = v4546;

    // 0x140b31424: or r14, r9
    r14 = t164;

    // 0x140b31427: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3554;

    // 0x140b3142b: or r14, rdi
    r14 = v6491;

    // 0x140b3142e: mov r8, qword ptr [rbp - 0x10]
    r8 = v4478;

    // 0x140b31432: or r14, r8
    r14 = v6500;

    // 0x140b31435: imul rdx, r14
    rdx = t165;

    // 0x140b31439: add rdx, rax
    rdx = t166;

    // 0x140b31444: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2994;

    // 0x140b3144b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3048;

    // 0x140b31452: sub rdx, rsi
    rdx = v6539;

    // 0x140b31455: imul rdx, r14
    rdx = t167;

    // 0x140b31459: add rdx, rsi
    rdx = v6551;

    // 0x140b31464: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3020;

    // 0x140b31468: sub rdx, rax
    rdx = t168;

    // 0x140b3146b: imul rdx, r14
    rdx = t169;

    // 0x140b3146f: add rdx, rax
    rdx = t170;

    // 0x140b3147a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3033;

    // 0x140b31481: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4126;

    // 0x140b31488: sub rax, rdx
    rax = v6607;

    // 0x140b3148b: imul rcx, rax
    rcx = t171;

    // 0x140b3148f: add rcx, rdx
    rcx = v6619;

    // 0x140b314a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2792;

    // 0x140b314ab: imul rax, qword ptr [rbp - 0x88]
    rax = v6646;

    // 0x140b314b3: add r15, rsi
    r15 = t172;

    // 0x140b314b6: sub r15, rax
    r15 = t173;

    // 0x140b314c3: add rcx, r15
    rcx = t174;

    // 0x140b314d3: mov r10, qword ptr [rbp - 0x90]
    r10 = v5330;

    // 0x140b314da: imul rcx, r10
    rcx = t175;

    // 0x140b314de: add rdx, rcx
    rdx = t176;

    // 0x140b31524: add rax, rcx
    rax = v6752;

    // 0x140b3152b: sub rcx, rax
    rcx = v6748;

    // 0x140b31538: add rsi, rcx
    rsi = v6774;

    // 0x140b3153b: imul rsi, r9
    rsi = v6776;

    // 0x140b31555: sub rcx, rdi
    rcx = v6788;

    // 0x140b31565: imul r8, qword ptr [rbp - 0x98]
    r8 = t177;

    // 0x140b3156d: or r10, qword ptr [rbp - 0xa0]
    r10 = t178;

    // 0x140b31574: sub rcx, r8
    rcx = t179;

    // 0x140b31577: add rcx, r9
    rcx = t180;

    // 0x140b3157a: imul rcx, r10
    rcx = t181;

    // 0x140b3157e: mov r9, qword ptr [rbp - 0x58]
    r9 = v2966;

    // 0x140b31582: mov r10, qword ptr [rbp - 0x28]
    r10 = v5778;

    // 0x140b31586: add r9, r10
    r9 = t182;

    // 0x140b31589: add r9, 0x13249
    r9 = t183;

    // 0x140b31590: add rax, rdx
    rax = v6742;

    // 0x140b31593: add rax, rsi
    rax = v6784;

    // 0x140b31596: add rax, rdi
    rax = v6881;

    // 0x140b31599: add rax, r8
    rax = t184;

    // 0x140b3159c: add rax, rcx
    rax = t185;

    // 0x140b315a9: add rcx, rax
    rcx = t186;

    // 0x140b315ac: add rcx, r9
    rcx = t187;

    // 0x140b315b6: pop rbp
    rbp = v2057;

    // 0x140b308d5: mov rbp, rsp
    rbp = v6944;

    // 0x140b308df: mov rax, qword ptr [r12]
    rax = v6294;

    // 0x140b308e7: mov rax, qword ptr [r12 + 8]
    rax = v6307;

    // 0x140b308f0: mov rax, qword ptr [r12 + 0x30]
    rax = v6320;

    // 0x140b308f9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b30901: mov r8, qword ptr [r12 + 0x198]
    r8 = v6700;

    // 0x140b30913: xor rcx, r8
    rcx = t188;

    // 0x140b30937: seta r9b
    r9 = t189;

    // 0x140b30942: mov rax, rsi
    rax = v7051;

    // 0x140b30945: mov rdx, rdi
    rdx = v7005;

    // 0x140b30953: mov rdi, rax
    rdi = v7068;

    // 0x140b30956: sub rdi, rcx
    rdi = t190;

    // 0x140b30963: add r10, rdi
    r10 = t191;

    // 0x140b30966: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b30975: imul r10, r9
    r10 = t192;

    // 0x140b30979: add rcx, rdx
    rcx = t193;

    // 0x140b3097c: add rcx, r10
    rcx = t194;

    // 0x140b3097f: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140b30987: mov rax, qword ptr [r12 + 0xe8]
    rax = v6520;

    // 0x140b309a2: mov rax, qword ptr [r12 + 0x100]
    rax = v6555;

    // 0x140b309b1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140b309c0: mov rax, qword ptr [r12 + 0x158]
    rax = v6588;

    // 0x140b309cc: mov rax, qword ptr [r12 + 0x170]
    rax = v6623;

    // 0x140b309f3: mov rbx, rax
    rbx = v7222;

    // 0x140b309f6: xor rbx, r10
    rbx = v7224;

    // 0x140b309fd: mov rcx, rbx
    rcx = v7235;

    // 0x140b30a04: mov r11, rbx
    r11 = v7235;

    // 0x140b30a1f: mov r12, rax
    r12 = v7222;

    // 0x140b30a22: xor r12, r15
    r12 = v7264;

    // 0x140b30a29: mov rcx, r12
    rcx = v7286;

    // 0x140b30a30: mov rdi, r12
    rdi = v7286;

    // 0x140b30a62: mov rbx, rax
    rbx = v7222;

    // 0x140b30a65: xor rbx, r11
    rbx = v7353;

    // 0x140b30a6c: mov rcx, rbx
    rcx = v7364;

    // 0x140b30a73: mov r15, rbx
    r15 = v7364;

    // 0x140b30a7a: shr r15, cl
    r15 = v7379;

    // 0x140b30a9e: mov r15, rax
    r15 = v7222;

    // 0x140b30aa1: xor r15, r11
    r15 = v7420;

    // 0x140b30aa8: mov rcx, r15
    rcx = v7431;

    // 0x140b30aaf: mov r12, r15
    r12 = v7431;

    // 0x140b30ab6: shr r12, cl
    r12 = v7446;

    // 0x140b30add: xor r10, r8
    r10 = t195;

    // 0x140b30ae7: mov rdi, rdx
    rdi = v7503;

    // 0x140b30af7: sub r11, r10
    r11 = t196;

    // 0x140b30b00: mov rcx, rax
    rcx = v7222;

    // 0x140b30b03: mov r15, rax
    r15 = v7222;

    // 0x140b30b0a: mov r12, rax
    r12 = v7222;

    // 0x140b30b50: mov r15d, r8d
    r15 = t197;

    // 0x140b30b53: xor r15b, cl
    r15 = t198;

    // 0x140b30b6c: and cl, r15b
    rcx = t199;

    // 0x140b30b6f: xor cl, r12b
    rcx = t200;

    // 0x140b30b72: movzx ebx, cl
    rbx = t201;

    // 0x140b30b75: lea rax, [r11 + rdi]
    rax = t202;

    // 0x140b30b79: imul rax, rbx
    rax = t203;

    // 0x140b30b7d: mov rcx, rbx
    rcx = v7723;

    // 0x140b30b83: add r11, rsi
    r11 = t204;

    // 0x140b30b86: sub r11, rax
    r11 = t205;

    // 0x140b30b89: add r10, r14
    r10 = t206;

    // 0x140b30b8c: add r10, rax
    r10 = t207;

    // 0x140b30b8f: imul r11, r9
    r11 = t208;

    // 0x140b30b93: add r10, r11
    r10 = t209;

    // 0x140b30bb2: xor rbx, r8
    rbx = t210;

    // 0x140b30bb5: mov r12, qword ptr [rbp - 0x10]
    r12 = v7005;

    // 0x140b30bbc: mov rax, rdx
    rax = v7811;

    // 0x140b30bbf: sub rax, rbx
    rax = t211;

    // 0x140b30bcc: add r15, rax
    r15 = t212;

    // 0x140b30bd9: xor r10, r8
    r10 = t213;

    // 0x140b30be6: sub r11, r10
    r11 = t214;

    // 0x140b30be9: add rdi, r11
    rdi = t215;

    // 0x140b30bec: imul rdi, rcx
    rdi = t216;

    // 0x140b30bf0: sub r12, r10
    r12 = t217;

    // 0x140b30bf3: sub r12, rdi
    r12 = t218;

    // 0x140b30bf6: mov r13, qword ptr [rbp - 0x18]
    r13 = v7155;

    // 0x140b30c02: add r15, rbx
    r15 = v7802;

    // 0x140b30c0f: add rax, r15
    rax = t219;

    // 0x140b30c12: sub r12, r14
    r12 = t220;

    // 0x140b30c15: add rax, r12
    rax = t221;

    // 0x140b30c18: imul rax, r9
    rax = t222;

    // 0x140b30c2b: seta bl
    rbx = t223;

    // 0x140b30c2e: add r11, rsi
    r11 = t224;

    // 0x140b30c31: sub r11, rax
    r11 = t225;

    // 0x140b30c34: sub r11, rdi
    r11 = t226;

    // 0x140b30c37: add r10, r14
    r10 = t227;

    // 0x140b30c3e: add r10, rdi
    r10 = t228;

    // 0x140b30c41: add r10, rax
    r10 = t229;

    // 0x140b30c44: imul r11, rbx
    r11 = t230;

    // 0x140b30c48: mov r15, rbx
    r15 = v7954;

    // 0x140b30c4f: add r10, r11
    r10 = t231;

    // 0x140b30c6a: xor r12, r8
    r12 = t232;

    // 0x140b30c77: sub rsi, r12
    rsi = t233;

    // 0x140b30c84: xor rax, r8
    rax = t234;

    // 0x140b30c87: lea rdi, [rsi + rdx]
    rdi = t235;

    // 0x140b30c8b: sub rdx, rax
    rdx = t236;

    // 0x140b30c98: add r10, rdx
    r10 = t237;

    // 0x140b30c9b: imul rdi, rcx
    rdi = t238;

    // 0x140b30c9f: mov rbx, rcx
    rbx = v7731;

    // 0x140b30ca6: sub rax, r12
    rax = t239;

    // 0x140b30ca9: sub rax, rdi
    rax = t240;

    // 0x140b30cba: add rcx, r10
    rcx = v8129;

    // 0x140b30cbd: add rcx, rax
    rcx = t241;

    // 0x140b30cc0: add rsi, qword ptr [rbp - 0x20]
    rsi = t242;

    // 0x140b30cc4: add r12, qword ptr [rbp - 0x10]
    r12 = t243;

    // 0x140b30cc8: imul rcx, r9
    rcx = t244;

    // 0x140b30ccc: sub rsi, rcx
    rsi = t245;

    // 0x140b30ccf: sub rsi, rdi
    rsi = t246;

    // 0x140b30cd2: add r12, rdi
    r12 = t247;

    // 0x140b30cd5: add r12, rcx
    r12 = t248;

    // 0x140b30cd8: imul rsi, r15
    rsi = t249;

    // 0x140b30cdc: add r12, rsi
    r12 = t250;

    // 0x140b30cf0: xor rax, r8
    rax = t251;

    // 0x140b30cfd: xor rcx, r8
    rcx = t252;

    // 0x140b30d00: mov r15, r8
    r15 = v7007;

    // 0x140b30d03: sub rcx, rax
    rcx = t253;

    // 0x140b30d10: add rsi, rcx
    rsi = t254;

    // 0x140b30d13: add rax, r14
    rax = t255;

    // 0x140b30d20: add rcx, rax
    rcx = t256;

    // 0x140b30d23: imul rsi, r9
    rsi = t257;

    // 0x140b30d27: add rcx, rsi
    rcx = t258;

    // 0x140b30d3b: mov rdx, r11
    rdx = v8042;

    // 0x140b30d3e: mov rdi, r11
    rdi = v8042;

    // 0x140b30d41: xor rdi, rsi
    rdi = v8301;

    // 0x140b30d48: mov rcx, rdi
    rcx = v8314;

    // 0x140b30d4f: mov rax, rdi
    rax = v8314;

    // 0x140b30d66: mov r10, r11
    r10 = v8042;

    // 0x140b30d69: xor r10, rdi
    r10 = v8350;

    // 0x140b30d70: mov rcx, r10
    rcx = v8361;

    // 0x140b30d77: mov r8, r10
    r8 = v8361;

    // 0x140b30d99: mov r10, r11
    r10 = v8042;

    // 0x140b30d9c: xor r10, rsi
    r10 = v8412;

    // 0x140b30da3: mov rcx, r10
    rcx = v8423;

    // 0x140b30daa: mov r11, r10
    r11 = v8423;

    // 0x140b30db1: shr r11, cl
    r11 = v8438;

    // 0x140b30de2: mov r10, rdx
    r10 = v8303;

    // 0x140b30dec: xor r10, rsi
    r10 = v8489;

    // 0x140b30df3: mov rcx, r10
    rcx = v8511;

    // 0x140b30dfa: mov r11, r10
    r11 = v8511;

    // 0x140b30e2e: mov r10, rdx
    r10 = v8303;

    // 0x140b30e31: xor r10, r8
    r10 = v8583;

    // 0x140b30e38: mov rcx, r10
    rcx = v8594;

    // 0x140b30e3f: mov r11, r10
    r11 = v8594;

    // 0x140b30e7c: sub r8, rdi
    r8 = v8677;

    // 0x140b30e7f: imul r8, rbx
    r8 = t259;

    // 0x140b30e83: add r8, rdi
    r8 = v8687;

    // 0x140b30e86: mov edi, r9d
    rdi = t260;

    // 0x140b30e89: and dil, r13b
    rdi = t261;

    // 0x140b30e8c: mov eax, r15d
    rax = t262;

    // 0x140b30e8f: mov r12, r15
    r12 = v8240;

    // 0x140b30e96: and eax, r9d
    rax = t263;

    // 0x140b30e9d: mov rdx, r9
    rdx = v7049;

    // 0x140b30eaa: sub r9, r8
    r9 = t264;

    // 0x140b30ead: imul r9, rax
    r9 = t265;

    // 0x140b30ebb: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7107;

    // 0x140b30ec2: mov r10, rbx
    r10 = v8762;

    // 0x140b30ec5: xor r10, rsi
    r10 = t266;

    // 0x140b30ec8: imul r10, rsi
    r10 = t267;

    // 0x140b30ecc: mov rcx, r10
    rcx = v8773;

    // 0x140b30ecf: shr rcx, 0x3c
    rcx = t268;

    // 0x140b30ed3: mov rax, r10
    rax = v8773;

    // 0x140b30ed6: shr rax, 0x20
    rax = t269;

    // 0x140b30eda: shr rax, cl
    rax = t270;

    // 0x140b30ee7: sub r14, r8
    r14 = t271;

    // 0x140b30eea: sub r14, r9
    r14 = t272;

    // 0x140b30eed: xor rax, r10
    rax = t273;

    // 0x140b30ef0: imul rax, rsi
    rax = t274;

    // 0x140b30efe: mov r11, rbx
    r11 = v8762;

    // 0x140b30f01: xor r11, r10
    r11 = t275;

    // 0x140b30f04: imul r11, r10
    r11 = t276;

    // 0x140b30f08: mov rcx, r11
    rcx = v8842;

    // 0x140b30f0b: shr rcx, 0x3c
    rcx = t277;

    // 0x140b30f0f: mov rsi, r11
    rsi = v8842;

    // 0x140b30f12: shr rsi, 0x20
    rsi = t278;

    // 0x140b30f16: shr rsi, cl
    rsi = t279;

    // 0x140b30f19: xor rsi, r11
    rsi = t280;

    // 0x140b30f1c: imul rsi, r10
    rsi = t281;

    // 0x140b30f20: xor rsi, rax
    rsi = t282;

    // 0x140b30f2d: mov r11, rbx
    r11 = v8762;

    // 0x140b30f30: xor r11, r10
    r11 = t283;

    // 0x140b30f33: imul r11, r10
    r11 = t284;

    // 0x140b30f37: mov rcx, r11
    rcx = v8900;

    // 0x140b30f3a: shr rcx, 0x3c
    rcx = t285;

    // 0x140b30f3e: mov r13, r11
    r13 = v8900;

    // 0x140b30f41: shr r13, 0x20
    r13 = t286;

    // 0x140b30f45: shr r13, cl
    r13 = t287;

    // 0x140b30f52: xor rcx, rsi
    rcx = t288;

    // 0x140b30f55: xor r13, r11
    r13 = t289;

    // 0x140b30f58: imul r13, r10
    r13 = t290;

    // 0x140b30f5c: xor r13, rax
    r13 = t291;

    // 0x140b30f69: xor rsi, r13
    rsi = t292;

    // 0x140b30f6c: or rsi, rcx
    rsi = t293;

    // 0x140b30f79: mov r11, rbx
    r11 = v8762;

    // 0x140b30f7c: xor r11, r10
    r11 = t294;

    // 0x140b30f7f: imul r11, r10
    r11 = t295;

    // 0x140b30f83: mov rcx, r11
    rcx = v8983;

    // 0x140b30f86: shr rcx, 0x3c
    rcx = t296;

    // 0x140b30f8a: mov r13, r11
    r13 = v8983;

    // 0x140b30f8d: shr r13, 0x20
    r13 = t297;

    // 0x140b30f91: shr r13, cl
    r13 = t298;

    // 0x140b30f94: xor r13, r11
    r13 = t299;

    // 0x140b30f97: imul r13, r10
    r13 = t300;

    // 0x140b30f9b: xor r13, rax
    r13 = t301;

    // 0x140b30fa8: xor rcx, r13
    rcx = t302;

    // 0x140b30fb3: mov rdi, r14
    rdi = v8812;

    // 0x140b30fba: or rcx, rsi
    rcx = t303;

    // 0x140b30fc2: sete cl
    rcx = t304;

    // 0x140b30fc5: and ecx, edx
    rcx = t305;

    // 0x140b30fc7: mov r15, rcx
    r15 = v9070;

    // 0x140b30fd4: mov rsi, rbx
    rsi = v8762;

    // 0x140b30fd7: xor rsi, rdx
    rsi = t306;

    // 0x140b30fda: imul rsi, rdx
    rsi = t307;

    // 0x140b30fde: mov rcx, rsi
    rcx = v9090;

    // 0x140b30fe1: shr rcx, 0x3c
    rcx = t308;

    // 0x140b30fe5: mov r10, rsi
    r10 = v9090;

    // 0x140b30fe8: shr r10, 0x20
    r10 = t309;

    // 0x140b30fec: shr r10, cl
    r10 = t310;

    // 0x140b30fef: xor r10, rsi
    r10 = t311;

    // 0x140b30ff2: imul r10, rdx
    r10 = t312;

    // 0x140b30ff6: xor r10, rax
    r10 = t313;

    // 0x140b30ff9: sub r10, r8
    r10 = t314;

    // 0x140b30ffc: sub r10, r9
    r10 = t315;

    // 0x140b30fff: sub r10, rdi
    r10 = v9145;

    // 0x140b3100c: add rdx, r10
    rdx = t316;

    // 0x140b31019: mov rax, rbx
    rax = v8762;

    // 0x140b3101c: xor rax, rsi
    rax = t317;

    // 0x140b3101f: imul rax, rsi
    rax = t318;

    // 0x140b31023: mov rcx, rax
    rcx = v9182;

    // 0x140b31026: shr rcx, 0x3c
    rcx = t319;

    // 0x140b3102a: mov r10, rax
    r10 = v9182;

    // 0x140b3102d: shr r10, 0x20
    r10 = t320;

    // 0x140b31031: shr r10, cl
    r10 = t321;

    // 0x140b31034: xor r10, rax
    r10 = t322;

    // 0x140b31041: mov r13, rbx
    r13 = v8762;

    // 0x140b31044: xor r13, r11
    r13 = t323;

    // 0x140b31047: imul r13, r11
    r13 = t324;

    // 0x140b3104b: mov rcx, r13
    rcx = v9229;

    // 0x140b3104e: shr rcx, 0x3c
    rcx = t325;

    // 0x140b31052: mov rax, r13
    rax = v9229;

    // 0x140b31055: shr rax, 0x20
    rax = t326;

    // 0x140b31059: shr rax, cl
    rax = t327;

    // 0x140b3105c: imul r10, rsi
    r10 = t328;

    // 0x140b31060: xor rax, r13
    rax = t329;

    // 0x140b31063: imul rax, r11
    rax = t330;

    // 0x140b31067: xor r10, rax
    r10 = t331;

    // 0x140b31074: mov r11, rbx
    r11 = v8762;

    // 0x140b31077: xor r11, rsi
    r11 = t332;

    // 0x140b3107a: imul r11, rsi
    r11 = t333;

    // 0x140b3107e: mov rcx, r11
    rcx = v9291;

    // 0x140b31081: shr rcx, 0x3c
    rcx = t334;

    // 0x140b31085: mov r13, r11
    r13 = v9291;

    // 0x140b31088: shr r13, 0x20
    r13 = t335;

    // 0x140b3108c: shr r13, cl
    r13 = t336;

    // 0x140b31099: xor rcx, r10
    rcx = t337;

    // 0x140b3109c: xor r13, r11
    r13 = t338;

    // 0x140b3109f: imul r13, rsi
    r13 = t339;

    // 0x140b310a3: xor r13, rax
    r13 = t340;

    // 0x140b310b0: xor rsi, r13
    rsi = t341;

    // 0x140b310b3: or rsi, rcx
    rsi = t342;

    // 0x140b310c0: mov r11, rbx
    r11 = v8762;

    // 0x140b310c3: xor r11, r10
    r11 = t343;

    // 0x140b310c6: imul r11, r10
    r11 = t344;

    // 0x140b310ca: mov rcx, r11
    rcx = v9374;

    // 0x140b310cd: shr rcx, 0x3c
    rcx = t345;

    // 0x140b310d1: mov r13, r11
    r13 = v9374;

    // 0x140b310d4: shr r13, 0x20
    r13 = t346;

    // 0x140b310d8: shr r13, cl
    r13 = t347;

    // 0x140b310db: xor r13, r11
    r13 = t348;

    // 0x140b310de: imul r13, r10
    r13 = t349;

    // 0x140b310e2: xor r13, rax
    r13 = t350;

    // 0x140b310ef: xor rcx, r13
    rcx = t351;

    // 0x140b310f2: mov r13, r15
    r13 = v9077;

    // 0x140b310fc: imul rdx, r15
    rdx = t352;

    // 0x140b31100: mov r11, qword ptr [rbp - 0x28]
    r11 = v7954;

    // 0x140b31104: mov r10d, r11d
    r10 = t353;

    // 0x140b31107: and r10b, r12b
    r10 = t354;

    // 0x140b3110a: sub r14, rdi
    r14 = v8812;

    // 0x140b3110d: sub r14, rdx
    r14 = t355;

    // 0x140b31110: movzx r12d, r10b
    r12 = t356;

    // 0x140b31114: imul r14, r12
    r14 = t357;

    // 0x140b3111f: or rcx, rsi
    rcx = t358;

    // 0x140b31127: sete cl
    rcx = t359;

    // 0x140b3112a: and ecx, r11d
    rcx = t360;

    // 0x140b3112d: mov r10, rcx
    r10 = v9506;

    // 0x140b3113a: mov r11, rbx
    r11 = v8762;

    // 0x140b3113d: xor r11, rsi
    r11 = t361;

    // 0x140b31140: imul r11, rsi
    r11 = t362;

    // 0x140b31144: mov rcx, r11
    rcx = v9526;

    // 0x140b31147: shr rcx, 0x3c
    rcx = t363;

    // 0x140b3114b: mov r15, r11
    r15 = v9526;

    // 0x140b3114e: shr r15, 0x20
    r15 = t364;

    // 0x140b31152: shr r15, cl
    r15 = t365;

    // 0x140b31155: xor r15, r11
    r15 = t366;

    // 0x140b31158: imul r15, rsi
    r15 = t367;

    // 0x140b3115c: xor r15, rax
    r15 = t368;

    // 0x140b3115f: mov rcx, r15
    rcx = v9566;

    // 0x140b31162: sub rcx, r8
    rcx = t369;

    // 0x140b31165: sub rcx, r9
    rcx = t370;

    // 0x140b31168: sub rcx, rdi
    rcx = v9583;

    // 0x140b3116b: sub rcx, rdx
    rcx = t371;

    // 0x140b3116e: sub rcx, r14
    rcx = t372;

    // 0x140b3117b: add rax, rcx
    rax = t373;

    // 0x140b3117e: add r8, qword ptr [rbp - 0x68]
    r8 = t374;

    // 0x140b31182: add r8, r9
    r8 = t375;

    // 0x140b31185: add r8, rdi
    r8 = v9633;

    // 0x140b31188: add r8, rdx
    r8 = t376;

    // 0x140b3118b: add r8, r14
    r8 = t377;

    // 0x140b3118e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8240;

    // 0x140b31192: mov ecx, esi
    rcx = t378;

    // 0x140b31194: xor cl, 0x59
    rcx = t379;

    // 0x140b31197: add cl, 0xfc
    rcx = t380;

    // 0x140b3119a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7787;

    // 0x140b311a1: mov r9, r10
    r9 = v9513;

    // 0x140b311ab: imul rax, r10
    rax = t381;

    // 0x140b311af: add r8, rax
    r8 = t382;

    // 0x140b311b2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6979;

    // 0x140b311b6: sub rdi, rdx
    rdi = v9719;

    // 0x140b311b9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7731;

    // 0x140b311bd: or rcx, qword ptr [rbp - 0x10]
    rcx = v9729;

    // 0x140b311c1: mov rax, rcx
    rax = v9731;

    // 0x140b311c4: mov r11, rcx
    r11 = v9731;

    // 0x140b311cb: imul rax, rdi
    rax = t383;

    // 0x140b311d9: xor rcx, rsi
    rcx = t384;

    // 0x140b311dc: add rcx, qword ptr [rbp - 0x58]
    rcx = t385;

    // 0x140b311e0: sub rcx, rdx
    rcx = v9766;

    // 0x140b311e3: sub rcx, rax
    rcx = t386;

    // 0x140b311f0: add rsi, rcx
    rsi = t387;

    // 0x140b311f3: lea rcx, [rax + rdx]
    rcx = v9753;

    // 0x140b311f7: mov rdx, rdi
    rdx = v9721;

    // 0x140b311fa: sub rdx, rax
    rdx = t388;

    // 0x140b311fd: mov r10, qword ptr [rbp - 0x18]
    r10 = v8726;

    // 0x140b31201: imul rsi, r10
    rsi = t389;

    // 0x140b31205: add rcx, rsi
    rcx = t390;

    // 0x140b31208: sub rdx, rsi
    rdx = t391;

    // 0x140b3120b: or r12, qword ptr [rbp - 0x20]
    r12 = v9477;

    // 0x140b31216: or r13, r12
    r13 = t392;

    // 0x140b31219: or r13, r9
    r13 = t393;

    // 0x140b3121c: imul rdx, r13
    rdx = t394;

    // 0x140b31220: mov r14, r13
    r14 = v9859;

    // 0x140b31227: add rdx, rcx
    rdx = t395;

    // 0x140b31238: and rcx, rbx
    rcx = t396;

    // 0x140b3123b: add rcx, rcx
    rcx = t397;

    // 0x140b31248: add rax, rbx
    rax = t398;

    // 0x140b3124b: mov rdx, rax
    rdx = v9921;

    // 0x140b3124e: sub rax, rcx
    rax = t399;

    // 0x140b3125b: lea rsi, [rcx + r8]
    rsi = t400;

    // 0x140b3125f: add rsi, 0x13249
    rsi = t401;

    // 0x140b3126a: add r8, rcx
    r8 = t402;

    // 0x140b31271: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6992;

    // 0x140b31275: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7181;

    // 0x140b3127c: sub rdi, r13
    rdi = t403;

    // 0x140b3127f: mov rcx, r11
    rcx = v9740;

    // 0x140b31282: imul rcx, rdi
    rcx = t404;

    // 0x140b31290: mov r8, rbx
    r8 = v8762;

    // 0x140b31293: and r8, rsi
    r8 = t405;

    // 0x140b31296: and rdx, rsi
    rdx = t406;

    // 0x140b31299: mov r11, rbx
    r11 = v8762;

    // 0x140b3129c: shr r11, 0x27
    r11 = t407;

    // 0x140b312a0: shr rbx, 0x26
    rbx = t408;

    // 0x140b312a4: and ebx, 0x117a25b
    rbx = t409;

    // 0x140b312ad: adc r11d, 0
    r11 = t410;

    // 0x140b312b1: and rax, rsi
    rax = t411;

    // 0x140b312b7: sbb r11d, ebx
    r11 = t412;

    // 0x140b312ba: add r11d, 0x18bd12d
    r11 = t413;

    // 0x140b312c1: shl r11, 0x27
    r11 = t414;

    // 0x140b312c5: sub rax, r13
    rax = t415;

    // 0x140b312c8: add rax, r11
    rax = t416;

    // 0x140b312cb: lea rdx, [rcx + r13]
    rdx = t417;

    // 0x140b312cf: sub rax, rcx
    rax = t418;

    // 0x140b312d2: mov rsi, rdi
    rsi = v9985;

    // 0x140b312d5: sub rsi, rcx
    rsi = t419;

    // 0x140b312d8: imul rax, r10
    rax = t420;

    // 0x140b312dc: add rdx, rax
    rdx = t421;

    // 0x140b312df: sub rsi, rax
    rsi = t422;

    // 0x140b312e2: imul rsi, r14
    rsi = t423;

    // 0x140b312e6: add rsi, rdx
    rsi = t424;

    // 0x140b312ed: mov r10, qword ptr [rbp - 0x48]
    r10 = v7787;

    // 0x140b312f4: mov r14, qword ptr [rbp - 0x60]
    r14 = v7194;

    // 0x140b312f8: or eax, r14d
    rax = t425;

    // 0x140b312fb: lea r9d, [r10 + r14]
    r9 = t426;

    // 0x140b312ff: mov ecx, r9d
    rcx = t426;

    // 0x140b31305: mov eax, r14d
    rax = t427;

    // 0x140b3130d: and eax, edx
    rax = t428;

    // 0x140b3130f: and ecx, edx
    rcx = t429;

    // 0x140b31319: mov r11, r10
    r11 = v10177;

    // 0x140b31320: mov r8, r14
    r8 = v10181;

    // 0x140b31323: shr r8, 0x1a
    r8 = t430;

    // 0x140b31327: mov esi, r8d
    rsi = t431;

    // 0x140b3132a: and esi, ebx
    rsi = t432;

    // 0x140b3132c: lea edx, [r11 + r8]
    rdx = t433;

    // 0x140b31330: or r8d, r11d
    r8 = t434;

    // 0x140b31341: seta dil
    rdi = t435;

    // 0x140b3134f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8282;

    // 0x140b31356: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8203;

    // 0x140b31361: add edx, r13d
    rdx = t433;

    // 0x140b31364: mov eax, edx
    rax = t433;

    // 0x140b31366: and eax, ebx
    rax = t436;

    // 0x140b3136b: sub edx, edi
    rdx = t437;

    // 0x140b3136d: and ebx, edx
    rbx = t438;

    // 0x140b3136f: shl rdx, 0x1a
    rdx = t439;

    // 0x140b31373: or r9, rdx
    r9 = v10368;

    // 0x140b31376: shr r14, 0x34
    r14 = t440;

    // 0x140b31381: or edx, r14d
    rdx = t441;

    // 0x140b313a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6292;

    // 0x140b313ab: mov rax, qword ptr [rbp - 0x70]
    rax = v9943;

    // 0x140b313b3: mov rax, qword ptr [rbp - 0x30]
    rax = v9883;

    // 0x140b313bc: mov rax, qword ptr [rbp - 0x38]
    rax = v10158;

    // 0x140b313c5: seta cl
    rcx = t442;

    // 0x140b313c8: add r8d, edi
    r8 = t443;

    // 0x140b313cb: neg r8d
    r8 = t444;

    // 0x140b313d7: sete al
    rax = t445;

    // 0x140b313da: and eax, edi
    rax = t446;

    // 0x140b313dc: or eax, ecx
    rax = t447;

    // 0x140b313de: add eax, edx
    rax = t448;

    // 0x140b313e0: add r10d, r14d
    r10 = t449;

    // 0x140b313e3: add r10d, esi
    r10 = t449;

    // 0x140b313e6: sub r10d, eax
    r10 = t450;

    // 0x140b313f3: and rax, r9
    rax = t451;

    // 0x140b313f6: shl r10, 0x34
    r10 = t452;

    // 0x140b313fa: or rax, r10
    rax = t453;

    // 0x140b313fd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8240;

    // 0x140b31401: not cl
    rcx = t454;

    // 0x140b31403: or cl, byte ptr [rbp - 1]
    rcx = t455;

    // 0x140b31406: movzx ecx, cl
    rcx = t456;

    // 0x140b31409: and ecx, dword ptr [rbp - 0x80]
    rcx = t457;

    // 0x140b3140c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7142;

    // 0x140b31413: sub rdx, rax
    rdx = t458;

    // 0x140b31416: and ecx, 1
    rcx = t459;

    // 0x140b31419: mov r14, qword ptr [rbp - 0x78]
    r14 = v9859;

    // 0x140b3141d: or rcx, r14
    rcx = t460;

    // 0x140b31420: mov r9, qword ptr [rbp - 0x18]
    r9 = v8726;

    // 0x140b31424: or r14, r9
    r14 = t461;

    // 0x140b31427: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7731;

    // 0x140b3142b: or r14, rdi
    r14 = t462;

    // 0x140b3142e: mov r8, qword ptr [rbp - 0x10]
    r8 = v8655;

    // 0x140b31432: or r14, r8
    r14 = v10688;

    // 0x140b31435: imul rdx, r14
    rdx = t463;

    // 0x140b31439: add rdx, rax
    rdx = t464;

    // 0x140b31444: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7168;

    // 0x140b3144b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7222;

    // 0x140b31452: sub rdx, rsi
    rdx = v10727;

    // 0x140b31455: imul rdx, r14
    rdx = t465;

    // 0x140b31459: add rdx, rsi
    rdx = v10739;

    // 0x140b31464: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7194;

    // 0x140b31468: sub rdx, rax
    rdx = t466;

    // 0x140b3146b: imul rdx, r14
    rdx = t467;

    // 0x140b3146f: add rdx, rax
    rdx = t468;

    // 0x140b3147a: mov rax, qword ptr [rbp - 0xf0]
    rax = v7207;

    // 0x140b31481: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8303;

    // 0x140b31488: sub rax, rdx
    rax = v10795;

    // 0x140b3148b: imul rcx, rax
    rcx = t469;

    // 0x140b3148f: add rcx, rdx
    rcx = v10807;

    // 0x140b314a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6966;

    // 0x140b314a8: add rax, rsi
    rax = t470;

    // 0x140b314ab: imul rax, qword ptr [rbp - 0x88]
    rax = t471;

    // 0x140b314b3: add r15, rsi
    r15 = t472;

    // 0x140b314b6: sub r15, rax
    r15 = t473;

    // 0x140b314c3: add rcx, r15
    rcx = t474;

    // 0x140b314d0: add rdx, rax
    rdx = t475;

    // 0x140b314d3: mov r10, qword ptr [rbp - 0x90]
    r10 = v9513;

    // 0x140b314da: imul rcx, r10
    rcx = t476;

    // 0x140b314de: add rdx, rcx
    rdx = t477;

    // 0x140b314f3: add rax, rsi
    rax = t478;

    // 0x140b31524: add rax, rcx
    rax = v10940;

    // 0x140b31527: imul rax, rdi
    rax = t479;

    // 0x140b3152b: sub rcx, rax
    rcx = t480;

    // 0x140b31538: add rsi, rcx
    rsi = t481;

    // 0x140b3153b: imul rsi, r9
    rsi = t482;

    // 0x140b3153f: sub rcx, rsi
    rcx = t483;

    // 0x140b3154c: lea rdi, [rcx + r9]
    rdi = t484;

    // 0x140b31555: sub rcx, rdi
    rcx = v10976;

    // 0x140b31562: add r8, rcx
    r8 = t485;

    // 0x140b31565: imul r8, qword ptr [rbp - 0x98]
    r8 = t486;

    // 0x140b3156d: or r10, qword ptr [rbp - 0xa0]
    r10 = t487;

    // 0x140b31574: sub rcx, r8
    rcx = t488;

    // 0x140b31577: add rcx, r9
    rcx = t489;

    // 0x140b3157a: imul rcx, r10
    rcx = t490;

    // 0x140b3157e: mov r9, qword ptr [rbp - 0x58]
    r9 = v7140;

    // 0x140b31582: mov r10, qword ptr [rbp - 0x28]
    r10 = v9962;

    // 0x140b31586: add r9, r10
    r9 = t491;

    // 0x140b31589: add r9, 0x13249
    r9 = t492;

    // 0x140b31590: add rax, rdx
    rax = v10950;

    // 0x140b31593: add rax, rsi
    rax = t493;

    // 0x140b31596: add rax, rdi
    rax = v11069;

    // 0x140b31599: add rax, r8
    rax = t494;

    // 0x140b3159c: add rax, rcx
    rax = t495;

    // 0x140b315a9: add rcx, rax
    rcx = t496;

    // 0x140b315ac: add rcx, r9
    rcx = t497;

    // 0x140b315b6: pop rbp
    rbp = v6939;

    // 0x1403d32eb: mov rsp, r12
    rsp = v10476;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10491;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10504;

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
    r9 = v10708;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10743;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10776;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10811;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11151;

    // 0x14014ff7b: mov rax, rcx
    rax = v11145;

    // 0x14014ff88: mov r10, rsi
    r10 = v11279;

    // 0x14014ff8b: imul r10, r8
    r10 = t498;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11287;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t499;

    // 0x14014ff96: mov rcx, r10
    rcx = v11287;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t500;

    // 0x14014ff9d: shr rbx, cl
    rbx = t501;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11201;

    // 0x14014ffa3: xor rbx, r10
    rbx = t502;

    // 0x14014ffa6: imul rbx, r8
    rbx = t503;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t504;

    // 0x14014ffad: shl rax, 0x30
    rax = t505;

    // 0x14014ffb1: or rax, r9
    rax = t506;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t507;

    // 0x14014ffc9: neg rcx
    rcx = t508;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t509;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t510;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t511;

    // 0x14014fff8: imul rdx, rbx
    rdx = t512;

    // 0x140150003: sub r9, rdx
    r9 = t513;

    // 0x140150006: mov rdx, rax
    rdx = v11343;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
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
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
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
    *(uint8_t*)0x7fff001fee97 = t528;
    *(uint8_t*)0x7fff001fee96 = t529;
    *(uint8_t*)0x7fff001fee95 = t530;
    *(uint8_t*)0x7fff001fee94 = t531;
    *(uint8_t*)0x7fff001fee93 = t532;
    *(uint8_t*)0x7fff001fee92 = t533;
    *(uint8_t*)0x7fff001fee91 = t534;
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
    *(uint8_t*)0x7fff001feecf = t535;
    *(uint8_t*)0x7fff001feece = t536;
    *(uint8_t*)0x7fff001feecd = t537;
    *(uint8_t*)0x7fff001feecc = t538;
    *(uint8_t*)0x7fff001feecb = t539;
    *(uint8_t*)0x7fff001feeca = t540;
    *(uint8_t*)0x7fff001feec9 = t541;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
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
    *(uint8_t*)0x7fff001fef2f = t549;
    *(uint8_t*)0x7fff001fef2e = t550;
    *(uint8_t*)0x7fff001fef2d = t551;
    *(uint8_t*)0x7fff001fef2c = t552;
    *(uint8_t*)0x7fff001fef2b = t553;
    *(uint8_t*)0x7fff001fef2a = t554;
    *(uint8_t*)0x7fff001fef29 = t555;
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
    *(uint8_t*)0x7fff001fef3f = t556;
    *(uint8_t*)0x7fff001fef3e = t557;
    *(uint8_t*)0x7fff001fef3d = t558;
    *(uint8_t*)0x7fff001fef3c = t559;
    *(uint8_t*)0x7fff001fef3b = t560;
    *(uint8_t*)0x7fff001fef3a = t561;
    *(uint8_t*)0x7fff001fef39 = t562;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t563;
    *(uint8_t*)0x7fff001fef46 = t564;
    *(uint8_t*)0x7fff001fef45 = t565;
    *(uint8_t*)0x7fff001fef44 = t566;
    *(uint8_t*)0x7fff001fef43 = t567;
    *(uint8_t*)0x7fff001fef42 = t568;
    *(uint8_t*)0x7fff001fef41 = t569;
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
    *(uint8_t*)0x7fff001fef67 = t570;
    *(uint8_t*)0x7fff001fef66 = t571;
    *(uint8_t*)0x7fff001fef65 = t572;
    *(uint8_t*)0x7fff001fef64 = t573;
    *(uint8_t*)0x7fff001fef63 = t574;
    *(uint8_t*)0x7fff001fef62 = t575;
    *(uint8_t*)0x7fff001fef61 = t576;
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
    *(uint8_t*)0x7fff001fef97 = t577;
    *(uint8_t*)0x7fff001fef96 = t578;
    *(uint8_t*)0x7fff001fef95 = t579;
    *(uint8_t*)0x7fff001fef94 = t580;
    *(uint8_t*)0x7fff001fef93 = t581;
    *(uint8_t*)0x7fff001fef92 = t582;
    *(uint8_t*)0x7fff001fef91 = t583;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t584;
    *(uint8_t*)0x7fff001fef9e = t585;
    *(uint8_t*)0x7fff001fef9d = t586;
    *(uint8_t*)0x7fff001fef9c = t587;
    *(uint8_t*)0x7fff001fef9b = t588;
    *(uint8_t*)0x7fff001fef9a = t589;
    *(uint8_t*)0x7fff001fef99 = t590;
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
    *(uint8_t*)0x7fff001fefb7 = t591;
    *(uint8_t*)0x7fff001fefb6 = t592;
    *(uint8_t*)0x7fff001fefb5 = t593;
    *(uint8_t*)0x7fff001fefb4 = t594;
    *(uint8_t*)0x7fff001fefb3 = t595;
    *(uint8_t*)0x7fff001fefb2 = t596;
    *(uint8_t*)0x7fff001fefb1 = t597;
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

    // 0x140462cb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416105a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416105b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b308d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t570;
    *(uint8_t*)0x7fff001fee36 = t571;
    *(uint8_t*)0x7fff001fee35 = t572;
    *(uint8_t*)0x7fff001fee34 = t573;
    *(uint8_t*)0x7fff001fee33 = t574;
    *(uint8_t*)0x7fff001fee32 = t575;
    *(uint8_t*)0x7fff001fee31 = t576;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b308e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140b308ec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t598;
    *(uint8_t*)0x7fff001fee06 = t599;
    *(uint8_t*)0x7fff001fee05 = t600;
    *(uint8_t*)0x7fff001fee04 = t601;
    *(uint8_t*)0x7fff001fee03 = t602;
    *(uint8_t*)0x7fff001fee02 = t603;
    *(uint8_t*)0x7fff001fee01 = t604;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140b308f5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t605;
    *(uint8_t*)0x7fff001fedfe = t606;
    *(uint8_t*)0x7fff001fedfd = t607;
    *(uint8_t*)0x7fff001fedfc = t608;
    *(uint8_t*)0x7fff001fedfb = t609;
    *(uint8_t*)0x7fff001fedfa = t610;
    *(uint8_t*)0x7fff001fedf9 = t611;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140b30920: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x78f5fd844c161e65;

    // 0x140b30934: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x78f5fd844c161e66;

    // 0x140b30948: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140b3094f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x140b3096e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t612;
    *(uint8_t*)0x7fff001fed86 = t613;
    *(uint8_t*)0x7fff001fed85 = t614;
    *(uint8_t*)0x7fff001fed84 = t615;
    *(uint8_t*)0x7fff001fed83 = t616;
    *(uint8_t*)0x7fff001fed82 = t617;
    *(uint8_t*)0x7fff001fed81 = t618;
    *(uint64_t*)0x7fff001fed80 = v2933;

    // 0x140b3098f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t619;
    *(uint8_t*)0x7fff001fed56 = t620;
    *(uint8_t*)0x7fff001fed55 = t621;
    *(uint8_t*)0x7fff001fed54 = t622;
    *(uint8_t*)0x7fff001fed53 = t623;
    *(uint8_t*)0x7fff001fed52 = t624;
    *(uint8_t*)0x7fff001fed51 = t625;
    *(uint64_t*)0x7fff001fed50 = v2968;

    // 0x140b3099e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x140b309aa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t626;
    *(uint8_t*)0x7fff001fed4e = t627;
    *(uint8_t*)0x7fff001fed4d = t628;
    *(uint8_t*)0x7fff001fed4c = t629;
    *(uint8_t*)0x7fff001fed4b = t630;
    *(uint8_t*)0x7fff001fed4a = t631;
    *(uint8_t*)0x7fff001fed49 = t632;
    *(uint64_t*)0x7fff001fed48 = v2994;

    // 0x140b309b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t633;
    *(uint8_t*)0x7fff001fed6e = t634;
    *(uint8_t*)0x7fff001fed6d = t635;
    *(uint8_t*)0x7fff001fed6c = t636;
    *(uint8_t*)0x7fff001fed6b = t637;
    *(uint8_t*)0x7fff001fed6a = t638;
    *(uint8_t*)0x7fff001fed69 = t639;
    *(uint64_t*)0x7fff001fed68 = v3007;

    // 0x140b309c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t640;
    *(uint8_t*)0x7fff001fedd6 = t641;
    *(uint8_t*)0x7fff001fedd5 = t642;
    *(uint8_t*)0x7fff001fedd4 = t643;
    *(uint8_t*)0x7fff001fedd3 = t644;
    *(uint8_t*)0x7fff001fedd2 = t645;
    *(uint8_t*)0x7fff001fedd1 = t646;
    *(uint64_t*)0x7fff001fedd0 = v3020;

    // 0x140b309d4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t647;
    *(uint8_t*)0x7fff001fed46 = t648;
    *(uint8_t*)0x7fff001fed45 = t649;
    *(uint8_t*)0x7fff001fed44 = t650;
    *(uint8_t*)0x7fff001fed43 = t651;
    *(uint8_t*)0x7fff001fed42 = t652;
    *(uint8_t*)0x7fff001fed41 = t653;
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x140b30a18: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140b30b15: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x140b30b26: cmp r13d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30b33: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30ba4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3610;

    // 0x140b30c28: cmp r8, r15
    *(bytes<0>*)<sym> = 0x3aaf37dc99c6602;

    // 0x140b30c3a: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2966;

    // 0x140b30c4b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3777;

    // 0x140b30ca2: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3554;

    // 0x140b30cdf: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v4026;

    // 0x140b30d2a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4105;

    // 0x140b30de5: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4126;

    // 0x140b30e5d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x95500a8022fff9b;

    // 0x140b30e6a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4478;

    // 0x140b30e92: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4063;

    // 0x140b30e99: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4546;

    // 0x140b30faf: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4859;

    // 0x140b30fc5: and ecx, edx
    *(bytes<0>*)<sym> = t654;

    // 0x140b310f5: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t655;
    *(uint8_t*)0x7fff001fed9e = t656;
    *(uint8_t*)0x7fff001fed9d = t657;
    *(uint8_t*)0x7fff001fed9c = t658;
    *(uint8_t*)0x7fff001fed9b = t659;
    *(uint8_t*)0x7fff001fed9a = t660;
    *(uint8_t*)0x7fff001fed99 = t661;
    *(uint64_t*)0x7fff001fed98 = v4897;

    // 0x140b31118: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5294;

    // 0x140b3112a: and ecx, r11d
    *(bytes<0>*)<sym> = t662;

    // 0x140b311a4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t663;
    *(uint8_t*)0x7fff001feda6 = t664;
    *(uint8_t*)0x7fff001feda5 = t665;
    *(uint8_t*)0x7fff001feda4 = t666;
    *(uint8_t*)0x7fff001feda3 = t667;
    *(uint8_t*)0x7fff001feda2 = t668;
    *(uint8_t*)0x7fff001feda1 = t669;
    *(uint64_t*)0x7fff001feda0 = v5330;

    // 0x140b311c7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5547;

    // 0x140b3120f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5650;

    // 0x140b31223: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t670;
    *(uint8_t*)0x7fff001fedbe = t671;
    *(uint8_t*)0x7fff001fedbd = t672;
    *(uint8_t*)0x7fff001fedbc = t673;
    *(uint8_t*)0x7fff001fedbb = t674;
    *(uint8_t*)0x7fff001fedba = t675;
    *(uint8_t*)0x7fff001fedb9 = t676;
    *(uint64_t*)0x7fff001fedb8 = v5675;

    // 0x140b3122a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t677;
    *(uint8_t*)0x7fff001fee06 = t678;
    *(uint8_t*)0x7fff001fee05 = t679;
    *(uint8_t*)0x7fff001fee04 = t680;
    *(uint8_t*)0x7fff001fee03 = t681;
    *(uint8_t*)0x7fff001fee02 = t682;
    *(uint8_t*)0x7fff001fee01 = t683;
    *(uint64_t*)0x7fff001fee00 = v5699;

    // 0x140b31266: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t684;
    *(uint8_t*)0x7fff001fedc6 = t685;
    *(uint8_t*)0x7fff001fedc5 = t686;
    *(uint8_t*)0x7fff001fedc4 = t687;
    *(uint8_t*)0x7fff001fedc3 = t688;
    *(uint8_t*)0x7fff001fedc2 = t689;
    *(uint8_t*)0x7fff001fedc1 = t690;
    *(uint64_t*)0x7fff001fedc0 = v5759;

    // 0x140b3126d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v5778;

    // 0x140b312a4: and ebx, 0x117a25b
    *(bytes<0>*)<sym> = t698;

    // 0x140b312aa: cmp rdx, r8
    *(bytes<0>*)<sym> = t699;

    // 0x140b312ad: adc r11d, 0
    *(bytes<0>*)<sym> = t700;

    // 0x140b312b4: cmp rdx, rax
    *(bytes<0>*)<sym> = t701;

    // 0x140b312b7: sbb r11d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x140b312ba: add r11d, 0x18bd12d
    *(bytes<0>*)<sym> = t703;

    // 0x140b312e9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t704;
    *(uint8_t*)0x7fff001fedfe = t705;
    *(uint8_t*)0x7fff001fedfd = t706;
    *(uint8_t*)0x7fff001fedfc = t707;
    *(uint8_t*)0x7fff001fedfb = t708;
    *(uint8_t*)0x7fff001fedfa = t709;
    *(uint8_t*)0x7fff001fedf9 = t710;
    *(uint64_t*)0x7fff001fedf8 = v5974;

    // 0x140b312f8: or eax, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x140b312fb: lea r9d, [r10 + r14]
    *(bytes<0>*)<sym> = t711;

    // 0x140b31305: mov eax, r14d
    *(bytes<0>*)<sym> = t711;

    // 0x140b3130d: and eax, edx
    *(bytes<0>*)<sym> = t712;

    // 0x140b3130f: and ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x140b31327: mov esi, r8d
    *(bytes<0>*)<sym> = t714;

    // 0x140b3132a: and esi, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x140b3132c: lea edx, [r11 + r8]
    *(bytes<0>*)<sym> = t714;

    // 0x140b31330: or r8d, r11d
    *(bytes<0>*)<sym> = t714;

    // 0x140b31336: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b3133e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x140b3135d: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fed37 = 0xe5;
    *(uint8_t*)0x7fff001fed36 = 0x75;
    *(uint8_t*)0x7fff001fed35 = 0xd7;
    *(uint8_t*)0x7fff001fed34 = 0xdb;
    *(uint8_t*)0x7fff001fed33 = 0xe4;
    *(uint8_t*)0x7fff001fed32 = 0x67;
    *(uint8_t*)0x7fff001fed31 = 0x31;
    *(uint64_t*)0x7fff001fed30 = v6126;

    // 0x140b31366: and eax, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x140b3136b: sub edx, edi
    *(bytes<0>*)<sym> = t718;

    // 0x140b3136d: and ebx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x140b31381: or edx, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x140b31386: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b31390: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b313a2: cmp ebx, eax
    *(bytes<0>*)<sym> = t721;

    // 0x140b313af: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v6294;

    // 0x140b313b7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v6307;

    // 0x140b313c0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v6320;

    // 0x140b313c8: add r8d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x140b313cb: neg r8d
    *(bytes<0>*)<sym> = t744;

    // 0x140b313d0: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t745;

    // 0x140b313da: and eax, edi
    *(bytes<0>*)<sym> = t746;

    // 0x140b313dc: or eax, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x140b313de: add eax, edx
    *(bytes<0>*)<sym> = t748;

    // 0x140b313e0: add r10d, r14d
    *(bytes<0>*)<sym> = t720;

    // 0x140b313e6: sub r10d, eax
    *(bytes<0>*)<sym> = t749;

    // 0x140b3143c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t750;
    *(uint8_t*)0x7fff001fef2e = t751;
    *(uint8_t*)0x7fff001fef2d = t752;
    *(uint8_t*)0x7fff001fef2c = t753;
    *(uint8_t*)0x7fff001fef2b = t754;
    *(uint8_t*)0x7fff001fef2a = t755;
    *(uint8_t*)0x7fff001fef29 = t756;
    *(uint64_t*)0x7fff001fef28 = v6520;

    // 0x140b3145c: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t757;
    *(uint8_t*)0x7fff001fef46 = t758;
    *(uint8_t*)0x7fff001fef45 = t759;
    *(uint8_t*)0x7fff001fef44 = t760;
    *(uint8_t*)0x7fff001fef43 = t761;
    *(uint8_t*)0x7fff001fef42 = t762;
    *(uint8_t*)0x7fff001fef41 = t763;
    *(uint64_t*)0x7fff001fef40 = v6555;

    // 0x140b31472: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t764;
    *(uint8_t*)0x7fff001fef9e = t765;
    *(uint8_t*)0x7fff001fef9d = t766;
    *(uint8_t*)0x7fff001fef9c = t767;
    *(uint8_t*)0x7fff001fef9b = t768;
    *(uint8_t*)0x7fff001fef9a = t769;
    *(uint8_t*)0x7fff001fef99 = t770;
    *(uint64_t*)0x7fff001fef98 = v6588;

    // 0x140b31492: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t771;
    *(uint8_t*)0x7fff001fefb6 = t772;
    *(uint8_t*)0x7fff001fefb5 = t773;
    *(uint8_t*)0x7fff001fefb4 = t774;
    *(uint8_t*)0x7fff001fefb3 = t775;
    *(uint8_t*)0x7fff001fefb2 = t776;
    *(uint8_t*)0x7fff001fefb1 = t777;
    *(uint64_t*)0x7fff001fefb0 = v6623;

    // 0x140b314e1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t778;
    *(uint8_t*)0x7fff001fefde = t779;
    *(uint8_t*)0x7fff001fefdd = t780;
    *(uint8_t*)0x7fff001fefdc = t781;
    *(uint8_t*)0x7fff001fefdb = t782;
    *(uint8_t*)0x7fff001fefda = t783;
    *(uint8_t*)0x7fff001fefd9 = t784;
    *(uint64_t*)0x7fff001fefd8 = v6700;

    // 0x140b314f6: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6721;

    // 0x140b308d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v6939;

    // 0x140b308e3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t792;
    *(uint8_t*)0x7fff001fedce = t793;
    *(uint8_t*)0x7fff001fedcd = t794;
    *(uint8_t*)0x7fff001fedcc = t795;
    *(uint8_t*)0x7fff001fedcb = t796;
    *(uint8_t*)0x7fff001fedca = t797;
    *(uint8_t*)0x7fff001fedc9 = t798;
    *(uint64_t*)0x7fff001fedc8 = v6966;

    // 0x140b308ec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t799;
    *(uint8_t*)0x7fff001fee06 = t800;
    *(uint8_t*)0x7fff001fee05 = t801;
    *(uint8_t*)0x7fff001fee04 = t802;
    *(uint8_t*)0x7fff001fee03 = t803;
    *(uint8_t*)0x7fff001fee02 = t804;
    *(uint8_t*)0x7fff001fee01 = t805;
    *(uint64_t*)0x7fff001fee00 = v6979;

    // 0x140b308f5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t806;
    *(uint8_t*)0x7fff001fedfe = t807;
    *(uint8_t*)0x7fff001fedfd = t808;
    *(uint8_t*)0x7fff001fedfc = t809;
    *(uint8_t*)0x7fff001fedfb = t810;
    *(uint8_t*)0x7fff001fedfa = t811;
    *(uint8_t*)0x7fff001fedf9 = t812;
    *(uint64_t*)0x7fff001fedf8 = v6992;

    // 0x140b30920: cmp r8, rdx
    *(bytes<0>*)<sym> = t813;

    // 0x140b30923: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t814;
    *(uint8_t*)0x7fff001fee2f = t814;

    // 0x140b30934: cmp r8, rsi
    *(bytes<0>*)<sym> = t815;

    // 0x140b30948: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7005;

    // 0x140b3094f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7068;

    // 0x140b3096e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t816;
    *(uint8_t*)0x7fff001fed86 = t817;
    *(uint8_t*)0x7fff001fed85 = t818;
    *(uint8_t*)0x7fff001fed84 = t819;
    *(uint8_t*)0x7fff001fed83 = t820;
    *(uint8_t*)0x7fff001fed82 = t821;
    *(uint8_t*)0x7fff001fed81 = t822;
    *(uint64_t*)0x7fff001fed80 = v7107;

    // 0x140b3098f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t823;
    *(uint8_t*)0x7fff001fed56 = t824;
    *(uint8_t*)0x7fff001fed55 = t825;
    *(uint8_t*)0x7fff001fed54 = t826;
    *(uint8_t*)0x7fff001fed53 = t827;
    *(uint8_t*)0x7fff001fed52 = t828;
    *(uint8_t*)0x7fff001fed51 = t829;
    *(uint64_t*)0x7fff001fed50 = v7142;

    // 0x140b3099e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7155;

    // 0x140b309aa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t830;
    *(uint8_t*)0x7fff001fed4e = t831;
    *(uint8_t*)0x7fff001fed4d = t832;
    *(uint8_t*)0x7fff001fed4c = t833;
    *(uint8_t*)0x7fff001fed4b = t834;
    *(uint8_t*)0x7fff001fed4a = t835;
    *(uint8_t*)0x7fff001fed49 = t836;
    *(uint64_t*)0x7fff001fed48 = v7168;

    // 0x140b309b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t837;
    *(uint8_t*)0x7fff001fed6e = t838;
    *(uint8_t*)0x7fff001fed6d = t839;
    *(uint8_t*)0x7fff001fed6c = t840;
    *(uint8_t*)0x7fff001fed6b = t841;
    *(uint8_t*)0x7fff001fed6a = t842;
    *(uint8_t*)0x7fff001fed69 = t843;
    *(uint64_t*)0x7fff001fed68 = v7181;

    // 0x140b309c8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t844;
    *(uint8_t*)0x7fff001fedd6 = t845;
    *(uint8_t*)0x7fff001fedd5 = t846;
    *(uint8_t*)0x7fff001fedd4 = t847;
    *(uint8_t*)0x7fff001fedd3 = t848;
    *(uint8_t*)0x7fff001fedd2 = t849;
    *(uint8_t*)0x7fff001fedd1 = t850;
    *(uint64_t*)0x7fff001fedd0 = v7194;

    // 0x140b309d4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t851;
    *(uint8_t*)0x7fff001fed46 = t852;
    *(uint8_t*)0x7fff001fed45 = t853;
    *(uint8_t*)0x7fff001fed44 = t854;
    *(uint8_t*)0x7fff001fed43 = t855;
    *(uint8_t*)0x7fff001fed42 = t856;
    *(uint8_t*)0x7fff001fed41 = t857;
    *(uint64_t*)0x7fff001fed40 = v7207;

    // 0x140b30a18: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v6292;

    // 0x140b30b15: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7222;

    // 0x140b30b26: cmp r13d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30b33: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b30b50: mov r15d, r8d
    *(bytes<0>*)<sym> = t858;

    // 0x140b30b72: movzx ebx, cl
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x140b30ba4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7787;

    // 0x140b30c28: cmp r8, r15
    *(bytes<0>*)<sym> = t861;

    // 0x140b30c3a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v7140;

    // 0x140b30c4b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7954;

    // 0x140b30ca2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t862;
    *(uint8_t*)0x7fff001fede6 = t863;
    *(uint8_t*)0x7fff001fede5 = t864;
    *(uint8_t*)0x7fff001fede4 = t865;
    *(uint8_t*)0x7fff001fede3 = t866;
    *(uint8_t*)0x7fff001fede2 = t867;
    *(uint8_t*)0x7fff001fede1 = t868;
    *(uint64_t*)0x7fff001fede0 = v7731;

    // 0x140b30cdf: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t869;
    *(uint8_t*)0x7fff001fed8e = t870;
    *(uint8_t*)0x7fff001fed8d = t871;
    *(uint8_t*)0x7fff001fed8c = t872;
    *(uint8_t*)0x7fff001fed8b = t873;
    *(uint8_t*)0x7fff001fed8a = t874;
    *(uint8_t*)0x7fff001fed89 = t875;
    *(uint64_t*)0x7fff001fed88 = v8203;

    // 0x140b30d2a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t876;
    *(uint8_t*)0x7fff001fed7e = t877;
    *(uint8_t*)0x7fff001fed7d = t878;
    *(uint8_t*)0x7fff001fed7c = t879;
    *(uint8_t*)0x7fff001fed7b = t880;
    *(uint8_t*)0x7fff001fed7a = t881;
    *(uint8_t*)0x7fff001fed79 = t882;
    *(uint64_t*)0x7fff001fed78 = v8282;

    // 0x140b30de5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8303;

    // 0x140b30e5d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x95500a8022fff9b;

    // 0x140b30e6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8655;

    // 0x140b30e86: mov edi, r9d
    *(bytes<0>*)<sym> = t883;

    // 0x140b30e8c: mov eax, r15d
    *(bytes<0>*)<sym> = t884;

    // 0x140b30e92: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t885;
    *(uint8_t*)0x7fff001fedf6 = t886;
    *(uint8_t*)0x7fff001fedf5 = t887;
    *(uint8_t*)0x7fff001fedf4 = t888;
    *(uint8_t*)0x7fff001fedf3 = t889;
    *(uint8_t*)0x7fff001fedf2 = t890;
    *(uint8_t*)0x7fff001fedf1 = t891;
    *(uint64_t*)0x7fff001fedf0 = v8240;

    // 0x140b30e96: and eax, r9d
    *(bytes<0>*)<sym> = t892;

    // 0x140b30e99: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t893;
    *(uint8_t*)0x7fff001fee1e = t894;
    *(uint8_t*)0x7fff001fee1d = t895;
    *(uint8_t*)0x7fff001fee1c = t896;
    *(uint8_t*)0x7fff001fee1b = t897;
    *(uint8_t*)0x7fff001fee1a = t898;
    *(uint8_t*)0x7fff001fee19 = t899;
    *(uint64_t*)0x7fff001fee18 = v8726;

    // 0x140b30faf: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9039;

    // 0x140b30fc5: and ecx, edx
    *(bytes<0>*)<sym> = t900;

    // 0x140b310f5: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t901;
    *(uint8_t*)0x7fff001fed9e = t902;
    *(uint8_t*)0x7fff001fed9d = t903;
    *(uint8_t*)0x7fff001fed9c = t904;
    *(uint8_t*)0x7fff001fed9b = t905;
    *(uint8_t*)0x7fff001fed9a = t906;
    *(uint8_t*)0x7fff001fed99 = t907;
    *(uint64_t*)0x7fff001fed98 = v9077;

    // 0x140b31104: mov r10d, r11d
    *(bytes<0>*)<sym> = t908;

    // 0x140b31110: movzx r12d, r10b
    *(bytes<0>*)<sym> = t909;
    *(bytes<0>*)<sym> = t910;

    // 0x140b31118: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t911;
    *(uint8_t*)0x7fff001fed96 = t912;
    *(uint8_t*)0x7fff001fed95 = t913;
    *(uint8_t*)0x7fff001fed94 = t914;
    *(uint8_t*)0x7fff001fed93 = t915;
    *(uint8_t*)0x7fff001fed92 = t916;
    *(uint8_t*)0x7fff001fed91 = t917;
    *(uint64_t*)0x7fff001fed90 = v9477;

    // 0x140b3112a: and ecx, r11d
    *(bytes<0>*)<sym> = t918;

    // 0x140b31192: mov ecx, esi
    *(bytes<0>*)<sym> = t919;

    // 0x140b311a4: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t920;
    *(uint8_t*)0x7fff001feda6 = t921;
    *(uint8_t*)0x7fff001feda5 = t922;
    *(uint8_t*)0x7fff001feda4 = t923;
    *(uint8_t*)0x7fff001feda3 = t924;
    *(uint8_t*)0x7fff001feda2 = t925;
    *(uint8_t*)0x7fff001feda1 = t926;
    *(uint64_t*)0x7fff001feda0 = v9513;

    // 0x140b311c7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t927;
    *(uint8_t*)0x7fff001fedb6 = t928;
    *(uint8_t*)0x7fff001fedb5 = t929;
    *(uint8_t*)0x7fff001fedb4 = t930;
    *(uint8_t*)0x7fff001fedb3 = t866;
    *(uint8_t*)0x7fff001fedb2 = t867;
    *(uint8_t*)0x7fff001fedb1 = t868;
    *(uint64_t*)0x7fff001fedb0 = v9731;

    // 0x140b3120f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t931;
    *(uint8_t*)0x7fff001fedae = t932;
    *(uint8_t*)0x7fff001fedad = t933;
    *(uint8_t*)0x7fff001fedac = t934;
    *(uint8_t*)0x7fff001fedab = t915;
    *(uint8_t*)0x7fff001fedaa = t916;
    *(uint8_t*)0x7fff001feda9 = t917;
    *(uint64_t*)0x7fff001feda8 = v9834;

    // 0x140b31223: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t935;
    *(uint8_t*)0x7fff001fedbe = t936;
    *(uint8_t*)0x7fff001fedbd = t937;
    *(uint8_t*)0x7fff001fedbc = t938;
    *(uint8_t*)0x7fff001fedbb = t939;
    *(uint8_t*)0x7fff001fedba = t940;
    *(uint8_t*)0x7fff001fedb9 = t941;
    *(uint64_t*)0x7fff001fedb8 = v9859;

    // 0x140b3122a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t942;
    *(uint8_t*)0x7fff001fee06 = t943;
    *(uint8_t*)0x7fff001fee05 = t944;
    *(uint8_t*)0x7fff001fee04 = t945;
    *(uint8_t*)0x7fff001fee03 = t946;
    *(uint8_t*)0x7fff001fee02 = t947;
    *(uint8_t*)0x7fff001fee01 = t948;
    *(uint64_t*)0x7fff001fee00 = v9883;

    // 0x140b31266: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t949;
    *(uint8_t*)0x7fff001fedc6 = t950;
    *(uint8_t*)0x7fff001fedc5 = t951;
    *(uint8_t*)0x7fff001fedc4 = t952;
    *(uint8_t*)0x7fff001fedc3 = t953;
    *(uint8_t*)0x7fff001fedc2 = t954;
    *(uint8_t*)0x7fff001fedc1 = t955;
    *(uint64_t*)0x7fff001fedc0 = v9943;

    // 0x140b3126d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t956;
    *(uint8_t*)0x7fff001fee0e = t957;
    *(uint8_t*)0x7fff001fee0d = t958;
    *(uint8_t*)0x7fff001fee0c = t959;
    *(uint8_t*)0x7fff001fee0b = t960;
    *(uint8_t*)0x7fff001fee0a = t961;
    *(uint8_t*)0x7fff001fee09 = t962;
    *(uint64_t*)0x7fff001fee08 = v9962;

    // 0x140b312a4: and ebx, 0x117a25b
    *(bytes<0>*)<sym> = t963;

    // 0x140b312aa: cmp rdx, r8
    *(bytes<0>*)<sym> = t964;

    // 0x140b312ad: adc r11d, 0
    *(bytes<0>*)<sym> = t965;

    // 0x140b312b4: cmp rdx, rax
    *(bytes<0>*)<sym> = t966;

    // 0x140b312b7: sbb r11d, ebx
    *(bytes<0>*)<sym> = t967;

    // 0x140b312ba: add r11d, 0x18bd12d
    *(bytes<0>*)<sym> = t968;

    // 0x140b312e9: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t969;
    *(uint8_t*)0x7fff001fedfe = t970;
    *(uint8_t*)0x7fff001fedfd = t971;
    *(uint8_t*)0x7fff001fedfc = t972;
    *(uint8_t*)0x7fff001fedfb = t973;
    *(uint8_t*)0x7fff001fedfa = t974;
    *(uint8_t*)0x7fff001fedf9 = t975;
    *(uint64_t*)0x7fff001fedf8 = v10158;

    // 0x140b312f8: or eax, r14d
    *(bytes<0>*)<sym> = t976;

    // 0x140b312fb: lea r9d, [r10 + r14]
    *(bytes<0>*)<sym> = t976;

    // 0x140b31305: mov eax, r14d
    *(bytes<0>*)<sym> = t976;

    // 0x140b3130d: and eax, edx
    *(bytes<0>*)<sym> = t977;

    // 0x140b3130f: and ecx, edx
    *(bytes<0>*)<sym> = t978;

    // 0x140b31327: mov esi, r8d
    *(bytes<0>*)<sym> = t979;

    // 0x140b3132a: and esi, ebx
    *(bytes<0>*)<sym> = t980;

    // 0x140b3132c: lea edx, [r11 + r8]
    *(bytes<0>*)<sym> = t979;

    // 0x140b31330: or r8d, r11d
    *(bytes<0>*)<sym> = t979;

    // 0x140b31336: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b3133e: cmp r9d, ecx
    *(bytes<0>*)<sym> = t981;

    // 0x140b3135d: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001ff00f = t982;
    *(uint8_t*)0x7fff001ff00e = t983;
    *(uint8_t*)0x7fff001ff00d = t984;
    *(uint8_t*)0x7fff001ff00c = t985;
    *(uint8_t*)0x7fff001ff00b = t986;
    *(uint8_t*)0x7fff001ff00a = t987;
    *(uint8_t*)0x7fff001ff009 = t988;
    *(uint64_t*)0x7fff001ff008 = v10310;

    // 0x140b31366: and eax, ebx
    *(bytes<0>*)<sym> = t989;

    // 0x140b3136b: sub edx, edi
    *(bytes<0>*)<sym> = t990;

    // 0x140b3136d: and ebx, edx
    *(bytes<0>*)<sym> = t991;

    // 0x140b31381: or edx, r14d
    *(bytes<0>*)<sym> = t992;

    // 0x140b31386: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b31390: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b313a2: cmp ebx, eax
    *(bytes<0>*)<sym> = t993;

    // 0x140b313af: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t994;
    *(uint8_t*)0x7fff001fee46 = t995;
    *(uint8_t*)0x7fff001fee45 = t996;
    *(uint8_t*)0x7fff001fee44 = t997;
    *(uint8_t*)0x7fff001fee43 = t998;
    *(uint8_t*)0x7fff001fee42 = t999;
    *(uint8_t*)0x7fff001fee41 = t1000;
    *(uint64_t*)0x7fff001fee40 = v10478;

    // 0x140b313b7: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1001;
    *(uint8_t*)0x7fff001fee4e = t1002;
    *(uint8_t*)0x7fff001fee4d = t1003;
    *(uint8_t*)0x7fff001fee4c = t1004;
    *(uint8_t*)0x7fff001fee4b = t1005;
    *(uint8_t*)0x7fff001fee4a = t1006;
    *(uint8_t*)0x7fff001fee49 = t1007;
    *(uint64_t*)0x7fff001fee48 = v10491;

    // 0x140b313c0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1008;
    *(uint8_t*)0x7fff001fee76 = t1009;
    *(uint8_t*)0x7fff001fee75 = t1010;
    *(uint8_t*)0x7fff001fee74 = t1011;
    *(uint8_t*)0x7fff001fee73 = t1012;
    *(uint8_t*)0x7fff001fee72 = t1013;
    *(uint8_t*)0x7fff001fee71 = t1014;
    *(uint64_t*)0x7fff001fee70 = v10504;

    // 0x140b313c8: add r8d, edi
    *(bytes<0>*)<sym> = t1015;

    // 0x140b313cb: neg r8d
    *(bytes<0>*)<sym> = t1016;

    // 0x140b313d0: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t1017;

    // 0x140b313da: and eax, edi
    *(bytes<0>*)<sym> = t1018;

    // 0x140b313dc: or eax, ecx
    *(bytes<0>*)<sym> = t1019;

    // 0x140b313de: add eax, edx
    *(bytes<0>*)<sym> = t1020;

    // 0x140b313e0: add r10d, r14d
    *(bytes<0>*)<sym> = t992;

    // 0x140b313e6: sub r10d, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x140b31406: movzx ecx, cl
    *(bytes<0>*)<sym> = t1022;
    *(bytes<0>*)<sym> = t1023;

    // 0x140b31409: and ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1024;

    // 0x140b31416: and ecx, 1
    *(bytes<0>*)<sym> = t1025;

    // 0x140b3143c: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1026;
    *(uint8_t*)0x7fff001fef2e = t1027;
    *(uint8_t*)0x7fff001fef2d = t1028;
    *(uint8_t*)0x7fff001fef2c = t1029;
    *(uint8_t*)0x7fff001fef2b = t1030;
    *(uint8_t*)0x7fff001fef2a = t1031;
    *(uint8_t*)0x7fff001fef29 = t1032;
    *(uint64_t*)0x7fff001fef28 = v10708;

    // 0x140b3145c: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1033;
    *(uint8_t*)0x7fff001fef46 = t1034;
    *(uint8_t*)0x7fff001fef45 = t1035;
    *(uint8_t*)0x7fff001fef44 = t1036;
    *(uint8_t*)0x7fff001fef43 = t1037;
    *(uint8_t*)0x7fff001fef42 = t1038;
    *(uint8_t*)0x7fff001fef41 = t1039;
    *(uint64_t*)0x7fff001fef40 = v10743;

    // 0x140b31472: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1040;
    *(uint8_t*)0x7fff001fef9e = t1041;
    *(uint8_t*)0x7fff001fef9d = t1042;
    *(uint8_t*)0x7fff001fef9c = t1043;
    *(uint8_t*)0x7fff001fef9b = t1044;
    *(uint8_t*)0x7fff001fef9a = t1045;
    *(uint8_t*)0x7fff001fef99 = t1046;
    *(uint64_t*)0x7fff001fef98 = v10776;

    // 0x140b31492: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1047;
    *(uint8_t*)0x7fff001fefb6 = t1048;
    *(uint8_t*)0x7fff001fefb5 = t1049;
    *(uint8_t*)0x7fff001fefb4 = t1050;
    *(uint8_t*)0x7fff001fefb3 = t1051;
    *(uint8_t*)0x7fff001fefb2 = t1052;
    *(uint8_t*)0x7fff001fefb1 = t1053;
    *(uint64_t*)0x7fff001fefb0 = v10811;

    // 0x140b314e1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1054;
    *(uint8_t*)0x7fff001fefde = t1055;
    *(uint8_t*)0x7fff001fefdd = t1056;
    *(uint8_t*)0x7fff001fefdc = t1057;
    *(uint8_t*)0x7fff001fefdb = t1058;
    *(uint8_t*)0x7fff001fefda = t1059;
    *(uint8_t*)0x7fff001fefd9 = t1060;
    *(uint64_t*)0x7fff001fefd8 = v10888;

    // 0x140b314f6: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1061;
    *(uint8_t*)0x7fff001fefe6 = t1062;
    *(uint8_t*)0x7fff001fefe5 = t1063;
    *(uint8_t*)0x7fff001fefe4 = t1064;
    *(uint8_t*)0x7fff001fefe3 = t1065;
    *(uint8_t*)0x7fff001fefe2 = t1066;
    *(uint8_t*)0x7fff001fefe1 = t1067;
    *(uint64_t*)0x7fff001fefe0 = v10909;

    // 0x1403d32ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403d32f3;

    // 0x1403d32fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403d32ff;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1068;
    *(uint8_t*)0x7fff001feff6 = t1069;
    *(uint8_t*)0x7fff001feff5 = t1070;
    *(uint8_t*)0x7fff001feff4 = t1071;
    *(uint8_t*)0x7fff001feff3 = t1072;
    *(uint8_t*)0x7fff001feff2 = t1073;
    *(uint8_t*)0x7fff001feff1 = t1074;
    *(uint64_t*)0x7fff001feff0 = v11157;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1075;
    *(uint8_t*)0x7fff001fefee = t1076;
    *(uint8_t*)0x7fff001fefed = t1077;
    *(uint8_t*)0x7fff001fefec = t1078;
    *(uint8_t*)0x7fff001fefeb = t1079;
    *(uint8_t*)0x7fff001fefea = t1080;
    *(uint8_t*)0x7fff001fefe9 = t1081;
    *(uint64_t*)0x7fff001fefe8 = v11165;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1082;
    *(uint8_t*)0x7fff001fefe6 = t1083;
    *(uint8_t*)0x7fff001fefe5 = t1084;
    *(uint8_t*)0x7fff001fefe4 = t1085;
    *(uint8_t*)0x7fff001fefe3 = t1086;
    *(uint8_t*)0x7fff001fefe2 = t1087;
    *(uint8_t*)0x7fff001fefe1 = t1088;
    *(uint64_t*)0x7fff001fefe0 = v11197;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1089;
    *(uint8_t*)0x7fff001fefde = t1090;
    *(uint8_t*)0x7fff001fefdd = t1091;
    *(uint8_t*)0x7fff001fefdc = t1092;
    *(uint8_t*)0x7fff001fefdb = t1093;
    *(uint8_t*)0x7fff001fefda = t1094;
    *(uint8_t*)0x7fff001fefd9 = t1095;
    *(uint64_t*)0x7fff001fefd8 = v11195;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;
```
