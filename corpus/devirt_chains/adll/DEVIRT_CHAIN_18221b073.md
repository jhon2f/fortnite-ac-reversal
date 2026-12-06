# Devirtualized pseudocode — chain adll_18221b073

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221b073` |
| seed | `0xf7100a87b156098d` |
| insns_emulated | `1255` |
| expected_insns | `1194` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18221ad2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 1561 |
| stmts after lifting | 2650 |
| constant-only writes before fold | 1259 |
| constant-only writes after fold  | 1259 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 893 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3007 ^ v3005)
    t2 = (v3009 * v3005)
    t3 = (v3020 >> 0x3c)
    t4 = (v3029 >> 0x20)
    t5 = (v3031 >> (zext<64>(extract<7:0>(v3022)) & 0x3f))
    t6 = (v3047 ^ v3045)
    t7 = (v3049 * v3045)
    t8 = (v3060 >> 0x3c)
    t9 = (v3069 >> 0x20)
   t10 = (v3071 >> (zext<64>(extract<7:0>(v3062)) & 0x3f))
   t11 = (v3038 ^ v3016)
   t12 = (v3085 * v3005)
   t13 = (v3078 ^ v3056)
   t14 = (v3096 * v3045)
   t15 = (v3103 ^ v3092)
   t16 = (v3114 + v3107)
   t17 = (v3126 ^ v3124)
   t18 = (v3128 * v3124)
   t19 = (v3139 >> 0x3c)
   t20 = (v3148 >> 0x20)
   t21 = (v3150 >> (zext<64>(extract<7:0>(v3141)) & 0x3f))
   t22 = (v3157 ^ v3135)
   t23 = (v3164 * v3124)
   t24 = (v3171 ^ v3092)
   t25 = (v3182 ^ v3175)
   t26 = (v3193 ^ v3191)
   t27 = (v3206 * v3191)
   t28 = (v3217 >> 0x3c)
   t29 = (v3226 >> 0x20)
   t30 = (v3228 >> (zext<64>(extract<7:0>(v3219)) & 0x3f))
   t31 = (v3235 ^ v3213)
   t32 = (v3242 * v3191)
   t33 = (v3249 ^ v3092)
   t34 = (v3260 ^ v3253)
   t35 = (v3262 | v3184)
   t36 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t37 = (v3287 ^ v3285)
   t38 = (v3289 * v3285)
   t39 = (v3300 >> 0x3c)
   t40 = (v3309 >> 0x20)
   t41 = (v3311 >> (zext<64>(extract<7:0>(v3302)) & 0x3f))
   t42 = (v3318 ^ v3296)
   t43 = (v3325 * v3285)
   t44 = (v3332 ^ v3092)
   t45 = concat(0x0, ((v3358 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3364)
   t47 = (v3365 * v3116)
   t48 = (v3583 - v3372)
   t49 = (v3593 + v3372)
   t50 = (v3789 - v3781)
   t51 = (v3799 + v3791)
   t52 = (v4029 - v3833)
   t53 = (v4228 - v3833)
   t54 = (v4277 + v4256)
   t55 = concat(extract<63:8>(v3833), 0x0)
   t56 = (v4322 ^ v4320)
   t57 = (v4324 * v4320)
   t58 = (v4335 >> 0x3c)
   t59 = (v4344 >> 0x20)
   t60 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t61 = (v4353 ^ v4331)
   t62 = (v4414 * v4320)
   t63 = (v4427 ^ v4425)
   t64 = (v4429 * v4425)
   t65 = (v4440 >> 0x3c)
   t66 = (v4449 >> 0x20)
   t67 = (v4451 >> (zext<64>(extract<7:0>(v4442)) & 0x3f))
   t68 = (v4458 ^ v4436)
   t69 = (v4465 * v4425)
   t70 = (v4421 ^ v4472)
   t71 = (v4485 ^ v4483)
   t72 = (v4487 * v4483)
   t73 = (v4498 >> 0x3c)
   t74 = (v4507 >> 0x20)
   t75 = (v4509 >> (zext<64>(extract<7:0>(v4500)) & 0x3f))
   t76 = (v4523 ^ v4476)
   t77 = (v4516 ^ v4494)
   t78 = (v4532 * v4483)
   t79 = (v4539 ^ v4472)
   t80 = (v4550 ^ v4543)
   t81 = (v4578 - v4570)
   t82 = (v4552 | v4525)
   t83 = concat(extract<63:8>(v4605), ((v4610 == 1) ? 0x1 : 0x0))
   t84 = (v4616 ^ v4614)
   t85 = (v4618 * v4614)
   t86 = (v4629 >> 0x3c)
   t87 = (v4638 >> 0x20)
   t88 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t89 = (v4647 ^ v4625)
   t90 = (v4671 * v4614)
   t91 = concat(extract<63:8>(v4605), 0x0)
   t92 = (v4678 ^ v4472)
   t93 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t94 = (v4726 ^ v4724)
   t95 = (v4728 * v4724)
   t96 = (v4739 >> 0x3c)
   t97 = (v4748 >> 0x20)
   t98 = (v4750 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
   t99 = (v4757 ^ v4735)
  t100 = (v4764 * v4724)
  t101 = (v4771 ^ v4472)
  t102 = (v4782 - v3833)
  t103 = (v4816 + v4808)
  t104 = (v4570 + v4360)
  t105 = (v4842 + v4834)
  t106 = (v4923 + v4915)
  t107 = (v4957 - v4318)
  t108 = (v5003 + v4318)
  t109 = (v4318 - v5026)
  t110 = (v5036 + v5026)
  t111 = zext<?>(v5059)
  t112 = (v5026 - v5060)
  t113 = (v5070 + v5060)
  t114 = -(v5060)
  t115 = (v5103 + v5060)
  t116 = (v5358 + v4856)
  t117 = zext<?>(v5442)
  t118 = zext<?>(v5503)
  t119 = zext<?>(v5594)
  t120 = zext<?>(v5655)
  t121 = zext<?>(v5776)
  t122 = zext<?>(v5987)
  t123 = zext<?>(v6018)
  t124 = zext<?>(v6079)
  t125 = zext<?>(v6110)
  t126 = zext<?>(v6171)
  t127 = (v6224 + v6222)
  t128 = (v6245 + v6222)
  t129 = (v6226 + 0x17fffbd3d)
  t130 = (v6274 + v6266)
  t131 = (v6325 ^ v6312)
  t132 = concat(0x0, (((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0))
  t133 = (v6363 - v6327)
  t134 = (v6373 + v6365)
  t135 = (v6375 * v6351)
  t136 = (v6327 + v6308)
  t137 = (v6387 + v6383)
  t138 = (v6403 ^ v6312)
  t139 = (v6412 + v6405)
  t140 = (v6433 ^ v6312)
  t141 = (v6355 - v6435)
  t142 = (v6450 + v6442)
  t143 = (v6452 * v6351)
  t144 = (v6435 + v6308)
  t145 = (v6464 + v6460)
  t146 = (v6491 ^ v6312)
  t147 = (v6500 + v6493)
  t148 = (v6523 ^ v6521)
  t149 = (v6525 * v6521)
  t150 = (v6536 >> 0x3c)
  t151 = (v6545 >> 0x20)
  t152 = (v6547 >> (zext<64>(extract<7:0>(v6538)) & 0x3f))
  t153 = (v6563 ^ v6561)
  t154 = (v6565 * v6561)
  t155 = (v6576 >> 0x3c)
  t156 = (v6585 >> 0x20)
  t157 = (v6587 >> (zext<64>(extract<7:0>(v6578)) & 0x3f))
  t158 = (v6554 ^ v6532)
  t159 = (v6601 * v6521)
  t160 = (v6594 ^ v6572)
  t161 = (v6612 * v6561)
  t162 = (v6619 ^ v6608)
  t163 = (v6630 + v6623)
  t164 = (v6642 ^ v6640)
  t165 = (v6644 * v6640)
  t166 = (v6655 >> 0x3c)
  t167 = (v6664 >> 0x20)
  t168 = (v6666 >> (zext<64>(extract<7:0>(v6657)) & 0x3f))
  t169 = (v6673 ^ v6651)
  t170 = (v6680 * v6640)
  t171 = (v6687 ^ v6608)
  t172 = (v6698 ^ v6691)
  t173 = (v6709 ^ v6707)
  t174 = (v6722 * v6707)
  t175 = (v6733 >> 0x3c)
  t176 = (v6742 >> 0x20)
  t177 = (v6744 >> (zext<64>(extract<7:0>(v6735)) & 0x3f))
  t178 = (v6751 ^ v6729)
  t179 = (v6758 * v6707)
  t180 = (v6765 ^ v6608)
  t181 = (v6776 ^ v6769)
  t182 = (v6778 | v6700)
  t183 = concat(0x0, ((v6797 == 1) ? 0x1 : 0x0))
  t184 = (v6803 ^ v6801)
  t185 = (v6805 * v6801)
  t186 = (v6816 >> 0x3c)
  t187 = (v6825 >> 0x20)
  t188 = (v6827 >> (zext<64>(extract<7:0>(v6818)) & 0x3f))
  t189 = (v6834 ^ v6812)
  t190 = (v6841 * v6801)
  t191 = (v6848 ^ v6608)
  t192 = concat(0x0, ((v6874 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6880)
  t194 = (v6881 * v6632)
  t195 = (v6894 ^ v6892)
  t196 = (v6896 * v6892)
  t197 = (v6907 >> 0x3c)
  t198 = (v6916 >> 0x20)
  t199 = (v6918 >> (zext<64>(extract<7:0>(v6909)) & 0x3f))
  t200 = (v6934 ^ v6932)
  t201 = (v6936 * v6932)
  t202 = (v6947 >> 0x3c)
  t203 = (v6956 >> 0x20)
  t204 = (v6958 >> (zext<64>(extract<7:0>(v6949)) & 0x3f))
  t205 = (v6925 ^ v6903)
  t206 = (v6972 * v6892)
  t207 = (v6965 ^ v6943)
  t208 = (v6983 * v6932)
  t209 = (v6979 ^ v6990)
  t210 = (v7001 ^ v6994)
  t211 = (v7012 ^ v7010)
  t212 = (v7014 * v7010)
  t213 = (v7025 >> 0x3c)
  t214 = (v7034 >> 0x20)
  t215 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
  t216 = (v7043 ^ v7021)
  t217 = (v7050 * v7010)
  t218 = (v7057 ^ v6990)
  t219 = (v7068 ^ v7061)
  t220 = zext<?>(v7079)
  t221 = zext<?>(v7082)
  t222 = (v7101 - v6888)
  t223 = (v7103 * v7083)
  t224 = (v7070 | v7003)
  t225 = concat(extract<63:8>(v6312), ((v7120 == 1) ? 0x1 : 0x0))
  t226 = (v7126 ^ v7124)
  t227 = (v7128 * v7124)
  t228 = (v7139 >> 0x3c)
  t229 = (v7148 >> 0x20)
  t230 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
  t231 = (v7157 ^ v7135)
  t232 = (v7164 * v7124)
  t233 = concat(0x0, ((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0)))
  t234 = (v7171 ^ v6990)
  t235 = concat(0x0, ((v7204 == 1) ? 0x1 : 0x0))
  t236 = (v7212 ^ v7210)
  t237 = (v7214 * v7210)
  t238 = (v7225 >> 0x3c)
  t239 = (v7234 >> 0x20)
  t240 = (v7236 >> (zext<64>(extract<7:0>(v7227)) & 0x3f))
  t241 = zext<?>(v7251)
  t242 = zext<?>(v7254)
  t243 = (v7243 ^ v7221)
  t244 = (v7273 * v7210)
  t245 = (v7280 ^ v6990)
  t246 = (v7111 + v6888)
  t247 = (v7310 - v7302)
  t248 = (v7320 + v7312)
  t249 = (v7322 * v7255)
  t250 = concat(0x39ae0543165c3b, (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0))
  t251 = (v7330 + v7302)
  t252 = (v7358 ^ v7356)
  t253 = (v7360 * v7356)
  t254 = (v7371 >> 0x3c)
  t255 = (v7380 >> 0x20)
  t256 = (v7382 >> (zext<64>(extract<7:0>(v7373)) & 0x3f))
  t257 = (v7398 ^ v7396)
  t258 = (v7400 * v7396)
  t259 = (v7411 >> 0x3c)
  t260 = (v7420 >> 0x20)
  t261 = (v7422 >> (zext<64>(extract<7:0>(v7413)) & 0x3f))
  t262 = (v7389 ^ v7367)
  t263 = (v7436 * v7356)
  t264 = (v7429 ^ v7407)
  t265 = (v7447 * v7396)
  t266 = (v7443 ^ v7454)
  t267 = (v7465 ^ v7458)
  t268 = (v7476 ^ v7474)
  t269 = (v7478 * v7474)
  t270 = (v7489 >> 0x3c)
  t271 = (v7498 >> 0x20)
  t272 = (v7500 >> (zext<64>(extract<7:0>(v7491)) & 0x3f))
  t273 = (v7507 ^ v7485)
  t274 = (v7514 * v7474)
  t275 = (v7521 ^ v7454)
  t276 = (v7532 ^ v7525)
  t277 = zext<?>(v7541)
  t278 = concat(extract<63:8>(v7542), (extract<7:0>(v7077) & (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0)))
  t279 = (v7551 - v7354)
  t280 = zext<?>(v7562)
  t281 = (v7553 * v7563)
  t282 = (v7534 | v7467)
  t283 = concat(extract<63:8>(v7542), ((v7587 == 1) ? 0x1 : 0x0))
  t284 = (v7604 ^ v7591)
  t285 = (v7606 * v7591)
  t286 = (v7617 >> 0x3c)
  t287 = (v7626 >> 0x20)
  t288 = (v7628 >> (zext<64>(extract<7:0>(v7619)) & 0x3f))
  t289 = (v7635 ^ v7613)
  t290 = (v7642 * v7591)
  t291 = concat(extract<63:8>(v7542), (((v7587 == 1) ? 0x1 : 0x0) & (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0)))
  t292 = (v7649 ^ v7454)
  t293 = concat(0x0, ((v7675 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7682)
  t295 = zext<?>(v7685)
  t296 = (v6876 ^ v7706)
  t297 = (v7708 * v7706)
  t298 = (v7719 >> 0x3c)
  t299 = (v7728 >> 0x20)
  t300 = (v7730 >> (zext<64>(extract<7:0>(v7721)) & 0x3f))
  t301 = (v7737 ^ v7715)
  t302 = (v7744 * v7706)
  t303 = (v7751 ^ v7454)
  t304 = (v7755 - v7354)
  t305 = (v7762 - v7580)
  t306 = (v7804 + v7783)
  t307 = (v7806 * v7693)
  t308 = concat(extract<63:8>(v7354), (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0))
  t309 = (v7849 ^ v7847)
  t310 = (v7851 * v7847)
  t311 = (v7862 >> 0x3c)
  t312 = (v7871 >> 0x20)
  t313 = (v7873 >> (zext<64>(extract<7:0>(v7864)) & 0x3f))
  t314 = (v7880 ^ v7858)
  t315 = (v7941 * v7847)
  t316 = (v7954 ^ v7952)
  t317 = (v7956 * v7952)
  t318 = (v7967 >> 0x3c)
  t319 = (v7976 >> 0x20)
  t320 = (v7978 >> (zext<64>(extract<7:0>(v7969)) & 0x3f))
  t321 = (v7985 ^ v7963)
  t322 = (v7992 * v7952)
  t323 = (v7948 ^ v7999)
  t324 = (v8012 ^ v8010)
  t325 = (v8014 * v8010)
  t326 = (v8025 >> 0x3c)
  t327 = (v8034 >> 0x20)
  t328 = (v8036 >> (zext<64>(extract<7:0>(v8027)) & 0x3f))
  t329 = (v8050 ^ v8003)
  t330 = (v8043 ^ v8021)
  t331 = (v8059 * v8010)
  t332 = (v8066 ^ v7999)
  t333 = (v8077 ^ v8070)
  t334 = zext<?>(v8086)
  t335 = concat(extract<63:8>(v8087), (extract<7:0>(v7828) & (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0)))
  t336 = (v7791 + v7814)
  t337 = (v8096 + v7770)
  t338 = (v8106 - v8098)
  t339 = zext<?>(v8117)
  t340 = (v8108 * v8118)
  t341 = (v8079 | v8052)
  t342 = concat(extract<63:8>(v8135), ((v8140 == 1) ? 0x1 : 0x0))
  t343 = (v8146 ^ v8144)
  t344 = (v8148 * v8144)
  t345 = (v8159 >> 0x3c)
  t346 = (v8168 >> 0x20)
  t347 = (v8170 >> (zext<64>(extract<7:0>(v8161)) & 0x3f))
  t348 = (v8177 ^ v8155)
  t349 = (v8201 * v8144)
  t350 = concat(extract<63:8>(v8135), (((v8140 == 1) ? 0x1 : 0x0) & (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0)))
  t351 = (v8208 ^ v7999)
  t352 = concat(0x0, ((v8241 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v8246)
  t354 = zext<?>(v8249)
  t355 = (v8259 ^ v8257)
  t356 = (v8261 * v8257)
  t357 = (v8272 >> 0x3c)
  t358 = (v8281 >> 0x20)
  t359 = (v8283 >> (zext<64>(extract<7:0>(v8274)) & 0x3f))
  t360 = (v8290 ^ v8268)
  t361 = (v8297 * v8257)
  t362 = (v8304 ^ v7999)
  t363 = (v8315 - v7354)
  t364 = (v8317 - v7580)
  t365 = (v8325 - v7814)
  t366 = (v8333 - v8131)
  t367 = (v8349 + v8341)
  t368 = (v8098 + v7887)
  t369 = (v8359 + v8131)
  t370 = (v8375 + v8367)
  t371 = (v8351 * v8250)
  t372 = (v8377 + v8385)
  t373 = (v8408 + v7284)
  t374 = (v8410 * v8418)
  t375 = (v8424 - v8420)
  t376 = (v8426 * v8434)
  t377 = (v8308 - v8420)
  t378 = (v8440 - v8436)
  t379 = (v8456 + v8448)
  t380 = (v8458 * v8250)
  t381 = (v8250 | v8434)
  t382 = (v8490 - v7845)
  t383 = (v8502 | v8504)
  t384 = (v8506 | v8513)
  t385 = (v8515 | v8470)
  t386 = (v8522 | v8418)
  t387 = (v8492 * v8529)
  t388 = (v8536 + v7845)
  t389 = (v7845 - v8559)
  t390 = (v8561 * v8529)
  t391 = (v8569 + v8559)
  t392 = zext<?>(v8592)
  t393 = (v8559 - v8593)
  t394 = (v8595 * v8529)
  t395 = (v8603 + v8593)
  t396 = (v8626 - v8593)
  t397 = (v8628 * v8529)
  t398 = (v8636 + v8593)
  t399 = (v8659 ^ v8661)
  t400 = (v8670 ^ v8661)
  t401 = (v8672 - v8663)
  t402 = (v8687 + v8679)
  t403 = (v8697 + v8663)
  t404 = (v8689 * v8470)
  t405 = (v8699 + v8707)
  t406 = (v8732 + v8730)
  t407 = (v8734 + v8420)
  t408 = (v8742 + v8436)
  t409 = (v8760 + v8758)
  t410 = (v8762 + v8466)
  t411 = (v8789 | v8500)
  t412 = (v8798 | v8504)
  t413 = (v8807 * v8791)
  t414 = (v8815 * v8791)
  t415 = (v8827 + v8823)
  t416 = (v8829 * v8800)
  t417 = (v8823 - v8837)
  t418 = (v8851 + v8849)
  t419 = (v8853 * v8470)
  t420 = (v8809 + v8730)
  t421 = (v8865 + v8837)
  t422 = (v8873 + v8861)
  t423 = (v8889 + v8881)
  t424 = (v8891 + v8389)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2055)
  t433 = extract<55:48>(v2055)
  t434 = extract<47:40>(v2055)
  t435 = extract<39:32>(v2055)
  t436 = extract<31:24>(v2055)
  t437 = extract<23:16>(v2055)
  t438 = extract<15:8>(v2055)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2050)
  t461 = extract<55:48>(v2050)
  t462 = extract<47:40>(v2050)
  t463 = extract<39:32>(v2050)
  t464 = extract<31:24>(v2050)
  t465 = extract<23:16>(v2050)
  t466 = extract<15:8>(v2050)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2048)
  t489 = extract<55:48>(v2048)
  t490 = extract<47:40>(v2048)
  t491 = extract<39:32>(v2048)
  t492 = extract<31:24>(v2048)
  t493 = extract<23:16>(v2048)
  t494 = extract<15:8>(v2048)
  t495 = extract<63:56>(v2051)
  t496 = extract<55:48>(v2051)
  t497 = extract<47:40>(v2051)
  t498 = extract<39:32>(v2051)
  t499 = extract<31:24>(v2051)
  t500 = extract<23:16>(v2051)
  t501 = extract<15:8>(v2051)
  t502 = extract<63:56>(v2794)
  t503 = extract<55:48>(v2794)
  t504 = extract<47:40>(v2794)
  t505 = extract<39:32>(v2794)
  t506 = extract<31:24>(v2794)
  t507 = extract<23:16>(v2794)
  t508 = extract<15:8>(v2794)
  t509 = (v3336 - v3343)
  t510 = (extract<31:0>(v3362) & extract<31:0>(v3283))
  t511 = extract<63:56>(v3833)
  t512 = extract<55:48>(v3833)
  t513 = extract<47:40>(v3833)
  t514 = extract<39:32>(v3833)
  t515 = extract<31:24>(v3833)
  t516 = extract<23:16>(v3833)
  t517 = extract<15:8>(v3833)
  t518 = extract<63:56>(v4373)
  t519 = extract<55:48>(v4373)
  t520 = extract<47:40>(v4373)
  t521 = extract<39:32>(v4373)
  t522 = extract<31:24>(v4373)
  t523 = extract<23:16>(v4373)
  t524 = extract<15:8>(v4373)
  t525 = (v4689 - v4696)
  t526 = extract<63:56>(v4856)
  t527 = extract<55:48>(v4856)
  t528 = extract<47:40>(v4856)
  t529 = extract<39:32>(v4856)
  t530 = extract<31:24>(v4856)
  t531 = extract<23:16>(v4856)
  t532 = extract<15:8>(v4856)
  t533 = extract<63:56>(v5007)
  t534 = extract<55:48>(v5007)
  t535 = extract<47:40>(v5007)
  t536 = extract<39:32>(v5007)
  t537 = extract<31:24>(v5007)
  t538 = extract<23:16>(v5007)
  t539 = extract<15:8>(v5007)
  t540 = extract<63:56>(v5040)
  t541 = extract<55:48>(v5040)
  t542 = extract<47:40>(v5040)
  t543 = extract<39:32>(v5040)
  t544 = extract<31:24>(v5040)
  t545 = extract<23:16>(v5040)
  t546 = extract<15:8>(v5040)
  t547 = extract<31:0>(v4955)
  t548 = extract<63:56>(v5074)
  t549 = extract<55:48>(v5074)
  t550 = extract<47:40>(v5074)
  t551 = extract<39:32>(v5074)
  t552 = extract<31:24>(v5074)
  t553 = extract<23:16>(v5074)
  t554 = extract<15:8>(v5074)
  t555 = extract<63:56>(v5107)
  t556 = extract<55:48>(v5107)
  t557 = extract<47:40>(v5107)
  t558 = extract<39:32>(v5107)
  t559 = extract<31:24>(v5107)
  t560 = extract<23:16>(v5107)
  t561 = extract<15:8>(v5107)
  t562 = concat(v5116, v5117, v5118, v5119, v5120, v5121, v5122, v5123, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t563 = concat(v5083, v5084, v5085, v5086, v5087, v5088, v5089, v5090, v2520, v2521, v2522, v2523, v2524, v2525, v2526, v2527)
  t564 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t565 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v2402, v2403, v2404, v2405, v2406, v2407, v2408, v2409)
  t566 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t567 = concat(v5049, v5050, v5051, v5052, v5053, v5054, v5055, v5056, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t568 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t569 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v5016, v5017, v5018, v5019, v5020, v5021, v5022, v5023)
  t570 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t571 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4945, v4946, v4947, v4948, v4949, v4950, v4951, v4952)
  t572 = extract<63:56>(v6226)
  t573 = extract<55:48>(v6226)
  t574 = extract<47:40>(v6226)
  t575 = extract<39:32>(v6226)
  t576 = extract<31:24>(v6226)
  t577 = extract<23:16>(v6226)
  t578 = extract<15:8>(v6226)
  t579 = extract<63:56>(v6247)
  t580 = extract<55:48>(v6247)
  t581 = extract<47:40>(v6247)
  t582 = extract<39:32>(v6247)
  t583 = extract<31:24>(v6247)
  t584 = extract<23:16>(v6247)
  t585 = extract<15:8>(v6247)
  t586 = extract<63:56>(v5382)
  t587 = extract<55:48>(v5382)
  t588 = extract<47:40>(v5382)
  t589 = extract<39:32>(v5382)
  t590 = extract<31:24>(v5382)
  t591 = extract<23:16>(v5382)
  t592 = extract<15:8>(v5382)
  t593 = (v6312 - v6334)
  t594 = extract<63:56>(v6414)
  t595 = extract<55:48>(v6414)
  t596 = extract<47:40>(v6414)
  t597 = extract<39:32>(v6414)
  t598 = extract<31:24>(v6414)
  t599 = extract<23:16>(v6414)
  t600 = extract<15:8>(v6414)
  t601 = extract<63:56>(v6472)
  t602 = extract<55:48>(v6472)
  t603 = extract<47:40>(v6472)
  t604 = extract<39:32>(v6472)
  t605 = extract<31:24>(v6472)
  t606 = extract<23:16>(v6472)
  t607 = extract<15:8>(v6472)
  t608 = extract<63:56>(v6502)
  t609 = extract<55:48>(v6502)
  t610 = extract<47:40>(v6502)
  t611 = extract<39:32>(v6502)
  t612 = extract<31:24>(v6502)
  t613 = extract<23:16>(v6502)
  t614 = extract<15:8>(v6502)
  t615 = extract<63:56>(v6310)
  t616 = extract<55:48>(v6310)
  t617 = extract<47:40>(v6310)
  t618 = extract<39:32>(v6310)
  t619 = extract<31:24>(v6310)
  t620 = extract<23:16>(v6310)
  t621 = extract<15:8>(v6310)
  t622 = (v6852 - v6859)
  t623 = (extract<31:0>(v6878) & extract<31:0>(v6799))
  t624 = extract<31:0>(v7077)
  t625 = (v7079 & extract<31:0>(v6351))
  t626 = extract<63:56>(v7083)
  t627 = extract<55:48>(v7083)
  t628 = extract<47:40>(v7083)
  t629 = extract<39:32>(v7083)
  t630 = extract<31:24>(v7082)
  t631 = extract<23:16>(v7082)
  t632 = extract<15:8>(v7082)
  t633 = (v7182 - v7189)
  t634 = ((((~(v6345) & ~(v6349)) == 1) ? 0x1 : 0x0) & ((v7120 == 1) ? 0x1 : 0x0))
  t635 = zext<?>(v7250)
  t636 = (extract<31:0>(v7208) & v7251)
  t637 = extract<63:56>(v7255)
  t638 = extract<55:48>(v7255)
  t639 = extract<47:40>(v7255)
  t640 = extract<39:32>(v7255)
  t641 = extract<31:24>(v7254)
  t642 = extract<23:16>(v7254)
  t643 = extract<15:8>(v7254)
  t644 = extract<63:56>(v7284)
  t645 = extract<55:48>(v7284)
  t646 = extract<47:40>(v7284)
  t647 = extract<39:32>(v7284)
  t648 = extract<31:24>(v7284)
  t649 = extract<23:16>(v7284)
  t650 = extract<15:8>(v7284)
  t651 = (v7077 - v7334)
  t652 = (extract<7:0>(v7077) & (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0))
  t653 = zext<?>(v7561)
  t654 = extract<63:56>(v7563)
  t655 = extract<55:48>(v7563)
  t656 = extract<47:40>(v7563)
  t657 = extract<39:32>(v7563)
  t658 = extract<31:24>(v7562)
  t659 = extract<23:16>(v7562)
  t660 = extract<15:8>(v7562)
  t661 = extract<63:56>(v6876)
  t662 = extract<55:48>(v6876)
  t663 = extract<47:40>(v6876)
  t664 = extract<39:32>(v6876)
  t665 = extract<31:24>(v6876)
  t666 = extract<23:16>(v6876)
  t667 = extract<15:8>(v6876)
  t668 = (v7660 - v7667)
  t669 = (((v7587 == 1) ? 0x1 : 0x0) & (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0))
  t670 = zext<?>(v7681)
  t671 = (extract<31:0>(v7679) & v7682)
  t672 = extract<63:56>(v7686)
  t673 = extract<55:48>(v7686)
  t674 = extract<47:40>(v7686)
  t675 = extract<39:32>(v7686)
  t676 = extract<31:24>(v7685)
  t677 = extract<23:16>(v7685)
  t678 = extract<15:8>(v7685)
  t679 = extract<63:56>(v7354)
  t680 = extract<55:48>(v7354)
  t681 = extract<47:40>(v7354)
  t682 = extract<39:32>(v7354)
  t683 = extract<31:24>(v7354)
  t684 = extract<23:16>(v7354)
  t685 = extract<15:8>(v7354)
  t686 = extract<63:56>(v7580)
  t687 = extract<55:48>(v7580)
  t688 = extract<47:40>(v7580)
  t689 = extract<39:32>(v7580)
  t690 = extract<31:24>(v7580)
  t691 = extract<23:16>(v7580)
  t692 = extract<15:8>(v7580)
  t693 = (v7077 - v7818)
  t694 = extract<63:56>(v7077)
  t695 = extract<55:48>(v7077)
  t696 = extract<47:40>(v7077)
  t697 = extract<39:32>(v7077)
  t698 = extract<31:24>(v7077)
  t699 = extract<23:16>(v7077)
  t700 = extract<15:8>(v7077)
  t701 = extract<63:56>(v7887)
  t702 = extract<55:48>(v7887)
  t703 = extract<47:40>(v7887)
  t704 = extract<39:32>(v7887)
  t705 = extract<31:24>(v7887)
  t706 = extract<23:16>(v7887)
  t707 = extract<15:8>(v7887)
  t708 = extract<63:56>(v7900)
  t709 = extract<55:48>(v7900)
  t710 = extract<47:40>(v7900)
  t711 = extract<39:32>(v7900)
  t712 = extract<31:24>(v7900)
  t713 = extract<23:16>(v7900)
  t714 = extract<15:8>(v7900)
  t715 = extract<63:56>(v7928)
  t716 = extract<55:48>(v7928)
  t717 = extract<47:40>(v7928)
  t718 = extract<39:32>(v7928)
  t719 = extract<31:24>(v7928)
  t720 = extract<23:16>(v7928)
  t721 = extract<15:8>(v7928)
  t722 = extract<31:0>(v7828)
  t723 = (extract<7:0>(v7828) & (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0))
  t724 = zext<?>(v8116)
  t725 = extract<63:56>(v8118)
  t726 = extract<55:48>(v8118)
  t727 = extract<47:40>(v8118)
  t728 = extract<39:32>(v8118)
  t729 = extract<31:24>(v8117)
  t730 = extract<23:16>(v8117)
  t731 = extract<15:8>(v8117)
  t732 = extract<63:56>(v8188)
  t733 = extract<55:48>(v8188)
  t734 = extract<47:40>(v8188)
  t735 = extract<39:32>(v8188)
  t736 = extract<31:24>(v8188)
  t737 = extract<23:16>(v8188)
  t738 = extract<15:8>(v8188)
  t739 = (v8219 - v8226)
  t740 = (((v8140 == 1) ? 0x1 : 0x0) & (((~(v7822) & ~(v7826)) == 1) ? 0x1 : 0x0))
  t741 = zext<?>(v8245)
  t742 = (extract<31:0>(v8243) & v8246)
  t743 = extract<63:56>(v8389)
  t744 = extract<55:48>(v8389)
  t745 = extract<47:40>(v8389)
  t746 = extract<39:32>(v8389)
  t747 = extract<31:24>(v8389)
  t748 = extract<23:16>(v8389)
  t749 = extract<15:8>(v8389)
  t750 = extract<63:56>(v8540)
  t751 = extract<55:48>(v8540)
  t752 = extract<47:40>(v8540)
  t753 = extract<39:32>(v8540)
  t754 = extract<31:24>(v8540)
  t755 = extract<23:16>(v8540)
  t756 = extract<15:8>(v8540)
  t757 = extract<63:56>(v8573)
  t758 = extract<55:48>(v8573)
  t759 = extract<47:40>(v8573)
  t760 = extract<39:32>(v8573)
  t761 = extract<31:24>(v8573)
  t762 = extract<23:16>(v8573)
  t763 = extract<15:8>(v8573)
  t764 = extract<31:0>(v8488)
  t765 = extract<63:56>(v8607)
  t766 = extract<55:48>(v8607)
  t767 = extract<47:40>(v8607)
  t768 = extract<39:32>(v8607)
  t769 = extract<31:24>(v8607)
  t770 = extract<23:16>(v8607)
  t771 = extract<15:8>(v8607)
  t772 = extract<63:56>(v8640)
  t773 = extract<55:48>(v8640)
  t774 = extract<47:40>(v8640)
  t775 = extract<39:32>(v8640)
  t776 = extract<31:24>(v8640)
  t777 = extract<23:16>(v8640)
  t778 = extract<15:8>(v8640)
  t779 = extract<63:56>(v8711)
  t780 = extract<55:48>(v8711)
  t781 = extract<47:40>(v8711)
  t782 = extract<39:32>(v8711)
  t783 = extract<31:24>(v8711)
  t784 = extract<23:16>(v8711)
  t785 = extract<15:8>(v8711)
  t786 = extract<63:56>(v8770)
  t787 = extract<55:48>(v8770)
  t788 = extract<47:40>(v8770)
  t789 = extract<39:32>(v8770)
  t790 = extract<31:24>(v8770)
  t791 = extract<23:16>(v8770)
  t792 = extract<15:8>(v8770)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822aefc3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822c6c73: mov rbp, rsp
    rbp = v2770;

    // 0x1822c6c7d: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x1822c6c85: mov r11, qword ptr [r12 + 0x168]
    r11 = v2051;

    // 0x1822c6c8d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1822c6cc2: mov rsi, rdx
    rsi = v2839;

    // 0x1822c6cd5: imul rdi, rax
    rdi = v2859;

    // 0x1822c6d1a: imul rsi, rax
    rsi = v2936;

    // 0x1822c6d50: mov rdi, r11
    rdi = v2794;

    // 0x1822c6d53: xor rdi, rsi
    rdi = t1;

    // 0x1822c6d56: imul rdi, rsi
    rdi = t2;

    // 0x1822c6d5a: mov rcx, rdi
    rcx = v3016;

    // 0x1822c6d5d: shr rcx, 0x3c
    rcx = t3;

    // 0x1822c6d61: mov rdx, rdi
    rdx = v3016;

    // 0x1822c6d64: shr rdx, 0x20
    rdx = t4;

    // 0x1822c6d68: shr rdx, cl
    rdx = t5;

    // 0x1822c6d75: mov r9, r11
    r9 = v2794;

    // 0x1822c6d78: xor r9, r8
    r9 = t6;

    // 0x1822c6d7b: imul r9, r8
    r9 = t7;

    // 0x1822c6d7f: mov rcx, r9
    rcx = v3056;

    // 0x1822c6d82: shr rcx, 0x3c
    rcx = t8;

    // 0x1822c6d86: mov r10, r9
    r10 = v3056;

    // 0x1822c6d89: shr r10, 0x20
    r10 = t9;

    // 0x1822c6d8d: shr r10, cl
    r10 = t10;

    // 0x1822c6d90: xor rdx, rdi
    rdx = t11;

    // 0x1822c6d93: imul rdx, rsi
    rdx = t12;

    // 0x1822c6d97: xor r10, r9
    r10 = t13;

    // 0x1822c6d9a: imul r10, r8
    r10 = t14;

    // 0x1822c6d9e: xor r10, rdx
    r10 = t15;

    // 0x1822c6dab: add rdi, r10
    rdi = t16;

    // 0x1822c6db8: mov r8, r11
    r8 = v2794;

    // 0x1822c6dbb: xor r8, rsi
    r8 = t17;

    // 0x1822c6dbe: imul r8, rsi
    r8 = t18;

    // 0x1822c6dc2: mov rcx, r8
    rcx = v3135;

    // 0x1822c6dc5: shr rcx, 0x3c
    rcx = t19;

    // 0x1822c6dc9: mov r9, r8
    r9 = v3135;

    // 0x1822c6dcc: shr r9, 0x20
    r9 = t20;

    // 0x1822c6dd0: shr r9, cl
    r9 = t21;

    // 0x1822c6dd3: xor r9, r8
    r9 = t22;

    // 0x1822c6dd6: imul r9, rsi
    r9 = t23;

    // 0x1822c6dda: xor r9, rdx
    r9 = t24;

    // 0x1822c6de7: xor r8, r9
    r8 = t25;

    // 0x1822c6df4: mov r9, r11
    r9 = v2794;

    // 0x1822c6dfe: xor r9, rsi
    r9 = t26;

    // 0x1822c6e01: imul r9, rsi
    r9 = t27;

    // 0x1822c6e05: mov rcx, r9
    rcx = v3213;

    // 0x1822c6e08: shr rcx, 0x3c
    rcx = t28;

    // 0x1822c6e0c: mov r10, r9
    r10 = v3213;

    // 0x1822c6e0f: shr r10, 0x20
    r10 = t29;

    // 0x1822c6e13: shr r10, cl
    r10 = t30;

    // 0x1822c6e16: xor r10, r9
    r10 = t31;

    // 0x1822c6e19: imul r10, rsi
    r10 = t32;

    // 0x1822c6e1d: xor r10, rdx
    r10 = t33;

    // 0x1822c6e2a: xor rcx, r10
    rcx = t34;

    // 0x1822c6e2f: or rcx, r8
    rcx = t35;

    // 0x1822c6e32: sete sil
    rsi = t36;

    // 0x1822c6e40: mov r9, r11
    r9 = v2794;

    // 0x1822c6e43: xor r9, r8
    r9 = t37;

    // 0x1822c6e46: imul r9, r8
    r9 = t38;

    // 0x1822c6e4a: mov rcx, r9
    rcx = v3296;

    // 0x1822c6e4d: shr rcx, 0x3c
    rcx = t39;

    // 0x1822c6e51: mov r10, r9
    r10 = v3296;

    // 0x1822c6e54: shr r10, 0x20
    r10 = t40;

    // 0x1822c6e58: shr r10, cl
    r10 = t41;

    // 0x1822c6e5b: xor r10, r9
    r10 = t42;

    // 0x1822c6e5e: imul r10, r8
    r10 = t43;

    // 0x1822c6e62: xor r10, rdx
    r10 = t44;

    // 0x1822c6e74: mov r14, qword ptr [r12 + 0x188]
    r14 = v2598;

    // 0x1822c6e7c: sete dl
    rdx = t45;

    // 0x1822c6e7f: and edx, esi
    rdx = t46;

    // 0x1822c6e81: imul rdx, rdi
    rdx = t47;

    // 0x1822c6e8f: mov r10, r14
    r10 = v3360;

    // 0x1822c6e92: xor r10, r9
    r10 = v3376;

    // 0x1822c6e99: mov rcx, r10
    rcx = v3387;

    // 0x1822c6ea0: mov rsi, r10
    rsi = v3387;

    // 0x1822c6eb4: mov r11, r14
    r11 = v3360;

    // 0x1822c6eb7: xor r11, r8
    r11 = v3416;

    // 0x1822c6ebe: mov rcx, r11
    rcx = v3427;

    // 0x1822c6ec5: mov rdi, r11
    rdi = v3427;

    // 0x1822c6ef7: mov r8, r14
    r8 = v3360;

    // 0x1822c6efa: xor r8, rsi
    r8 = v3494;

    // 0x1822c6f01: mov rcx, r8
    rcx = v3505;

    // 0x1822c6f08: mov r10, r8
    r10 = v3505;

    // 0x1822c6f29: mov r12, rbx
    r12 = v2796;

    // 0x1822c6f40: sub rsi, rdx
    rsi = t48;

    // 0x1822c6f43: imul rsi, r8
    rsi = v3585;

    // 0x1822c6f57: mov r9, r14
    r9 = v3360;

    // 0x1822c6f5a: xor r9, r8
    r9 = v3606;

    // 0x1822c6f61: mov rcx, r9
    rcx = v3617;

    // 0x1822c6f68: mov r10, r9
    r10 = v3617;

    // 0x1822c6f6f: shr r10, cl
    r10 = v3632;

    // 0x1822c6f92: mov r10, r8
    r10 = v3688;

    // 0x1822c6f9f: mov r9, r14
    r9 = v3360;

    // 0x1822c6fa2: xor r9, r8
    r9 = v3692;

    // 0x1822c6fa9: mov rcx, r9
    rcx = v3703;

    // 0x1822c6fb0: mov r11, r9
    r11 = v3703;

    // 0x1822c6fd2: add rsi, rdx
    rsi = t49;

    // 0x1822c6fd5: mov rax, r11
    rax = v3763;

    // 0x1822c6fd8: sub rax, rsi
    rax = t50;

    // 0x1822c6fe5: add rcx, rax
    rcx = t51;

    // 0x1822c6ffc: add rcx, rsi
    rcx = v3781;

    // 0x1822c6fff: mov r15, rcx
    r15 = v3825;

    // 0x1822c700c: mov r9, r14
    r9 = v3360;

    // 0x1822c700f: xor r9, rdi
    r9 = v3835;

    // 0x1822c7016: mov rcx, r9
    rcx = v3846;

    // 0x1822c701d: mov rsi, r9
    rsi = v3846;

    // 0x1822c7031: mov r11, r14
    r11 = v3360;

    // 0x1822c7034: xor r11, r8
    r11 = v3875;

    // 0x1822c703b: mov rcx, r11
    rcx = v3886;

    // 0x1822c7042: mov rdx, r11
    rdx = v3886;

    // 0x1822c7074: mov r8, r14
    r8 = v3360;

    // 0x1822c7077: xor r8, rsi
    r8 = v3953;

    // 0x1822c707e: mov rcx, r8
    rcx = v3964;

    // 0x1822c7085: mov r9, r8
    r9 = v3964;

    // 0x1822c70b5: sub r8, r15
    r8 = t52;

    // 0x1822c70c3: mov r9, r8
    r9 = v4052;

    // 0x1822c70da: mov rdi, r14
    rdi = v3360;

    // 0x1822c70dd: xor rdi, rsi
    rdi = v4067;

    // 0x1822c70e4: mov rcx, rdi
    rcx = v4089;

    // 0x1822c70eb: mov r8, rdi
    r8 = v4089;

    // 0x1822c711b: mov r8, rcx
    r8 = v4159;

    // 0x1822c712c: xor r14, rax
    r14 = v4179;

    // 0x1822c7133: mov rcx, r14
    rcx = v4188;

    // 0x1822c713a: mov rdi, r14
    rdi = v4188;

    // 0x1822c714e: sub rdi, r15
    rdi = t53;

    // 0x1822c7151: mov r14, r15
    r14 = v3833;

    // 0x1822c7158: sub rdi, r9
    rdi = v4235;

    // 0x1822c715b: mov r11, r9
    r11 = v4056;

    // 0x1822c716c: add r9, rdi
    r9 = t54;

    // 0x1822c7180: mov r10, r12
    r10 = v3561;

    // 0x1822c7187: seta r15b
    r15 = t55;

    // 0x1822c718b: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1822c718f: mov rbx, qword ptr [r12 + 0x68]
    rbx = v2050;

    // 0x1822c719e: mov rsi, rbx
    rsi = v4318;

    // 0x1822c71a1: xor rsi, rax
    rsi = t56;

    // 0x1822c71a4: imul rsi, rax
    rsi = t57;

    // 0x1822c71a8: mov rcx, rsi
    rcx = v4331;

    // 0x1822c71ab: shr rcx, 0x3c
    rcx = t58;

    // 0x1822c71af: mov rdx, rsi
    rdx = v4331;

    // 0x1822c71b2: shr rdx, 0x20
    rdx = t59;

    // 0x1822c71b6: shr rdx, cl
    rdx = t60;

    // 0x1822c71b9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1822c71c1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x1822c71ca: mov rcx, qword ptr [r12 + 0x190]
    rcx = v2652;

    // 0x1822c71e0: mov rdi, qword ptr [rbp - 8]
    rdi = v2898;

    // 0x1822c71e8: xor rdx, rsi
    rdx = t61;

    // 0x1822c71eb: imul rdx, rax
    rdx = t62;

    // 0x1822c71f9: mov rsi, rbx
    rsi = v4318;

    // 0x1822c71fc: xor rsi, rax
    rsi = t63;

    // 0x1822c71ff: imul rsi, rax
    rsi = t64;

    // 0x1822c7203: mov rcx, rsi
    rcx = v4436;

    // 0x1822c7206: shr rcx, 0x3c
    rcx = t65;

    // 0x1822c720a: mov r13, rsi
    r13 = v4436;

    // 0x1822c720d: shr r13, 0x20
    r13 = t66;

    // 0x1822c7211: shr r13, cl
    r13 = t67;

    // 0x1822c7214: xor r13, rsi
    r13 = t68;

    // 0x1822c7217: imul r13, rax
    r13 = t69;

    // 0x1822c721b: xor rdx, r13
    rdx = t70;

    // 0x1822c7228: mov rdi, rbx
    rdi = v4318;

    // 0x1822c722b: xor rdi, rax
    rdi = t71;

    // 0x1822c722e: imul rdi, rax
    rdi = t72;

    // 0x1822c7232: mov rcx, rdi
    rcx = v4494;

    // 0x1822c7235: shr rcx, 0x3c
    rcx = t73;

    // 0x1822c7239: mov rsi, rdi
    rsi = v4494;

    // 0x1822c723c: shr rsi, 0x20
    rsi = t74;

    // 0x1822c7240: shr rsi, cl
    rsi = t75;

    // 0x1822c724d: xor rcx, rdx
    rcx = t76;

    // 0x1822c7250: xor rsi, rdi
    rsi = t77;

    // 0x1822c7253: imul rsi, rax
    rsi = t78;

    // 0x1822c7257: xor rsi, r13
    rsi = t79;

    // 0x1822c7264: xor rax, rsi
    rax = t80;

    // 0x1822c7271: add rdx, r14
    rdx = v4243;

    // 0x1822c727e: sub rsi, rdx
    rsi = t81;

    // 0x1822c728d: or rax, rcx
    rax = t82;

    // 0x1822c7290: sete al
    rax = t83;

    // 0x1822c729d: mov r11, rbx
    r11 = v4318;

    // 0x1822c72a0: xor r11, rdi
    r11 = t84;

    // 0x1822c72a3: imul r11, rdi
    r11 = t85;

    // 0x1822c72a7: mov rcx, r11
    rcx = v4625;

    // 0x1822c72aa: shr rcx, 0x3c
    rcx = t86;

    // 0x1822c72ae: mov r10, r11
    r10 = v4625;

    // 0x1822c72b1: shr r10, 0x20
    r10 = t87;

    // 0x1822c72b5: shr r10, cl
    r10 = t88;

    // 0x1822c72c2: mov r14, qword ptr [rbp - 0x10]
    r14 = v2956;

    // 0x1822c72c6: mov r8, qword ptr [rbp - 0x80]
    r8 = v2986;

    // 0x1822c72ce: xor r10, r11
    r10 = t89;

    // 0x1822c72d1: imul r10, rdi
    r10 = t90;

    // 0x1822c72d5: and al, r15b
    rax = t91;

    // 0x1822c72d8: xor r10, r13
    r10 = t92;

    // 0x1822c72eb: sete r8b
    r8 = t93;

    // 0x1822c72ff: mov r10, rbx
    r10 = v4318;

    // 0x1822c7302: xor r10, rdi
    r10 = t94;

    // 0x1822c7305: imul r10, rdi
    r10 = t95;

    // 0x1822c7309: mov rcx, r10
    rcx = v4735;

    // 0x1822c730c: shr rcx, 0x3c
    rcx = t96;

    // 0x1822c7310: mov rax, r10
    rax = v4735;

    // 0x1822c7313: shr rax, 0x20
    rax = t97;

    // 0x1822c7317: shr rax, cl
    rax = t98;

    // 0x1822c731a: xor rax, r10
    rax = t99;

    // 0x1822c731d: imul rax, rdi
    rax = t100;

    // 0x1822c7321: xor rax, r13
    rax = t101;

    // 0x1822c7324: mov rcx, rax
    rcx = v4775;

    // 0x1822c7327: sub rcx, qword ptr [rbp - 0x20]
    rcx = t102;

    // 0x1822c732b: sub rcx, qword ptr [rbp - 0x28]
    rcx = v4784;

    // 0x1822c732f: sub rcx, r9
    rcx = v4792;

    // 0x1822c7332: sub rcx, rsi
    rcx = v4800;

    // 0x1822c733f: add rdi, rcx
    rdi = t103;

    // 0x1822c7342: add rdx, qword ptr [rbp - 0x18]
    rdx = t104;

    // 0x1822c7346: add rdx, rsi
    rdx = v4826;

    // 0x1822c7353: add rcx, rdx
    rcx = t105;

    // 0x1822c735a: add rcx, rdi
    rcx = v4844;

    // 0x1822c736f: mov r14, qword ptr [rbp - 0x68]
    r14 = v3734;

    // 0x1822c737c: sub rsi, rdx
    rsi = v4891;

    // 0x1822c737f: mov rdi, qword ptr [rbp - 8]
    rdi = v4588;

    // 0x1822c7387: sub rax, rdx
    rax = v4775;

    // 0x1822c738a: sub rax, rsi
    rax = v4907;

    // 0x1822c7397: add r9, rax
    r9 = t106;

    // 0x1822c739e: or r8, rdi
    r8 = v4901;

    // 0x1822c73a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4373;

    // 0x1822c73a9: mov rax, rcx
    rax = v4955;

    // 0x1822c73ac: sub rax, rbx
    rax = t107;

    // 0x1822c73af: mov r11, qword ptr [rbp - 0x78]
    r11 = v3565;

    // 0x1822c73b3: mov rdi, r11
    rdi = v4967;

    // 0x1822c73b6: mov r15, qword ptr [rbp - 0x60]
    r15 = v4039;

    // 0x1822c73ba: or rdi, r15
    rdi = v4969;

    // 0x1822c73bd: mov r13, qword ptr [rbp - 0x40]
    r13 = v4159;

    // 0x1822c73c1: or rdi, r13
    rdi = v4973;

    // 0x1822c73c4: or rdi, r8
    rdi = v4982;

    // 0x1822c73c7: or rdi, r14
    rdi = v4989;

    // 0x1822c73ca: imul rax, rdi
    rax = v4959;

    // 0x1822c73ce: add rax, rbx
    rax = t108;

    // 0x1822c73d6: mov r10, qword ptr [rbp - 0x88]
    r10 = v2794;

    // 0x1822c73dd: sub rbx, r10
    rbx = t109;

    // 0x1822c73e0: imul rbx, rdi
    rbx = v5028;

    // 0x1822c73e4: add rbx, r10
    rbx = t110;

    // 0x1822c73ec: mov eax, ecx
    rax = t111;

    // 0x1822c73ee: sub r10, rax
    r10 = t112;

    // 0x1822c73f1: imul r10, rdi
    r10 = v5062;

    // 0x1822c73f5: add r10, rax
    r10 = t113;

    // 0x1822c7400: mov r10, qword ptr [rbp - 0x58]
    r10 = v3360;

    // 0x1822c7404: sub r10, rax
    r10 = t114;

    // 0x1822c7407: imul r10, rdi
    r10 = v5095;

    // 0x1822c740b: add r10, rax
    r10 = t115;

    // 0x1822c7420: mov r10, qword ptr [rbp - 0x30]
    r10 = v3561;

    // 0x1822c7455: add rdi, r10
    rdi = v5166;

    // 0x1822c7460: mov r10, qword ptr [rbp - 0x48]
    r10 = v4386;

    // 0x1822c7464: mov rax, qword ptr [rbp - 0x18]
    rax = v4360;

    // 0x1822c746b: add rax, rdx
    rax = v5201;

    // 0x1822c746e: add rax, rsi
    rax = v5209;

    // 0x1822c7471: mov rdx, rax
    rdx = v5217;

    // 0x1822c7481: add rax, r9
    rax = v5229;

    // 0x1822c748c: mov rdx, r14
    rdx = v4885;

    // 0x1822c748f: or rdx, r11
    rdx = v4967;

    // 0x1822c7492: mov rdi, r13
    rdi = v4980;

    // 0x1822c7495: or rdi, r15
    rdi = v4971;

    // 0x1822c74a2: imul rax, rdx
    rax = v5274;

    // 0x1822c74b7: imul rsi, rdx
    rsi = v5282;

    // 0x1822c74cc: sub rsi, rdx
    rsi = v5290;

    // 0x1822c74cf: mov rdi, rsi
    rdi = v5308;

    // 0x1822c74e6: add rax, rdx
    rax = v5332;

    // 0x1822c74e9: add rax, rsi
    rax = v5340;

    // 0x1822c74f9: add rdx, qword ptr [rbp - 0x10]
    rdx = t116;

    // 0x1822c7504: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v5178;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5237;

    // 0x18221a1bf: mov rsp, r12
    rsp = v4316;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;
    zmm0 = t121;
    zmm0 = t122;
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;

    // 0x18221a1f6: mov r12, rsp
    r12 = v6194;

    // 0x182243d56: mov rax, qword ptr [r12]
    rax = v4856;

    // 0x182243d64: add rcx, rax
    rcx = t127;

    // 0x182243d75: add rdx, rax
    rdx = t128;

    // 0x182243d80: add rcx, qword ptr [r12 + 0x190]
    rcx = t129;

    // 0x182243d92: add rax, rcx
    rax = t130;

    // 0x1822c6c73: mov rbp, rsp
    rbp = v6286;

    // 0x1822c6c85: mov r11, qword ptr [r12 + 0x168]
    r11 = v5074;

    // 0x1822c6c8d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6247;

    // 0x1822c6ca3: xor r13, rbx
    r13 = t131;

    // 0x1822c6cb5: seta al
    rax = t132;

    // 0x1822c6cc2: mov rsi, rdx
    rsi = v6355;

    // 0x1822c6cc5: sub rsi, r13
    rsi = t133;

    // 0x1822c6cd2: add rdi, rsi
    rdi = t134;

    // 0x1822c6cd5: imul rdi, rax
    rdi = t135;

    // 0x1822c6cd9: add r13, rcx
    r13 = t136;

    // 0x1822c6cdc: add r13, rdi
    r13 = t137;

    // 0x1822c6ce9: xor rsi, rbx
    rsi = t138;

    // 0x1822c6cf6: add rdi, rsi
    rdi = t139;

    // 0x1822c6d07: xor rdi, rbx
    rdi = t140;

    // 0x1822c6d0a: sub rdx, rdi
    rdx = t141;

    // 0x1822c6d17: add rsi, rdx
    rsi = t142;

    // 0x1822c6d1a: imul rsi, rax
    rsi = t143;

    // 0x1822c6d1e: add rdi, rcx
    rdi = t144;

    // 0x1822c6d21: add rdi, rsi
    rdi = t145;

    // 0x1822c6d32: xor rcx, rbx
    rcx = t146;

    // 0x1822c6d3f: add rdx, rcx
    rdx = t147;

    // 0x1822c6d50: mov rdi, r11
    rdi = v6310;

    // 0x1822c6d53: xor rdi, rsi
    rdi = t148;

    // 0x1822c6d56: imul rdi, rsi
    rdi = t149;

    // 0x1822c6d5a: mov rcx, rdi
    rcx = v6532;

    // 0x1822c6d5d: shr rcx, 0x3c
    rcx = t150;

    // 0x1822c6d61: mov rdx, rdi
    rdx = v6532;

    // 0x1822c6d64: shr rdx, 0x20
    rdx = t151;

    // 0x1822c6d68: shr rdx, cl
    rdx = t152;

    // 0x1822c6d75: mov r9, r11
    r9 = v6310;

    // 0x1822c6d78: xor r9, r8
    r9 = t153;

    // 0x1822c6d7b: imul r9, r8
    r9 = t154;

    // 0x1822c6d7f: mov rcx, r9
    rcx = v6572;

    // 0x1822c6d82: shr rcx, 0x3c
    rcx = t155;

    // 0x1822c6d86: mov r10, r9
    r10 = v6572;

    // 0x1822c6d89: shr r10, 0x20
    r10 = t156;

    // 0x1822c6d8d: shr r10, cl
    r10 = t157;

    // 0x1822c6d90: xor rdx, rdi
    rdx = t158;

    // 0x1822c6d93: imul rdx, rsi
    rdx = t159;

    // 0x1822c6d97: xor r10, r9
    r10 = t160;

    // 0x1822c6d9a: imul r10, r8
    r10 = t161;

    // 0x1822c6d9e: xor r10, rdx
    r10 = t162;

    // 0x1822c6dab: add rdi, r10
    rdi = t163;

    // 0x1822c6db8: mov r8, r11
    r8 = v6310;

    // 0x1822c6dbb: xor r8, rsi
    r8 = t164;

    // 0x1822c6dbe: imul r8, rsi
    r8 = t165;

    // 0x1822c6dc2: mov rcx, r8
    rcx = v6651;

    // 0x1822c6dc5: shr rcx, 0x3c
    rcx = t166;

    // 0x1822c6dc9: mov r9, r8
    r9 = v6651;

    // 0x1822c6dcc: shr r9, 0x20
    r9 = t167;

    // 0x1822c6dd0: shr r9, cl
    r9 = t168;

    // 0x1822c6dd3: xor r9, r8
    r9 = t169;

    // 0x1822c6dd6: imul r9, rsi
    r9 = t170;

    // 0x1822c6dda: xor r9, rdx
    r9 = t171;

    // 0x1822c6de7: xor r8, r9
    r8 = t172;

    // 0x1822c6df4: mov r9, r11
    r9 = v6310;

    // 0x1822c6dfe: xor r9, rsi
    r9 = t173;

    // 0x1822c6e01: imul r9, rsi
    r9 = t174;

    // 0x1822c6e05: mov rcx, r9
    rcx = v6729;

    // 0x1822c6e08: shr rcx, 0x3c
    rcx = t175;

    // 0x1822c6e0c: mov r10, r9
    r10 = v6729;

    // 0x1822c6e0f: shr r10, 0x20
    r10 = t176;

    // 0x1822c6e13: shr r10, cl
    r10 = t177;

    // 0x1822c6e16: xor r10, r9
    r10 = t178;

    // 0x1822c6e19: imul r10, rsi
    r10 = t179;

    // 0x1822c6e1d: xor r10, rdx
    r10 = t180;

    // 0x1822c6e2a: xor rcx, r10
    rcx = t181;

    // 0x1822c6e2f: or rcx, r8
    rcx = t182;

    // 0x1822c6e32: sete sil
    rsi = t183;

    // 0x1822c6e40: mov r9, r11
    r9 = v6310;

    // 0x1822c6e43: xor r9, r8
    r9 = t184;

    // 0x1822c6e46: imul r9, r8
    r9 = t185;

    // 0x1822c6e4a: mov rcx, r9
    rcx = v6812;

    // 0x1822c6e4d: shr rcx, 0x3c
    rcx = t186;

    // 0x1822c6e51: mov r10, r9
    r10 = v6812;

    // 0x1822c6e54: shr r10, 0x20
    r10 = t187;

    // 0x1822c6e58: shr r10, cl
    r10 = t188;

    // 0x1822c6e5b: xor r10, r9
    r10 = t189;

    // 0x1822c6e5e: imul r10, r8
    r10 = t190;

    // 0x1822c6e62: xor r10, rdx
    r10 = t191;

    // 0x1822c6e74: mov r14, qword ptr [r12 + 0x188]
    r14 = v5107;

    // 0x1822c6e7c: sete dl
    rdx = t192;

    // 0x1822c6e7f: and edx, esi
    rdx = t193;

    // 0x1822c6e81: imul rdx, rdi
    rdx = t194;

    // 0x1822c6e8f: mov r10, r14
    r10 = v6876;

    // 0x1822c6e92: xor r10, r9
    r10 = t195;

    // 0x1822c6e95: imul r10, r9
    r10 = t196;

    // 0x1822c6e99: mov rcx, r10
    rcx = v6903;

    // 0x1822c6e9c: shr rcx, 0x3c
    rcx = t197;

    // 0x1822c6ea0: mov rsi, r10
    rsi = v6903;

    // 0x1822c6ea3: shr rsi, 0x20
    rsi = t198;

    // 0x1822c6ea7: shr rsi, cl
    rsi = t199;

    // 0x1822c6eb4: mov r11, r14
    r11 = v6876;

    // 0x1822c6eb7: xor r11, r8
    r11 = t200;

    // 0x1822c6eba: imul r11, r8
    r11 = t201;

    // 0x1822c6ebe: mov rcx, r11
    rcx = v6943;

    // 0x1822c6ec1: shr rcx, 0x3c
    rcx = t202;

    // 0x1822c6ec5: mov rdi, r11
    rdi = v6943;

    // 0x1822c6ec8: shr rdi, 0x20
    rdi = t203;

    // 0x1822c6ecc: shr rdi, cl
    rdi = t204;

    // 0x1822c6ecf: xor rsi, r10
    rsi = t205;

    // 0x1822c6ed2: imul rsi, r9
    rsi = t206;

    // 0x1822c6ed6: xor rdi, r11
    rdi = t207;

    // 0x1822c6ed9: imul rdi, r8
    rdi = t208;

    // 0x1822c6edd: xor rsi, rdi
    rsi = t209;

    // 0x1822c6eea: xor r9, rsi
    r9 = t210;

    // 0x1822c6ef7: mov r8, r14
    r8 = v6876;

    // 0x1822c6efa: xor r8, rsi
    r8 = t211;

    // 0x1822c6efd: imul r8, rsi
    r8 = t212;

    // 0x1822c6f01: mov rcx, r8
    rcx = v7021;

    // 0x1822c6f04: shr rcx, 0x3c
    rcx = t213;

    // 0x1822c6f08: mov r10, r8
    r10 = v7021;

    // 0x1822c6f0b: shr r10, 0x20
    r10 = t214;

    // 0x1822c6f0f: shr r10, cl
    r10 = t215;

    // 0x1822c6f12: xor r10, r8
    r10 = t216;

    // 0x1822c6f15: imul r10, rsi
    r10 = t217;

    // 0x1822c6f19: xor r10, rdi
    r10 = t218;

    // 0x1822c6f26: xor rcx, r10
    rcx = t219;

    // 0x1822c6f29: mov r12, rbx
    r12 = v6312;

    // 0x1822c6f2c: mov r8d, r12d
    r8 = t220;

    // 0x1822c6f2f: and r8d, eax
    r8 = t221;

    // 0x1822c6f40: sub rsi, rdx
    rsi = t222;

    // 0x1822c6f43: imul rsi, r8
    rsi = t223;

    // 0x1822c6f47: or rcx, r9
    rcx = t224;

    // 0x1822c6f4a: sete bl
    rbx = t225;

    // 0x1822c6f57: mov r9, r14
    r9 = v6876;

    // 0x1822c6f5a: xor r9, r8
    r9 = t226;

    // 0x1822c6f5d: imul r9, r8
    r9 = t227;

    // 0x1822c6f61: mov rcx, r9
    rcx = v7135;

    // 0x1822c6f64: shr rcx, 0x3c
    rcx = t228;

    // 0x1822c6f68: mov r10, r9
    r10 = v7135;

    // 0x1822c6f6b: shr r10, 0x20
    r10 = t229;

    // 0x1822c6f6f: shr r10, cl
    r10 = t230;

    // 0x1822c6f72: xor r10, r9
    r10 = t231;

    // 0x1822c6f75: imul r10, r8
    r10 = t232;

    // 0x1822c6f79: and al, bl
    rax = t233;

    // 0x1822c6f7b: xor r10, rdi
    r10 = t234;

    // 0x1822c6f8e: sete r8b
    r8 = t235;

    // 0x1822c6f92: mov r10, r8
    r10 = v7206;

    // 0x1822c6f9f: mov r9, r14
    r9 = v6876;

    // 0x1822c6fa2: xor r9, r8
    r9 = t236;

    // 0x1822c6fa5: imul r9, r8
    r9 = t237;

    // 0x1822c6fa9: mov rcx, r9
    rcx = v7221;

    // 0x1822c6fac: shr rcx, 0x3c
    rcx = t238;

    // 0x1822c6fb0: mov r11, r9
    r11 = v7221;

    // 0x1822c6fb3: shr r11, 0x20
    r11 = t239;

    // 0x1822c6fb7: shr r11, cl
    r11 = t240;

    // 0x1822c6fba: movzx eax, al
    rax = t241;

    // 0x1822c6fbd: and r10d, eax
    r10 = t242;

    // 0x1822c6fc4: xor r11, r9
    r11 = t243;

    // 0x1822c6fc7: imul r11, r8
    r11 = t244;

    // 0x1822c6fcb: xor r11, rdi
    r11 = t245;

    // 0x1822c6fd2: add rsi, rdx
    rsi = t246;

    // 0x1822c6fd5: mov rax, r11
    rax = v7284;

    // 0x1822c6fd8: sub rax, rsi
    rax = t247;

    // 0x1822c6fe5: add rcx, rax
    rcx = t248;

    // 0x1822c6fe8: imul rcx, r10
    rcx = t249;

    // 0x1822c6ff9: seta al
    rax = t250;

    // 0x1822c6ffc: add rcx, rsi
    rcx = t251;

    // 0x1822c6fff: mov r15, rcx
    r15 = v7346;

    // 0x1822c700c: mov r9, r14
    r9 = v6876;

    // 0x1822c700f: xor r9, rdi
    r9 = t252;

    // 0x1822c7012: imul r9, rdi
    r9 = t253;

    // 0x1822c7016: mov rcx, r9
    rcx = v7367;

    // 0x1822c7019: shr rcx, 0x3c
    rcx = t254;

    // 0x1822c701d: mov rsi, r9
    rsi = v7367;

    // 0x1822c7020: shr rsi, 0x20
    rsi = t255;

    // 0x1822c7024: shr rsi, cl
    rsi = t256;

    // 0x1822c7031: mov r11, r14
    r11 = v6876;

    // 0x1822c7034: xor r11, r8
    r11 = t257;

    // 0x1822c7037: imul r11, r8
    r11 = t258;

    // 0x1822c703b: mov rcx, r11
    rcx = v7407;

    // 0x1822c703e: shr rcx, 0x3c
    rcx = t259;

    // 0x1822c7042: mov rdx, r11
    rdx = v7407;

    // 0x1822c7045: shr rdx, 0x20
    rdx = t260;

    // 0x1822c7049: shr rdx, cl
    rdx = t261;

    // 0x1822c704c: xor rsi, r9
    rsi = t262;

    // 0x1822c704f: imul rsi, rdi
    rsi = t263;

    // 0x1822c7053: xor rdx, r11
    rdx = t264;

    // 0x1822c7056: imul rdx, r8
    rdx = t265;

    // 0x1822c705a: xor rsi, rdx
    rsi = t266;

    // 0x1822c7067: xor rdi, rsi
    rdi = t267;

    // 0x1822c7074: mov r8, r14
    r8 = v6876;

    // 0x1822c7077: xor r8, rsi
    r8 = t268;

    // 0x1822c707a: imul r8, rsi
    r8 = t269;

    // 0x1822c707e: mov rcx, r8
    rcx = v7485;

    // 0x1822c7081: shr rcx, 0x3c
    rcx = t270;

    // 0x1822c7085: mov r9, r8
    r9 = v7485;

    // 0x1822c7088: shr r9, 0x20
    r9 = t271;

    // 0x1822c708c: shr r9, cl
    r9 = t272;

    // 0x1822c708f: xor r9, r8
    r9 = t273;

    // 0x1822c7092: imul r9, rsi
    r9 = t274;

    // 0x1822c7096: xor r9, rdx
    r9 = t275;

    // 0x1822c70a3: xor rcx, r9
    rcx = t276;

    // 0x1822c70a6: mov ebx, r12d
    rbx = t277;

    // 0x1822c70a9: and bl, al
    rbx = t278;

    // 0x1822c70b5: sub r8, r15
    r8 = t279;

    // 0x1822c70b8: movzx esi, bl
    rsi = t280;

    // 0x1822c70bf: imul r8, rsi
    r8 = t281;

    // 0x1822c70c3: mov r9, r8
    r9 = v7576;

    // 0x1822c70c6: or rcx, rdi
    rcx = t282;

    // 0x1822c70c9: sete bl
    rbx = t283;

    // 0x1822c70da: mov rdi, r14
    rdi = v6876;

    // 0x1822c70dd: xor rdi, rsi
    rdi = t284;

    // 0x1822c70e0: imul rdi, rsi
    rdi = t285;

    // 0x1822c70e4: mov rcx, rdi
    rcx = v7613;

    // 0x1822c70e7: shr rcx, 0x3c
    rcx = t286;

    // 0x1822c70eb: mov r8, rdi
    r8 = v7613;

    // 0x1822c70ee: shr r8, 0x20
    r8 = t287;

    // 0x1822c70f2: shr r8, cl
    r8 = t288;

    // 0x1822c70f5: xor r8, rdi
    r8 = t289;

    // 0x1822c70f8: imul r8, rsi
    r8 = t290;

    // 0x1822c70fc: and bl, al
    rbx = t291;

    // 0x1822c70fe: xor r8, rdx
    r8 = t292;

    // 0x1822c7113: sete cl
    rcx = t293;

    // 0x1822c7116: movzx eax, bl
    rax = t294;

    // 0x1822c7119: and ecx, eax
    rcx = t295;

    // 0x1822c711b: mov r8, rcx
    r8 = v7686;

    // 0x1822c712c: xor r14, rax
    r14 = t296;

    // 0x1822c712f: imul r14, rax
    r14 = t297;

    // 0x1822c7133: mov rcx, r14
    rcx = v7715;

    // 0x1822c7136: shr rcx, 0x3c
    rcx = t298;

    // 0x1822c713a: mov rdi, r14
    rdi = v7715;

    // 0x1822c713d: shr rdi, 0x20
    rdi = t299;

    // 0x1822c7141: shr rdi, cl
    rdi = t300;

    // 0x1822c7144: xor rdi, r14
    rdi = t301;

    // 0x1822c7147: imul rdi, rax
    rdi = t302;

    // 0x1822c714b: xor rdi, rdx
    rdi = t303;

    // 0x1822c714e: sub rdi, r15
    rdi = t304;

    // 0x1822c7151: mov r14, r15
    r14 = v7354;

    // 0x1822c7158: sub rdi, r9
    rdi = t305;

    // 0x1822c715b: mov r11, r9
    r11 = v7580;

    // 0x1822c716c: add r9, rdi
    r9 = t306;

    // 0x1822c716f: imul r9, r8
    r9 = t307;

    // 0x1822c7180: mov r10, r12
    r10 = v7077;

    // 0x1822c7187: seta r15b
    r15 = t308;

    // 0x1822c718b: mov r12, qword ptr [rbp - 0x50]
    r12 = v6203;

    // 0x1822c718f: mov rbx, qword ptr [r12 + 0x68]
    rbx = v5040;

    // 0x1822c719e: mov rsi, rbx
    rsi = v7845;

    // 0x1822c71a1: xor rsi, rax
    rsi = t309;

    // 0x1822c71a4: imul rsi, rax
    rsi = t310;

    // 0x1822c71a8: mov rcx, rsi
    rcx = v7858;

    // 0x1822c71ab: shr rcx, 0x3c
    rcx = t311;

    // 0x1822c71af: mov rdx, rsi
    rdx = v7858;

    // 0x1822c71b2: shr rdx, 0x20
    rdx = t312;

    // 0x1822c71b6: shr rdx, cl
    rdx = t313;

    // 0x1822c71b9: mov rcx, qword ptr [r12]
    rcx = v6226;

    // 0x1822c71c1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v5007;

    // 0x1822c71e0: mov rdi, qword ptr [rbp - 8]
    rdi = v6414;

    // 0x1822c71e8: xor rdx, rsi
    rdx = t314;

    // 0x1822c71eb: imul rdx, rax
    rdx = t315;

    // 0x1822c71f9: mov rsi, rbx
    rsi = v7845;

    // 0x1822c71fc: xor rsi, rax
    rsi = t316;

    // 0x1822c71ff: imul rsi, rax
    rsi = t317;

    // 0x1822c7203: mov rcx, rsi
    rcx = v7963;

    // 0x1822c7206: shr rcx, 0x3c
    rcx = t318;

    // 0x1822c720a: mov r13, rsi
    r13 = v7963;

    // 0x1822c720d: shr r13, 0x20
    r13 = t319;

    // 0x1822c7211: shr r13, cl
    r13 = t320;

    // 0x1822c7214: xor r13, rsi
    r13 = t321;

    // 0x1822c7217: imul r13, rax
    r13 = t322;

    // 0x1822c721b: xor rdx, r13
    rdx = t323;

    // 0x1822c7228: mov rdi, rbx
    rdi = v7845;

    // 0x1822c722b: xor rdi, rax
    rdi = t324;

    // 0x1822c722e: imul rdi, rax
    rdi = t325;

    // 0x1822c7232: mov rcx, rdi
    rcx = v8021;

    // 0x1822c7235: shr rcx, 0x3c
    rcx = t326;

    // 0x1822c7239: mov rsi, rdi
    rsi = v8021;

    // 0x1822c723c: shr rsi, 0x20
    rsi = t327;

    // 0x1822c7240: shr rsi, cl
    rsi = t328;

    // 0x1822c724d: xor rcx, rdx
    rcx = t329;

    // 0x1822c7250: xor rsi, rdi
    rsi = t330;

    // 0x1822c7253: imul rsi, rax
    rsi = t331;

    // 0x1822c7257: xor rsi, r13
    rsi = t332;

    // 0x1822c7264: xor rax, rsi
    rax = t333;

    // 0x1822c7267: mov edi, r10d
    rdi = t334;

    // 0x1822c726a: and dil, r15b
    rdi = t335;

    // 0x1822c726d: lea rdx, [r11 + r9]
    rdx = t336;

    // 0x1822c7271: add rdx, r14
    rdx = t337;

    // 0x1822c727e: sub rsi, rdx
    rsi = t338;

    // 0x1822c7281: movzx edi, dil
    rdi = t339;

    // 0x1822c7289: imul rsi, rdi
    rsi = t340;

    // 0x1822c728d: or rax, rcx
    rax = t341;

    // 0x1822c7290: sete al
    rax = t342;

    // 0x1822c729d: mov r11, rbx
    r11 = v7845;

    // 0x1822c72a0: xor r11, rdi
    r11 = t343;

    // 0x1822c72a3: imul r11, rdi
    r11 = t344;

    // 0x1822c72a7: mov rcx, r11
    rcx = v8155;

    // 0x1822c72aa: shr rcx, 0x3c
    rcx = t345;

    // 0x1822c72ae: mov r10, r11
    r10 = v8155;

    // 0x1822c72b1: shr r10, 0x20
    r10 = t346;

    // 0x1822c72b5: shr r10, cl
    r10 = t347;

    // 0x1822c72c2: mov r14, qword ptr [rbp - 0x10]
    r14 = v6472;

    // 0x1822c72c6: mov r8, qword ptr [rbp - 0x80]
    r8 = v6502;

    // 0x1822c72ce: xor r10, r11
    r10 = t348;

    // 0x1822c72d1: imul r10, rdi
    r10 = t349;

    // 0x1822c72d5: and al, r15b
    rax = t350;

    // 0x1822c72d8: xor r10, r13
    r10 = t351;

    // 0x1822c72eb: sete r8b
    r8 = t352;

    // 0x1822c72ef: movzx eax, al
    rax = t353;

    // 0x1822c72f2: and r8d, eax
    r8 = t354;

    // 0x1822c72ff: mov r10, rbx
    r10 = v7845;

    // 0x1822c7302: xor r10, rdi
    r10 = t355;

    // 0x1822c7305: imul r10, rdi
    r10 = t356;

    // 0x1822c7309: mov rcx, r10
    rcx = v8268;

    // 0x1822c730c: shr rcx, 0x3c
    rcx = t357;

    // 0x1822c7310: mov rax, r10
    rax = v8268;

    // 0x1822c7313: shr rax, 0x20
    rax = t358;

    // 0x1822c7317: shr rax, cl
    rax = t359;

    // 0x1822c731a: xor rax, r10
    rax = t360;

    // 0x1822c731d: imul rax, rdi
    rax = t361;

    // 0x1822c7321: xor rax, r13
    rax = t362;

    // 0x1822c7324: mov rcx, rax
    rcx = v8308;

    // 0x1822c7327: sub rcx, qword ptr [rbp - 0x20]
    rcx = t363;

    // 0x1822c732b: sub rcx, qword ptr [rbp - 0x28]
    rcx = t364;

    // 0x1822c732f: sub rcx, r9
    rcx = t365;

    // 0x1822c7332: sub rcx, rsi
    rcx = t366;

    // 0x1822c733f: add rdi, rcx
    rdi = t367;

    // 0x1822c7342: add rdx, qword ptr [rbp - 0x18]
    rdx = t368;

    // 0x1822c7346: add rdx, rsi
    rdx = t369;

    // 0x1822c7353: add rcx, rdx
    rcx = t370;

    // 0x1822c7356: imul rdi, r8
    rdi = t371;

    // 0x1822c735a: add rcx, rdi
    rcx = t372;

    // 0x1822c736b: add rdx, qword ptr [rbp - 0x70]
    rdx = t373;

    // 0x1822c736f: mov r14, qword ptr [rbp - 0x68]
    r14 = v7255;

    // 0x1822c7373: imul rdx, r14
    rdx = t374;

    // 0x1822c737c: sub rsi, rdx
    rsi = t375;

    // 0x1822c737f: mov rdi, qword ptr [rbp - 8]
    rdi = v8118;

    // 0x1822c7383: imul rsi, rdi
    rsi = t376;

    // 0x1822c7387: sub rax, rdx
    rax = t377;

    // 0x1822c738a: sub rax, rsi
    rax = t378;

    // 0x1822c7397: add r9, rax
    r9 = t379;

    // 0x1822c739a: imul r9, r8
    r9 = t380;

    // 0x1822c739e: or r8, rdi
    r8 = t381;

    // 0x1822c73a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7900;

    // 0x1822c73a9: mov rax, rcx
    rax = v8488;

    // 0x1822c73ac: sub rax, rbx
    rax = t382;

    // 0x1822c73af: mov r11, qword ptr [rbp - 0x78]
    r11 = v7083;

    // 0x1822c73b3: mov rdi, r11
    rdi = v8500;

    // 0x1822c73b6: mov r15, qword ptr [rbp - 0x60]
    r15 = v7563;

    // 0x1822c73ba: or rdi, r15
    rdi = t383;

    // 0x1822c73bd: mov r13, qword ptr [rbp - 0x40]
    r13 = v7686;

    // 0x1822c73c1: or rdi, r13
    rdi = t384;

    // 0x1822c73c4: or rdi, r8
    rdi = t385;

    // 0x1822c73c7: or rdi, r14
    rdi = t386;

    // 0x1822c73ca: imul rax, rdi
    rax = t387;

    // 0x1822c73ce: add rax, rbx
    rax = t388;

    // 0x1822c73d6: mov r10, qword ptr [rbp - 0x88]
    r10 = v6310;

    // 0x1822c73dd: sub rbx, r10
    rbx = t389;

    // 0x1822c73e0: imul rbx, rdi
    rbx = t390;

    // 0x1822c73e4: add rbx, r10
    rbx = t391;

    // 0x1822c73ec: mov eax, ecx
    rax = t392;

    // 0x1822c73ee: sub r10, rax
    r10 = t393;

    // 0x1822c73f1: imul r10, rdi
    r10 = t394;

    // 0x1822c73f5: add r10, rax
    r10 = t395;

    // 0x1822c7400: mov r10, qword ptr [rbp - 0x58]
    r10 = v6876;

    // 0x1822c7404: sub r10, rax
    r10 = t396;

    // 0x1822c7407: imul r10, rdi
    r10 = t397;

    // 0x1822c740b: add r10, rax
    r10 = t398;

    // 0x1822c7420: mov r10, qword ptr [rbp - 0x30]
    r10 = v7077;

    // 0x1822c7424: xor rax, r10
    rax = t399;

    // 0x1822c7431: xor rdi, r10
    rdi = t400;

    // 0x1822c7434: sub rdi, rax
    rdi = t401;

    // 0x1822c7441: add r10, rdi
    r10 = t402;

    // 0x1822c744e: add rdi, rax
    rdi = t403;

    // 0x1822c7451: imul r10, r8
    r10 = t404;

    // 0x1822c7455: add rdi, r10
    rdi = t405;

    // 0x1822c7460: mov r10, qword ptr [rbp - 0x48]
    r10 = v7913;

    // 0x1822c7464: mov rax, qword ptr [rbp - 0x18]
    rax = v7887;

    // 0x1822c7468: add rax, r10
    rax = t406;

    // 0x1822c746b: add rax, rdx
    rax = t407;

    // 0x1822c746e: add rax, rsi
    rax = t408;

    // 0x1822c7471: mov rdx, rax
    rdx = v8750;

    // 0x1822c747e: add rax, rdx
    rax = t409;

    // 0x1822c7481: add rax, r9
    rax = t410;

    // 0x1822c748c: mov rdx, r14
    rdx = v8418;

    // 0x1822c748f: or rdx, r11
    rdx = t411;

    // 0x1822c7492: mov rdi, r13
    rdi = v8513;

    // 0x1822c7495: or rdi, r15
    rdi = t412;

    // 0x1822c74a2: imul rax, rdx
    rax = t413;

    // 0x1822c74b7: imul rsi, rdx
    rsi = t414;

    // 0x1822c74c5: add rdx, rsi
    rdx = t415;

    // 0x1822c74c8: imul rdx, rdi
    rdx = t416;

    // 0x1822c74cc: sub rsi, rdx
    rsi = t417;

    // 0x1822c74cf: mov rdi, rsi
    rdi = v8841;

    // 0x1822c74dc: add rsi, rdi
    rsi = t418;

    // 0x1822c74df: imul rsi, r8
    rsi = t419;

    // 0x1822c74e3: add rax, r10
    rax = t420;

    // 0x1822c74e6: add rax, rdx
    rax = t421;

    // 0x1822c74e9: add rax, rsi
    rax = t422;

    // 0x1822c74f6: add rdx, rax
    rdx = t423;

    // 0x1822c74f9: add rdx, qword ptr [rbp - 0x10]
    rdx = t424;

    // 0x1822c7504: pop rbp
    rbp = v5382;

    // 0x18221ad1d: mov rsp, r12
    rsp = v7843;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8540;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v8573;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v2048;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8607;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8640;

    // 0x18221ad2d: ret
    rsp = 0x7fff001ff040;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t432;
    *(uint8_t*)0x7fff001fee6e = t433;
    *(uint8_t*)0x7fff001fee6d = t434;
    *(uint8_t*)0x7fff001fee6c = t435;
    *(uint8_t*)0x7fff001fee6b = t436;
    *(uint8_t*)0x7fff001fee6a = t437;
    *(uint8_t*)0x7fff001fee69 = t438;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t446;
    *(uint8_t*)0x7fff001fee7e = t447;
    *(uint8_t*)0x7fff001fee7d = t448;
    *(uint8_t*)0x7fff001fee7c = t449;
    *(uint8_t*)0x7fff001fee7b = t450;
    *(uint8_t*)0x7fff001fee7a = t451;
    *(uint8_t*)0x7fff001fee79 = t452;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t460;
    *(uint8_t*)0x7fff001feeae = t461;
    *(uint8_t*)0x7fff001feead = t462;
    *(uint8_t*)0x7fff001feeac = t463;
    *(uint8_t*)0x7fff001feeab = t464;
    *(uint8_t*)0x7fff001feeaa = t465;
    *(uint8_t*)0x7fff001feea9 = t466;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t467;
    *(uint8_t*)0x7fff001fef1e = t468;
    *(uint8_t*)0x7fff001fef1d = t469;
    *(uint8_t*)0x7fff001fef1c = t470;
    *(uint8_t*)0x7fff001fef1b = t471;
    *(uint8_t*)0x7fff001fef1a = t472;
    *(uint8_t*)0x7fff001fef19 = t473;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t474;
    *(uint8_t*)0x7fff001fef5e = t475;
    *(uint8_t*)0x7fff001fef5d = t476;
    *(uint8_t*)0x7fff001fef5c = t477;
    *(uint8_t*)0x7fff001fef5b = t478;
    *(uint8_t*)0x7fff001fef5a = t479;
    *(uint8_t*)0x7fff001fef59 = t480;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t481;
    *(uint8_t*)0x7fff001fef76 = t482;
    *(uint8_t*)0x7fff001fef75 = t483;
    *(uint8_t*)0x7fff001fef74 = t484;
    *(uint8_t*)0x7fff001fef73 = t485;
    *(uint8_t*)0x7fff001fef72 = t486;
    *(uint8_t*)0x7fff001fef71 = t487;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t488;
    *(uint8_t*)0x7fff001fefa6 = t489;
    *(uint8_t*)0x7fff001fefa5 = t490;
    *(uint8_t*)0x7fff001fefa4 = t491;
    *(uint8_t*)0x7fff001fefa3 = t492;
    *(uint8_t*)0x7fff001fefa2 = t493;
    *(uint8_t*)0x7fff001fefa1 = t494;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t495;
    *(uint8_t*)0x7fff001fefae = t496;
    *(uint8_t*)0x7fff001fefad = t497;
    *(uint8_t*)0x7fff001fefac = t498;
    *(uint8_t*)0x7fff001fefab = t499;
    *(uint8_t*)0x7fff001fefaa = t500;
    *(uint8_t*)0x7fff001fefa9 = t501;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221b08a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822aefd4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822aefe5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822c6c72: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822c6c95: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1822c6cb2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1676277e599ef1a0;

    // 0x1822c6cf9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2898;

    // 0x1822c6d24: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2956;

    // 0x1822c6d42: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xe6;
    *(uint8_t*)0x7fff001fedb5 = 0x15;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0xf7;
    *(uint8_t*)0x7fff001fedb2 = 0xc1;
    *(uint8_t*)0x7fff001fedb1 = 0x2c;
    *(uint64_t*)0x7fff001fedb0 = v2986;

    // 0x1822c6df7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t502;
    *(uint8_t*)0x7fff001fedae = t503;
    *(uint8_t*)0x7fff001fedad = t504;
    *(uint8_t*)0x7fff001fedac = t505;
    *(uint8_t*)0x7fff001fedab = t506;
    *(uint8_t*)0x7fff001fedaa = t507;
    *(uint8_t*)0x7fff001feda9 = t508;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1822c6e71: cmp r10, rcx
    *(bytes<0>*)<sym> = t509;

    // 0x1822c6e7f: and edx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1822c6f32: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3565;

    // 0x1822c6f8b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x54b0ade101d2aca9;

    // 0x1822c6fc0: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3734;

    // 0x1822c6fce: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xd2;
    *(uint8_t*)0x7fff001fedc6 = 0xe7;
    *(uint8_t*)0x7fff001fedc5 = 0x56;
    *(uint8_t*)0x7fff001fedc4 = 0x5f;
    *(uint8_t*)0x7fff001fedc3 = 0x67;
    *(uint8_t*)0x7fff001fedc2 = 0x62;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v3763;

    // 0x1822c6ff6: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfd7323ac6253390e;

    // 0x1822c70bb: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4039;

    // 0x1822c70d6: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3360;

    // 0x1822c710b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd07654ca29c15c3f;

    // 0x1822c711e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4159;

    // 0x1822c7154: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t511;
    *(uint8_t*)0x7fff001fee16 = t512;
    *(uint8_t*)0x7fff001fee15 = t513;
    *(uint8_t*)0x7fff001fee14 = t514;
    *(uint8_t*)0x7fff001fee13 = t515;
    *(uint8_t*)0x7fff001fee12 = t516;
    *(uint8_t*)0x7fff001fee11 = t517;
    *(uint64_t*)0x7fff001fee10 = v3833;

    // 0x1822c715e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4056;

    // 0x1822c717d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9ff987112cd15d40;

    // 0x1822c7183: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3561;

    // 0x1822c71bd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4360;

    // 0x1822c71c6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t518;
    *(uint8_t*)0x7fff001fedfe = t519;
    *(uint8_t*)0x7fff001fedfd = t520;
    *(uint8_t*)0x7fff001fedfc = t521;
    *(uint8_t*)0x7fff001fedfb = t522;
    *(uint8_t*)0x7fff001fedfa = t523;
    *(uint8_t*)0x7fff001fedf9 = t524;
    *(uint64_t*)0x7fff001fedf8 = v4373;

    // 0x1822c71d2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4386;

    // 0x1822c71e4: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001feda0 = v4401;

    // 0x1822c7285: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4588;

    // 0x1822c72ca: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001feda7 = 0xc9;
    *(uint8_t*)0x7fff001feda6 = 0xe6;
    *(uint8_t*)0x7fff001feda5 = 0x15;
    *(uint8_t*)0x7fff001feda4 = 0x93;
    *(uint8_t*)0x7fff001feda3 = 0xf7;
    *(uint8_t*)0x7fff001feda2 = 0xc1;
    *(uint8_t*)0x7fff001feda1 = 0x2c;
    *(uint64_t*)0x7fff001feda0 = v4658;

    // 0x1822c72e8: cmp r10, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1822c735d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v4856;

    // 0x1822c73a1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t526;
    *(uint8_t*)0x7fff001fee46 = t527;
    *(uint8_t*)0x7fff001fee45 = t528;
    *(uint8_t*)0x7fff001fee44 = t529;
    *(uint8_t*)0x7fff001fee43 = t530;
    *(uint8_t*)0x7fff001fee42 = t531;
    *(uint8_t*)0x7fff001fee41 = t532;
    *(uint64_t*)0x7fff001fee40 = v4856;

    // 0x1822c73d1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t533;
    *(uint8_t*)0x7fff001fee76 = t534;
    *(uint8_t*)0x7fff001fee75 = t535;
    *(uint8_t*)0x7fff001fee74 = t536;
    *(uint8_t*)0x7fff001fee73 = t537;
    *(uint8_t*)0x7fff001fee72 = t538;
    *(uint8_t*)0x7fff001fee71 = t539;
    *(uint64_t*)0x7fff001fee70 = v5007;

    // 0x1822c73e7: mov qword ptr [r12 + 0x68], rbx
    *(uint8_t*)0x7fff001feeaf = t540;
    *(uint8_t*)0x7fff001feeae = t541;
    *(uint8_t*)0x7fff001feead = t542;
    *(uint8_t*)0x7fff001feeac = t543;
    *(uint8_t*)0x7fff001feeab = t544;
    *(uint8_t*)0x7fff001feeaa = t545;
    *(uint8_t*)0x7fff001feea9 = t546;
    *(uint64_t*)0x7fff001feea8 = v5040;

    // 0x1822c73ec: mov eax, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x1822c73f8: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = t548;
    *(uint8_t*)0x7fff001fefae = t549;
    *(uint8_t*)0x7fff001fefad = t550;
    *(uint8_t*)0x7fff001fefac = t551;
    *(uint8_t*)0x7fff001fefab = t552;
    *(uint8_t*)0x7fff001fefaa = t553;
    *(uint8_t*)0x7fff001fefa9 = t554;
    *(uint64_t*)0x7fff001fefa8 = v5074;

    // 0x1822c740e: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = t555;
    *(uint8_t*)0x7fff001fefce = t556;
    *(uint8_t*)0x7fff001fefcd = t557;
    *(uint8_t*)0x7fff001fefcc = t558;
    *(uint8_t*)0x7fff001fefcb = t559;
    *(uint8_t*)0x7fff001fefca = t560;
    *(uint8_t*)0x7fff001fefc9 = t561;
    *(uint64_t*)0x7fff001fefc8 = v5107;

    // 0x1822c7458: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5178;

    // 0x1822c7484: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5237;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v5386;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x7f;
    *(uint8_t*)0x7fff001ff00a = 0xff;
    *(uint8_t*)0x7fff001ff009 = 0xbd;
    *(uint128_t*)0x7fff001ff008 = 0x38000000017fffbd3d;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v5116;
    *(uint8_t*)0x7fff001ff006 = v5117;
    *(uint8_t*)0x7fff001ff005 = v5118;
    *(uint8_t*)0x7fff001ff004 = v5119;
    *(uint8_t*)0x7fff001ff003 = v5120;
    *(uint8_t*)0x7fff001ff002 = v5121;
    *(uint8_t*)0x7fff001ff001 = v5122;
    *(uint8_t*)0x7fff001fefff = v2588;
    *(uint8_t*)0x7fff001feffe = v2589;
    *(uint8_t*)0x7fff001feffd = v2590;
    *(uint8_t*)0x7fff001feffc = v2591;
    *(uint8_t*)0x7fff001feffb = v2592;
    *(uint8_t*)0x7fff001feffa = v2593;
    *(uint8_t*)0x7fff001feff9 = v2594;
    *(uint128_t*)0x7fff001feff8 = v5442;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v5083;
    *(uint8_t*)0x7fff001fefe6 = v5084;
    *(uint8_t*)0x7fff001fefe5 = v5085;
    *(uint8_t*)0x7fff001fefe4 = v5086;
    *(uint8_t*)0x7fff001fefe3 = v5087;
    *(uint8_t*)0x7fff001fefe2 = v5088;
    *(uint8_t*)0x7fff001fefe1 = v5089;
    *(uint8_t*)0x7fff001fefdf = v2520;
    *(uint8_t*)0x7fff001fefde = v2521;
    *(uint8_t*)0x7fff001fefdd = v2522;
    *(uint8_t*)0x7fff001fefdc = v2523;
    *(uint8_t*)0x7fff001fefdb = v2524;
    *(uint8_t*)0x7fff001fefda = v2525;
    *(uint8_t*)0x7fff001fefd9 = v2526;
    *(uint128_t*)0x7fff001fefd8 = v5503;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2462;
    *(uint8_t*)0x7fff001fefb6 = v2463;
    *(uint8_t*)0x7fff001fefb5 = v2464;
    *(uint8_t*)0x7fff001fefb4 = v2465;
    *(uint8_t*)0x7fff001fefb3 = v2466;
    *(uint8_t*)0x7fff001fefb2 = v2467;
    *(uint8_t*)0x7fff001fefb1 = v2468;
    *(uint8_t*)0x7fff001fefaf = v2443;
    *(uint8_t*)0x7fff001fefae = v2444;
    *(uint8_t*)0x7fff001fefad = v2445;
    *(uint8_t*)0x7fff001fefac = v2446;
    *(uint8_t*)0x7fff001fefab = v2447;
    *(uint8_t*)0x7fff001fefaa = v2448;
    *(uint8_t*)0x7fff001fefa9 = v2449;
    *(uint128_t*)0x7fff001fefa8 = v5594;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t565;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2413;
    *(uint8_t*)0x7fff001fef96 = v2414;
    *(uint8_t*)0x7fff001fef95 = v2415;
    *(uint8_t*)0x7fff001fef94 = v2416;
    *(uint8_t*)0x7fff001fef93 = v2417;
    *(uint8_t*)0x7fff001fef92 = v2418;
    *(uint8_t*)0x7fff001fef91 = v2419;
    *(uint8_t*)0x7fff001fef8f = v2402;
    *(uint8_t*)0x7fff001fef8e = v2403;
    *(uint8_t*)0x7fff001fef8d = v2404;
    *(uint8_t*)0x7fff001fef8c = v2405;
    *(uint8_t*)0x7fff001fef8b = v2406;
    *(uint8_t*)0x7fff001fef8a = v2407;
    *(uint8_t*)0x7fff001fef89 = v2408;
    *(uint128_t*)0x7fff001fef88 = v5655;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t566;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2334;
    *(uint8_t*)0x7fff001fef56 = v2335;
    *(uint8_t*)0x7fff001fef55 = v2336;
    *(uint8_t*)0x7fff001fef54 = v2337;
    *(uint8_t*)0x7fff001fef53 = v2338;
    *(uint8_t*)0x7fff001fef52 = v2339;
    *(uint8_t*)0x7fff001fef51 = v2340;
    *(uint8_t*)0x7fff001fef4f = v2315;
    *(uint8_t*)0x7fff001fef4e = v2316;
    *(uint8_t*)0x7fff001fef4d = v2317;
    *(uint8_t*)0x7fff001fef4c = v2318;
    *(uint8_t*)0x7fff001fef4b = v2319;
    *(uint8_t*)0x7fff001fef4a = v2320;
    *(uint8_t*)0x7fff001fef49 = v2321;
    *(uint128_t*)0x7fff001fef48 = v5776;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v5049;
    *(uint8_t*)0x7fff001feee6 = v5050;
    *(uint8_t*)0x7fff001feee5 = v5051;
    *(uint8_t*)0x7fff001feee4 = v5052;
    *(uint8_t*)0x7fff001feee3 = v5053;
    *(uint8_t*)0x7fff001feee2 = v5054;
    *(uint8_t*)0x7fff001feee1 = v5055;
    *(uint8_t*)0x7fff001feedf = v2179;
    *(uint8_t*)0x7fff001feede = v2180;
    *(uint8_t*)0x7fff001feedd = v2181;
    *(uint8_t*)0x7fff001feedc = v2182;
    *(uint8_t*)0x7fff001feedb = v2183;
    *(uint8_t*)0x7fff001feeda = v2184;
    *(uint8_t*)0x7fff001feed9 = v2185;
    *(uint128_t*)0x7fff001feed8 = v5987;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2187;
    *(uint8_t*)0x7fff001feed6 = v2188;
    *(uint8_t*)0x7fff001feed5 = v2189;
    *(uint8_t*)0x7fff001feed4 = v2190;
    *(uint8_t*)0x7fff001feed3 = v2191;
    *(uint8_t*)0x7fff001feed2 = v2192;
    *(uint8_t*)0x7fff001feed1 = v2193;
    *(uint8_t*)0x7fff001feecf = v2168;
    *(uint8_t*)0x7fff001feece = v2169;
    *(uint8_t*)0x7fff001feecd = v2170;
    *(uint8_t*)0x7fff001feecc = v2171;
    *(uint8_t*)0x7fff001feecb = v2172;
    *(uint8_t*)0x7fff001feeca = v2173;
    *(uint8_t*)0x7fff001feec9 = v2174;
    *(uint128_t*)0x7fff001feec8 = v6018;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t569;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2138;
    *(uint8_t*)0x7fff001feeb6 = v2139;
    *(uint8_t*)0x7fff001feeb5 = v2140;
    *(uint8_t*)0x7fff001feeb4 = v2141;
    *(uint8_t*)0x7fff001feeb3 = v2142;
    *(uint8_t*)0x7fff001feeb2 = v2143;
    *(uint8_t*)0x7fff001feeb1 = v2144;
    *(uint8_t*)0x7fff001feeaf = v5016;
    *(uint8_t*)0x7fff001feeae = v5017;
    *(uint8_t*)0x7fff001feead = v5018;
    *(uint8_t*)0x7fff001feeac = v5019;
    *(uint8_t*)0x7fff001feeab = v5020;
    *(uint8_t*)0x7fff001feeaa = v5021;
    *(uint8_t*)0x7fff001feea9 = v5022;
    *(uint128_t*)0x7fff001feea8 = v6079;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t570;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2116;
    *(uint8_t*)0x7fff001feea6 = v2117;
    *(uint8_t*)0x7fff001feea5 = v2118;
    *(uint8_t*)0x7fff001feea4 = v2119;
    *(uint8_t*)0x7fff001feea3 = v2120;
    *(uint8_t*)0x7fff001feea2 = v2121;
    *(uint8_t*)0x7fff001feea1 = v2122;
    *(uint8_t*)0x7fff001feea0 = v2123;
    *(uint8_t*)0x7fff001fee9f = v2097;
    *(uint8_t*)0x7fff001fee9e = v2098;
    *(uint8_t*)0x7fff001fee9d = v2099;
    *(uint8_t*)0x7fff001fee9c = v2100;
    *(uint8_t*)0x7fff001fee9b = v2101;
    *(uint8_t*)0x7fff001fee9a = v2102;
    *(uint8_t*)0x7fff001fee99 = v2103;
    *(uint128_t*)0x7fff001fee98 = v6110;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint128_t*)0x7fff001fee88 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t571;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v4945;
    *(uint8_t*)0x7fff001fee7e = v4946;
    *(uint8_t*)0x7fff001fee7d = v4947;
    *(uint8_t*)0x7fff001fee7c = v4948;
    *(uint8_t*)0x7fff001fee7b = v4949;
    *(uint8_t*)0x7fff001fee7a = v4950;
    *(uint8_t*)0x7fff001fee79 = v4951;
    *(uint128_t*)0x7fff001fee78 = v6171;

    // 0x182243d67: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t572;
    *(uint8_t*)0x7fff001fee7e = t573;
    *(uint8_t*)0x7fff001fee7d = t574;
    *(uint8_t*)0x7fff001fee7c = t575;
    *(uint8_t*)0x7fff001fee7b = t576;
    *(uint8_t*)0x7fff001fee7a = t577;
    *(uint8_t*)0x7fff001fee79 = t578;
    *(uint64_t*)0x7fff001fee78 = v6226;

    // 0x182243d78: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t579;
    *(uint8_t*)0x7fff001ff016 = t580;
    *(uint8_t*)0x7fff001ff015 = t581;
    *(uint8_t*)0x7fff001ff014 = t582;
    *(uint8_t*)0x7fff001ff013 = t583;
    *(uint8_t*)0x7fff001ff012 = t584;
    *(uint8_t*)0x7fff001ff011 = t585;
    *(uint64_t*)0x7fff001ff010 = v6247;

    // 0x1822c6c72: push rbp
    *(uint8_t*)0x7fff001fee67 = t586;
    *(uint8_t*)0x7fff001fee66 = t587;
    *(uint8_t*)0x7fff001fee65 = t588;
    *(uint8_t*)0x7fff001fee64 = t589;
    *(uint8_t*)0x7fff001fee63 = t590;
    *(uint8_t*)0x7fff001fee62 = t591;
    *(uint8_t*)0x7fff001fee61 = t592;
    *(uint64_t*)0x7fff001fee60 = v5382;

    // 0x1822c6c95: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v6203;

    // 0x1822c6cb2: cmp rbx, rdx
    *(bytes<0>*)<sym> = t593;

    // 0x1822c6cf9: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee5f = t594;
    *(uint8_t*)0x7fff001fee5e = t595;
    *(uint8_t*)0x7fff001fee5d = t596;
    *(uint8_t*)0x7fff001fee5c = t597;
    *(uint8_t*)0x7fff001fee5b = t598;
    *(uint8_t*)0x7fff001fee5a = t599;
    *(uint8_t*)0x7fff001fee59 = t600;
    *(uint64_t*)0x7fff001fee58 = v6414;

    // 0x1822c6d24: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t601;
    *(uint8_t*)0x7fff001fee56 = t602;
    *(uint8_t*)0x7fff001fee55 = t603;
    *(uint8_t*)0x7fff001fee54 = t604;
    *(uint8_t*)0x7fff001fee53 = t605;
    *(uint8_t*)0x7fff001fee52 = t606;
    *(uint8_t*)0x7fff001fee51 = t607;
    *(uint64_t*)0x7fff001fee50 = v6472;

    // 0x1822c6d42: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fede7 = t608;
    *(uint8_t*)0x7fff001fede6 = t609;
    *(uint8_t*)0x7fff001fede5 = t610;
    *(uint8_t*)0x7fff001fede4 = t611;
    *(uint8_t*)0x7fff001fede3 = t612;
    *(uint8_t*)0x7fff001fede2 = t613;
    *(uint8_t*)0x7fff001fede1 = t614;
    *(uint64_t*)0x7fff001fede0 = v6502;

    // 0x1822c6df7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001feddf = t615;
    *(uint8_t*)0x7fff001fedde = t616;
    *(uint8_t*)0x7fff001feddd = t617;
    *(uint8_t*)0x7fff001feddc = t618;
    *(uint8_t*)0x7fff001feddb = t619;
    *(uint8_t*)0x7fff001fedda = t620;
    *(uint8_t*)0x7fff001fedd9 = t621;
    *(uint64_t*)0x7fff001fedd8 = v6310;

    // 0x1822c6e71: cmp r10, rcx
    *(bytes<0>*)<sym> = t622;

    // 0x1822c6e7f: and edx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x1822c6f2c: mov r8d, r12d
    *(bytes<0>*)<sym> = t624;

    // 0x1822c6f2f: and r8d, eax
    *(bytes<0>*)<sym> = t625;

    // 0x1822c6f32: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedef = t626;
    *(uint8_t*)0x7fff001fedee = t627;
    *(uint8_t*)0x7fff001feded = t628;
    *(uint8_t*)0x7fff001fedec = t629;
    *(uint8_t*)0x7fff001fedeb = t630;
    *(uint8_t*)0x7fff001fedea = t631;
    *(uint8_t*)0x7fff001fede9 = t632;
    *(uint64_t*)0x7fff001fede8 = v7083;

    // 0x1822c6f8b: cmp r10, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x1822c6fba: movzx eax, al
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x1822c6fbd: and r10d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1822c6fc0: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedff = t637;
    *(uint8_t*)0x7fff001fedfe = t638;
    *(uint8_t*)0x7fff001fedfd = t639;
    *(uint8_t*)0x7fff001fedfc = t640;
    *(uint8_t*)0x7fff001fedfb = t641;
    *(uint8_t*)0x7fff001fedfa = t642;
    *(uint8_t*)0x7fff001fedf9 = t643;
    *(uint64_t*)0x7fff001fedf8 = v7255;

    // 0x1822c6fce: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedf7 = t644;
    *(uint8_t*)0x7fff001fedf6 = t645;
    *(uint8_t*)0x7fff001fedf5 = t646;
    *(uint8_t*)0x7fff001fedf4 = t647;
    *(uint8_t*)0x7fff001fedf3 = t648;
    *(uint8_t*)0x7fff001fedf2 = t649;
    *(uint8_t*)0x7fff001fedf1 = t650;
    *(uint64_t*)0x7fff001fedf0 = v7284;

    // 0x1822c6ff6: cmp r12, rax
    *(bytes<0>*)<sym> = t651;

    // 0x1822c70a6: mov ebx, r12d
    *(bytes<0>*)<sym> = t624;

    // 0x1822c70b8: movzx esi, bl
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1822c70bb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee07 = t654;
    *(uint8_t*)0x7fff001fee06 = t655;
    *(uint8_t*)0x7fff001fee05 = t656;
    *(uint8_t*)0x7fff001fee04 = t657;
    *(uint8_t*)0x7fff001fee03 = t658;
    *(uint8_t*)0x7fff001fee02 = t659;
    *(uint8_t*)0x7fff001fee01 = t660;
    *(uint64_t*)0x7fff001fee00 = v7563;

    // 0x1822c70d6: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee0f = t661;
    *(uint8_t*)0x7fff001fee0e = t662;
    *(uint8_t*)0x7fff001fee0d = t663;
    *(uint8_t*)0x7fff001fee0c = t664;
    *(uint8_t*)0x7fff001fee0b = t665;
    *(uint8_t*)0x7fff001fee0a = t666;
    *(uint8_t*)0x7fff001fee09 = t667;
    *(uint64_t*)0x7fff001fee08 = v6876;

    // 0x1822c710b: cmp r8, rax
    *(bytes<0>*)<sym> = t668;

    // 0x1822c7116: movzx eax, bl
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x1822c7119: and ecx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x1822c711e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = t672;
    *(uint8_t*)0x7fff001fee26 = t673;
    *(uint8_t*)0x7fff001fee25 = t674;
    *(uint8_t*)0x7fff001fee24 = t675;
    *(uint8_t*)0x7fff001fee23 = t676;
    *(uint8_t*)0x7fff001fee22 = t677;
    *(uint8_t*)0x7fff001fee21 = t678;
    *(uint64_t*)0x7fff001fee20 = v7686;

    // 0x1822c7154: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee47 = t679;
    *(uint8_t*)0x7fff001fee46 = t680;
    *(uint8_t*)0x7fff001fee45 = t681;
    *(uint8_t*)0x7fff001fee44 = t682;
    *(uint8_t*)0x7fff001fee43 = t683;
    *(uint8_t*)0x7fff001fee42 = t684;
    *(uint8_t*)0x7fff001fee41 = t685;
    *(uint64_t*)0x7fff001fee40 = v7354;

    // 0x1822c715e: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee3f = t686;
    *(uint8_t*)0x7fff001fee3e = t687;
    *(uint8_t*)0x7fff001fee3d = t688;
    *(uint8_t*)0x7fff001fee3c = t689;
    *(uint8_t*)0x7fff001fee3b = t690;
    *(uint8_t*)0x7fff001fee3a = t691;
    *(uint8_t*)0x7fff001fee39 = t692;
    *(uint64_t*)0x7fff001fee38 = v7580;

    // 0x1822c717d: cmp r12, rax
    *(bytes<0>*)<sym> = t693;

    // 0x1822c7183: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee37 = t694;
    *(uint8_t*)0x7fff001fee36 = t695;
    *(uint8_t*)0x7fff001fee35 = t696;
    *(uint8_t*)0x7fff001fee34 = t697;
    *(uint8_t*)0x7fff001fee33 = t698;
    *(uint8_t*)0x7fff001fee32 = t699;
    *(uint8_t*)0x7fff001fee31 = t700;
    *(uint64_t*)0x7fff001fee30 = v7077;

    // 0x1822c71bd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee4f = t701;
    *(uint8_t*)0x7fff001fee4e = t702;
    *(uint8_t*)0x7fff001fee4d = t703;
    *(uint8_t*)0x7fff001fee4c = t704;
    *(uint8_t*)0x7fff001fee4b = t705;
    *(uint8_t*)0x7fff001fee4a = t706;
    *(uint8_t*)0x7fff001fee49 = t707;
    *(uint64_t*)0x7fff001fee48 = v7887;

    // 0x1822c71c6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee2f = t708;
    *(uint8_t*)0x7fff001fee2e = t709;
    *(uint8_t*)0x7fff001fee2d = t710;
    *(uint8_t*)0x7fff001fee2c = t711;
    *(uint8_t*)0x7fff001fee2b = t712;
    *(uint8_t*)0x7fff001fee2a = t713;
    *(uint8_t*)0x7fff001fee29 = t714;
    *(uint64_t*)0x7fff001fee28 = v7900;

    // 0x1822c71d2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xbd;
    *(uint64_t*)0x7fff001fee18 = v7913;

    // 0x1822c71e4: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001fedd7 = t715;
    *(uint8_t*)0x7fff001fedd6 = t716;
    *(uint8_t*)0x7fff001fedd5 = t717;
    *(uint8_t*)0x7fff001fedd4 = t718;
    *(uint8_t*)0x7fff001fedd3 = t719;
    *(uint8_t*)0x7fff001fedd2 = t720;
    *(uint8_t*)0x7fff001fedd1 = t721;
    *(uint64_t*)0x7fff001fedd0 = v7928;

    // 0x1822c7267: mov edi, r10d
    *(bytes<0>*)<sym> = t722;

    // 0x1822c7281: movzx edi, dil
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x1822c7285: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee5f = t725;
    *(uint8_t*)0x7fff001fee5e = t726;
    *(uint8_t*)0x7fff001fee5d = t727;
    *(uint8_t*)0x7fff001fee5c = t728;
    *(uint8_t*)0x7fff001fee5b = t729;
    *(uint8_t*)0x7fff001fee5a = t730;
    *(uint8_t*)0x7fff001fee59 = t731;
    *(uint64_t*)0x7fff001fee58 = v8118;

    // 0x1822c72ca: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001fedd7 = t732;
    *(uint8_t*)0x7fff001fedd6 = t733;
    *(uint8_t*)0x7fff001fedd5 = t734;
    *(uint8_t*)0x7fff001fedd4 = t735;
    *(uint8_t*)0x7fff001fedd3 = t736;
    *(uint8_t*)0x7fff001fedd2 = t737;
    *(uint8_t*)0x7fff001fedd1 = t738;
    *(uint64_t*)0x7fff001fedd0 = v8188;

    // 0x1822c72e8: cmp r10, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x1822c72ef: movzx eax, al
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1822c72f2: and r8d, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1822c735d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t743;
    *(uint8_t*)0x7fff001fee56 = t744;
    *(uint8_t*)0x7fff001fee55 = t745;
    *(uint8_t*)0x7fff001fee54 = t746;
    *(uint8_t*)0x7fff001fee53 = t747;
    *(uint8_t*)0x7fff001fee52 = t748;
    *(uint8_t*)0x7fff001fee51 = t749;
    *(uint64_t*)0x7fff001fee50 = v8389;

    // 0x1822c73a1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t743;
    *(uint8_t*)0x7fff001fee7e = t744;
    *(uint8_t*)0x7fff001fee7d = t745;
    *(uint8_t*)0x7fff001fee7c = t746;
    *(uint8_t*)0x7fff001fee7b = t747;
    *(uint8_t*)0x7fff001fee7a = t748;
    *(uint8_t*)0x7fff001fee79 = t749;
    *(uint64_t*)0x7fff001fee78 = v8389;

    // 0x1822c73d1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001feeaf = t750;
    *(uint8_t*)0x7fff001feeae = t751;
    *(uint8_t*)0x7fff001feead = t752;
    *(uint8_t*)0x7fff001feeac = t753;
    *(uint8_t*)0x7fff001feeab = t754;
    *(uint8_t*)0x7fff001feeaa = t755;
    *(uint8_t*)0x7fff001feea9 = t756;
    *(uint64_t*)0x7fff001feea8 = v8540;

    // 0x1822c73e7: mov qword ptr [r12 + 0x68], rbx
    *(uint8_t*)0x7fff001feee7 = t757;
    *(uint8_t*)0x7fff001feee6 = t758;
    *(uint8_t*)0x7fff001feee5 = t759;
    *(uint8_t*)0x7fff001feee4 = t760;
    *(uint8_t*)0x7fff001feee3 = t761;
    *(uint8_t*)0x7fff001feee2 = t762;
    *(uint8_t*)0x7fff001feee1 = t763;
    *(uint64_t*)0x7fff001feee0 = v8573;

    // 0x1822c73ec: mov eax, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x1822c73f8: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefe7 = t765;
    *(uint8_t*)0x7fff001fefe6 = t766;
    *(uint8_t*)0x7fff001fefe5 = t767;
    *(uint8_t*)0x7fff001fefe4 = t768;
    *(uint8_t*)0x7fff001fefe3 = t769;
    *(uint8_t*)0x7fff001fefe2 = t770;
    *(uint8_t*)0x7fff001fefe1 = t771;
    *(uint64_t*)0x7fff001fefe0 = v8607;

    // 0x1822c740e: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001ff007 = t772;
    *(uint8_t*)0x7fff001ff006 = t773;
    *(uint8_t*)0x7fff001ff005 = t774;
    *(uint8_t*)0x7fff001ff004 = t775;
    *(uint8_t*)0x7fff001ff003 = t776;
    *(uint8_t*)0x7fff001ff002 = t777;
    *(uint8_t*)0x7fff001ff001 = t778;
    *(uint64_t*)0x7fff001ff000 = v8640;

    // 0x1822c7458: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001ff017 = t779;
    *(uint8_t*)0x7fff001ff016 = t780;
    *(uint8_t*)0x7fff001ff015 = t781;
    *(uint8_t*)0x7fff001ff014 = t782;
    *(uint8_t*)0x7fff001ff013 = t783;
    *(uint8_t*)0x7fff001ff012 = t784;
    *(uint8_t*)0x7fff001ff011 = t785;
    *(uint64_t*)0x7fff001ff010 = v8711;

    // 0x1822c7484: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t786;
    *(uint8_t*)0x7fff001ff01e = t787;
    *(uint8_t*)0x7fff001ff01d = t788;
    *(uint8_t*)0x7fff001ff01c = t789;
    *(uint8_t*)0x7fff001ff01b = t790;
    *(uint8_t*)0x7fff001ff01a = t791;
    *(uint8_t*)0x7fff001ff019 = t792;
    *(uint64_t*)0x7fff001ff018 = v8770;

    // 0x18221ad20: call 0x18221a20d
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x82;
    *(uint8_t*)0x7fff001fee72 = 0x21;
    *(uint8_t*)0x7fff001fee71 = 0xad;
    *(uint64_t*)0x7fff001fee70 = 0x18221ad25;
```
