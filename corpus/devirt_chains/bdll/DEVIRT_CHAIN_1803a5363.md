# Devirtualized pseudocode — chain bdll_1803a5363

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a5363` |
| seed | `0x4f4d593221aed019` |
| insns_emulated | `4000` |
| expected_insns | `995` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c8165` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3515 |
| raw mem_writes | 4136 |
| stmts after lifting | 7651 |
| constant-only writes before fold | 4956 |
| constant-only writes after fold  | 4956 |
| byte-stores coalesced | 411 |
| stmts killed by DCE | 3404 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x94d049bb133111eb
   rcx = 0x3
   rdx = 0x7fff001ff0a0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff360
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2918 ^ v2916)
    t2 = (v2920 * v2916)
    t3 = (v2931 >> 0x3c)
    t4 = (v2940 >> 0x20)
    t5 = (v2942 >> (zext<64>(extract<7:0>(v2933)) & 0x3f))
    t6 = (v2949 ^ v2927)
    t7 = (v2964 * v2916)
    t8 = (v2977 ^ v2975)
    t9 = (v2979 * v2975)
   t10 = (v2990 >> 0x3c)
   t11 = (v2999 >> 0x20)
   t12 = (v3001 >> (zext<64>(extract<7:0>(v2992)) & 0x3f))
   t13 = (v3008 ^ v2986)
   t14 = (v3015 * v2975)
   t15 = (v3022 ^ v2971)
   t16 = (v3035 ^ v3026)
   t17 = (v3046 ^ v3044)
   t18 = (v3059 * v3044)
   t19 = (v3070 >> 0x3c)
   t20 = (v3079 >> 0x20)
   t21 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t22 = (v3088 ^ v3066)
   t23 = (v3095 * v3044)
   t24 = (v3102 ^ v3033)
   t25 = (v3126 ^ v3106)
   t26 = (v3128 | v3037)
   t27 = concat(0x0, ((v3147 == 1) ? 0x1 : 0x0))
   t28 = (v3153 ^ v3151)
   t29 = (v3155 * v3151)
   t30 = (v3166 >> 0x3c)
   t31 = (v3175 >> 0x20)
   t32 = (v3177 >> (zext<64>(extract<7:0>(v3168)) & 0x3f))
   t33 = (v3184 ^ v3162)
   t34 = (v3191 * v3151)
   t35 = (v3198 ^ v3113)
   t36 = concat(0x0, ((v3217 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3242)
   t38 = (v3261 * v3243)
   t39 = (v3263 + v2234)
   t40 = (v3595 & v3593)
   t41 = (v3604 >> 0x29)
   t42 = (0x8 + v3286)
   t43 = (v3613 & v3593)
   t44 = zext<?>(v3630)
   t45 = zext<?>(v3633)
   t46 = (v3634 << 0x29)
   t47 = (v3615 + v3666)
   t48 = (v3674 + v3657)
   t49 = (v3682 - v3490)
   t50 = (v3702 - v3698)
   t51 = (v3718 + v3698)
   t52 = (v3748 - v3344)
   t53 = (v3758 + v3344)
   t54 = (v3796 + v3286)
   t55 = (v3804 - v3490)
   t56 = (v3818 - v3814)
   t57 = (v3834 + v3814)
   t58 = (0x10 + v3286)
   t59 = (v3875 & v3877)
   t60 = zext<?>(v3903)
   t61 = (v3904 << 0x29)
   t62 = (v3879 + v3921)
   t63 = (v3929 + v3912)
   t64 = (v3937 - v3490)
   t65 = (v3957 - v3953)
   t66 = (v3973 + v3953)
   t67 = (v3286 - v4001)
   t68 = (v4011 + v4001)
   t69 = (v3316 - v3490)
   t70 = (v4045 + v4038)
   t71 = (v4053 - v4063)
   t72 = (v4078 + v4070)
   t73 = (v4094 - v4088)
   t74 = (v4110 + v4102)
   t75 = (v4120 + v4088)
   t76 = (v3344 - v4148)
   t77 = (v4158 + v4148)
   t78 = (v4491 - v4498)
   t79 = (v4508 + v4500)
   t80 = (v4518 + v4498)
   t81 = (v4852 ^ v4850)
   t82 = (v4854 * v4850)
   t83 = (v4865 >> 0x3c)
   t84 = (v4874 >> 0x20)
   t85 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t86 = (v4883 ^ v4861)
   t87 = (v4917 * v4850)
   t88 = (v4928 ^ v3033)
   t89 = (v5137 + v4979)
   t90 = (v5139 * v3243)
   t91 = (v5171 - v5147)
   t92 = (v5181 + v5147)
   t93 = (v5379 - v5371)
   t94 = (v5389 + v5381)
   t95 = (v5605 - v5441)
   t96 = (v5809 - v5441)
   t97 = (v5827 + v5819)
   t98 = (v6051 - v6043)
   t99 = (v6285 - v5441)
  t100 = (v6319 + v6311)
  t101 = (v6043 + v3219)
  t102 = (v6345 + v6337)
  t103 = (v6378 + v4972)
  t104 = (v6380 * v6388)
  t105 = (v6405 - v6390)
  t106 = (v6415 + v6407)
  t107 = (v6442 * v6388)
  t108 = (v6448 + v6444)
  t109 = (v6444 - v6460)
  t110 = (v6483 + v6475)
  t111 = (v6542 ^ v3318)
  t112 = (v6586 * v6388)
  t113 = (v6550 + v6598)
  t114 = (v6613 - v6594)
  t115 = (v6621 + v6629)
  t116 = (v6594 + v6639)
  t117 = (v6582 - v6656)
  t118 = (v6568 + v6669)
  t119 = (v6704 - v6656)
  t120 = (v6724 + v6716)
  t121 = (v6580 - v6793)
  t122 = (v6807 + v6795)
  t123 = (v6822 + v6814)
  t124 = (v6834 + v6795)
  t125 = (v6841 - v6849)
  t126 = (v6861 + v6853)
  t127 = (v6793 + v6875)
  t128 = (v6755 - v6883)
  t129 = (v6906 + v6898)
  t130 = (v6922 - v6920)
  t131 = (v6932 + v6924)
  t132 = (v6995 + v6987)
  t133 = (v7030 + v7022)
  t134 = (v7064 - v6896)
  t135 = (v7109 - v6896)
  t136 = (v7111 - v7105)
  t137 = (v7142 - v6656)
  t138 = (v7152 * v7154)
  t139 = (v7154 + v7160)
  t140 = (v7156 + v7160)
  t141 = (v7162 + v7144)
  t142 = (v7164 + v7144)
  t143 = (v6896 + v7105)
  t144 = (v6896 * v7226)
  t145 = (v6920 + v7232)
  t146 = (v7255 - v7247)
  t147 = (v7265 - v6920)
  t148 = (v7297 + v7289)
  t149 = (v7326 + v7318)
  t150 = (v7351 + v7359)
  t151 = (v7228 - v7205)
  t152 = -(v7205)
  t153 = (v6594 + v6736)
  t154 = (v7560 + v6639)
  t155 = (v7600 + v7592)
  t156 = (v7679 * v3243)
  t157 = (v7677 - v7687)
  t158 = (v7701 + v7699)
  t159 = (v7687 + v6761)
  t160 = (v7723 + v7715)
  t161 = (v7725 + v7711)
  t162 = (v7754 + v7752)
  t163 = (v7790 + v7788)
  t164 = (v7840 + v3267)
  t165 = (v7892 + v7890)
  t166 = (v7894 + v6359)
  t167 = (v8112 * v8110)
  t168 = (v8118 >> 0x20)
  t169 = (v8127 >> 0x3c)
  t170 = (v8120 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t171 = (v9869 & v9856)
  t172 = (0x20 + v9142)
  t173 = (v9878 & v9856)
  t174 = (v9142 >> 0x25)
  t175 = zext<?>(v9913)
  t176 = (v9914 << 0x25)
  t177 = (v9922 + v9880)
  t178 = (v9929 + v9939)
  t179 = (v9947 - v9763)
  t180 = (v9955 + v9963)
  t181 = (v10649 + v10667)
  t182 = (v10669 & v10671)
  t183 = zext<?>(v10690)
  t184 = (v10709 + v10673)
  t185 = (v10717 + v10725)
  t186 = (v10735 << 0x25)
  t187 = (v10727 + v10737)
  t188 = (v11332 ^ v11328)
  t189 = (v11334 * v11328)
  t190 = (v11345 >> 0x3c)
  t191 = (v11354 >> 0x20)
  t192 = (v11356 >> (zext<64>(extract<7:0>(v11347)) & 0x3f))
  t193 = (v11363 ^ v11341)
  t194 = (v11381 * v11328)
  t195 = (v11394 ^ v11392)
  t196 = (v11396 * v11392)
  t197 = (v11407 >> 0x3c)
  t198 = (v11416 >> 0x20)
  t199 = (v11418 >> (zext<64>(extract<7:0>(v11409)) & 0x3f))
  t200 = (v11425 ^ v11403)
  t201 = (v11432 * v11392)
  t202 = (v11439 ^ v11388)
  t203 = concat(extract<63:8>(v11341), ((v11505 == 1) ? 0x1 : 0x0))
  t204 = (v11515 ^ v11513)
  t205 = (v11517 * v11513)
  t206 = (v11528 >> 0x3c)
  t207 = (v11537 >> 0x20)
  t208 = (v11539 >> (zext<64>(extract<7:0>(v11530)) & 0x3f))
  t209 = (v11546 ^ v11524)
  t210 = (v11553 * v11513)
  t211 = (v11560 ^ v11388)
  t212 = concat(0x0, ((v11579 == 1) ? 0x1 : 0x0))
  t213 = (v11589 ^ v11587)
  t214 = (v11593 * v11587)
  t215 = (v11604 >> 0x3c)
  t216 = (v11613 >> 0x20)
  t217 = (v11615 >> (zext<64>(extract<7:0>(v11606)) & 0x3f))
  t218 = (v11622 ^ v11600)
  t219 = (v11629 * v11587)
  t220 = (v11636 ^ v11388)
  t221 = concat(0x3154d14aba346e, ((v11655 == 1) ? 0x1 : 0x0))
  t222 = (v11665 ^ v11663)
  t223 = (v11667 * v11663)
  t224 = (v11678 >> 0x3c)
  t225 = (v11687 >> 0x20)
  t226 = (v11689 >> (zext<64>(extract<7:0>(v11680)) & 0x3f))
  t227 = (v11696 ^ v11674)
  t228 = (v11703 * v11663)
  t229 = (v11710 ^ v11388)
  t230 = (v11748 * v9116)
  t231 = (v11756 ^ v11754)
  t232 = (v11758 * v11754)
  t233 = (v11769 >> 0x3c)
  t234 = (v11778 >> 0x20)
  t235 = (v11780 >> (zext<64>(extract<7:0>(v11771)) & 0x3f))
  t236 = (v11794 + v11740)
  t237 = (v11787 ^ v11765)
  t238 = (v11804 * v11754)
  t239 = (v11817 ^ v11815)
  t240 = (v11819 * v11815)
  t241 = (v11830 >> 0x3c)
  t242 = (v11839 >> 0x20)
  t243 = (v11841 >> (zext<64>(extract<7:0>(v11832)) & 0x3f))
  t244 = (v11848 ^ v11826)
  t245 = (v11855 * v11815)
  t246 = concat(0x0, (((v11579 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)))
  t247 = concat(0x0, ((((v11579 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)) & ((v11655 == 1) ? 0x1 : 0x0)))
  t248 = zext<?>(v11881)
  t249 = (v11862 ^ v11811)
  t250 = (v11913 ^ v11906)
  t251 = concat(0x3154d14aba346e, ((v11920 == 0) ? 0x1 : 0x0))
  t252 = (v11941 ^ v11939)
  t253 = (v11943 * v11939)
  t254 = (v11954 >> 0x3c)
  t255 = (v11963 >> 0x20)
  t256 = (v11965 >> (zext<64>(extract<7:0>(v11956)) & 0x3f))
  t257 = (v11972 ^ v11950)
  t258 = (v11979 * v11939)
  t259 = (v11986 ^ v11811)
  t260 = (v11997 ^ v11990)
  t261 = concat(extract<63:8>(v11950), ((v12004 == 0) ? 0x1 : 0x0))
  t262 = (v11750 ^ v12023)
  t263 = (v12025 * v12023)
  t264 = (v12036 >> 0x3c)
  t265 = (v12045 >> 0x20)
  t266 = (v12047 >> (zext<64>(extract<7:0>(v12038)) & 0x3f))
  t267 = (v12054 ^ v12032)
  t268 = (v12061 * v12023)
  t269 = (v12068 ^ v11811)
  t270 = concat(extract<63:8>(v11950), (((v12004 == 0) ? 0x1 : 0x0) | ((v11920 == 0) ? 0x1 : 0x0)))
  t271 = concat(0x0, ((v12101 == 1) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v11341), ((v12101 == 0) ? 0x1 : 0x0))
  t273 = concat(extract<63:8>(v11950), ((((v12004 == 0) ? 0x1 : 0x0) | ((v11920 == 0) ? 0x1 : 0x0)) | ((v12101 == 0) ? 0x1 : 0x0)))
  t274 = zext<?>(v12242)
  t275 = concat(extract<63:8>(v11990), 0x1)
  t276 = (v12613 ^ v12609)
  t277 = (v12615 * v12609)
  t278 = (v12626 >> 0x3c)
  t279 = (v12635 >> 0x20)
  t280 = (v12637 >> (zext<64>(extract<7:0>(v12628)) & 0x3f))
  t281 = (v12644 ^ v12622)
  t282 = (v12661 * v12609)
  t283 = (v12672 ^ v12674)
  t284 = (v12676 * v12674)
  t285 = (v12687 >> 0x3c)
  t286 = (v12696 >> 0x20)
  t287 = (v12698 >> (zext<64>(extract<7:0>(v12689)) & 0x3f))
  t288 = (v12705 ^ v12683)
  t289 = (v12712 * v12674)
  t290 = (v12719 ^ v12668)
  t291 = (v12820 ^ v12818)
  t292 = (v12822 * v12818)
  t293 = (v12833 >> 0x3c)
  t294 = (v12842 >> 0x20)
  t295 = (v12844 >> (zext<64>(extract<7:0>(v12835)) & 0x3f))
  t296 = (v12851 ^ v12829)
  t297 = (v12858 * v12818)
  t298 = (v12865 ^ v12668)
  t299 = (v12892 ^ v12890)
  t300 = (v12894 * v12890)
  t301 = (v12905 >> 0x3c)
  t302 = (v12914 >> 0x20)
  t303 = (v12916 >> (zext<64>(extract<7:0>(v12907)) & 0x3f))
  t304 = (v12923 ^ v12901)
  t305 = (v12930 * v12890)
  t306 = (v12937 ^ v12668)
  t307 = concat(extract<63:8>(v12941), ((v12956 == 1) ? 0x1 : 0x0))
  t308 = (v12962 ^ v12960)
  t309 = (v12964 * v12960)
  t310 = (v12975 >> 0x3c)
  t311 = (v12984 >> 0x20)
  t312 = (v12986 >> (zext<64>(extract<7:0>(v12977)) & 0x3f))
  t313 = (v12993 ^ v12971)
  t314 = (v13017 * v12960)
  t315 = (v13024 ^ v12668)
  t316 = (v13067 + v13059)
  t317 = concat(0xce104712387dc3, ((v12884 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v13095)
  t319 = concat(extract<63:8>(v12971), ((v12812 == 1) ? 0x1 : 0x0))
  t320 = concat(extract<63:8>(v13096), (((v12884 == 1) ? 0x1 : 0x0) & ((v12812 == 1) ? 0x1 : 0x0)))
  t321 = concat(extract<63:8>(v13096), ((((v12884 == 1) ? 0x1 : 0x0) & ((v12812 == 1) ? 0x1 : 0x0)) & ((v12956 == 1) ? 0x1 : 0x0)))
  t322 = zext<?>(v13115)
  t323 = (v13247 * v13249)
  t324 = (v13251 - v13255)
  t325 = (v13267 + v13255)
  t326 = (v13279 * v13271)
  t327 = (v13285 * v13271)
  t328 = (v13281 - v13249)
  t329 = (v13287 - v13249)
  t330 = concat(extract<63:8>(v12941), (((v12956 == 1) ? 0x1 : 0x0) & ((v12884 == 1) ? 0x1 : 0x0)))
  t331 = concat(extract<63:8>(v12941), ((((v12956 == 1) ? 0x1 : 0x0) & ((v12884 == 1) ? 0x1 : 0x0)) & ((v12812 == 1) ? 0x1 : 0x0)))
  t332 = zext<?>(v13420)
  t333 = concat(0x0, ((v11655 == 1) ? 0x1 : 0x0))
  t334 = concat(0x0, (((v11655 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)))
  t335 = concat(0x0, ((((v11655 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)) & ((v11579 == 1) ? 0x1 : 0x0)))
  t336 = zext<?>(v13479)
  t337 = concat(0x0, ((v12004 == 0) ? 0x1 : 0x0))
  t338 = concat(0x0, (((v12004 == 0) ? 0x1 : 0x0) | ((v12101 == 0) ? 0x1 : 0x0)))
  t339 = concat(0x0, ((((v12004 == 0) ? 0x1 : 0x0) | ((v12101 == 0) ? 0x1 : 0x0)) | ((v11920 == 0) ? 0x1 : 0x0)))
  t340 = (v13699 | v11915)
  t341 = concat(0x0, ((v13706 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v13712)
  t343 = (v13724 | v13713)
  t344 = (v13745 * v13738)
  t345 = (v13751 + v13747)
  t346 = (v13753 * v9116)
  t347 = zext<?>(v13810)
  t348 = zext<?>(v13945)
  t349 = (v13955 * v13802)
  t350 = (v14292 * v13738)
  t351 = (v14300 + v14282)
  t352 = (v14387 + v11714)
  t353 = (v14427 + v14419)
  t354 = zext<?>(v14839)
  t355 = zext<?>(v15230)
  t356 = zext<?>(v15291)
  t357 = zext<?>(v15352)
  t358 = zext<?>(v15383)
  t359 = zext<?>(v15504)
  t360 = (v19602 ^ v19598)
  t361 = (v19604 * v19598)
  t362 = (v19615 >> 0x3c)
  t363 = (v19624 >> 0x20)
  t364 = (v19626 >> (zext<64>(extract<7:0>(v19617)) & 0x3f))
  t365 = (v19633 ^ v19611)
  t366 = (v19654 * v19598)
  t367 = (v19667 ^ v19665)
  t368 = (v19671 * v19665)
  t369 = (v19682 >> 0x3c)
  t370 = (v19691 >> 0x20)
  t371 = (v19693 >> (zext<64>(extract<7:0>(v19684)) & 0x3f))
  t372 = (v19700 ^ v19678)
  t373 = (v19707 * v19665)
  t374 = (v19714 ^ v19661)
  t375 = (v19727 ^ v19725)
  t376 = (v19729 * v19725)
  t377 = (v19740 >> 0x3c)
  t378 = (v19749 >> 0x20)
  t379 = (v19751 >> (zext<64>(extract<7:0>(v19742)) & 0x3f))
  t380 = (v19765 + v19718)
  t381 = (v19758 ^ v19736)
  t382 = (v19775 * v19725)
  t383 = (v19782 ^ v19661)
  t384 = (v19795 ^ v19793)
  t385 = (v19797 * v19793)
  t386 = (v19808 >> 0x3c)
  t387 = (v19817 >> 0x20)
  t388 = (v19819 >> (zext<64>(extract<7:0>(v19810)) & 0x3f))
  t389 = (v19833 ^ v19786)
  t390 = (v19826 ^ v19804)
  t391 = (v19842 * v19793)
  t392 = (v19849 ^ v19661)
  t393 = (v19860 ^ v19853)
  t394 = (v19862 | v19835)
  t395 = concat(0x0, ((v19913 == 1) ? 0x1 : 0x0))
  t396 = (v19919 ^ v19917)
  t397 = (v19921 * v19917)
  t398 = (v19932 >> 0x3c)
  t399 = (v19941 >> 0x20)
  t400 = (v19943 >> (zext<64>(extract<7:0>(v19934)) & 0x3f))
  t401 = (v19950 ^ v19928)
  t402 = (v19957 * v19917)
  t403 = (v19964 ^ v19661)
  t404 = concat(0x0, ((v19983 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v19989)
  t406 = (v19767 * v19997)
  t407 = (v20297 - v20271)
  t408 = (v20307 + v20271)
  t409 = (v20393 - v20400)
  t410 = (v20416 + v20408)
  t411 = (v20458 - v20430)
  t412 = -(v20496)
  t413 = (v21162 - v21164)
  t414 = (v21214 + v21166)
  t415 = (v21471 + v21479)
  t416 = (v21520 - v21164)
  t417 = (v21565 + v21557)
  t418 = (v21575 + v15731)
  t419 = (v22175 - v22159)
  t420 = (v22230 + v22159)
  t421 = -(v22255)
  t422 = (v22265 + v22255)
  t423 = (v22277 - v22269)
  t424 = -(v22269)
  t425 = (0x524c0 + (v23341 + v23343))
  t426 = (v23691 * v23693)
  t427 = (v23699 + v23695)
  t428 = (v23695 - v23709)
  t429 = (v23713 + v23721)
  t430 = (v23729 + v23341)
  t431 = (v23869 * v23693)
  t432 = (v23721 + v23875)
  t433 = (v23895 + v23341)
  t434 = (v23871 + v15899)
  t435 = (v23915 + v23709)
  t436 = (v23963 + v23955)
  t437 = (v23965 + v23345)
  t438 = extract<63:56>(v2059)
  t439 = extract<55:48>(v2059)
  t440 = extract<47:40>(v2059)
  t441 = extract<39:32>(v2059)
  t442 = extract<31:24>(v2059)
  t443 = extract<23:16>(v2059)
  t444 = extract<15:8>(v2059)
  t445 = extract<63:56>(v2050)
  t446 = extract<55:48>(v2050)
  t447 = extract<47:40>(v2050)
  t448 = extract<39:32>(v2050)
  t449 = extract<31:24>(v2050)
  t450 = extract<23:16>(v2050)
  t451 = extract<15:8>(v2050)
  t452 = extract<63:56>(v2056)
  t453 = extract<55:48>(v2056)
  t454 = extract<47:40>(v2056)
  t455 = extract<39:32>(v2056)
  t456 = extract<31:24>(v2056)
  t457 = extract<23:16>(v2056)
  t458 = extract<15:8>(v2056)
  t459 = extract<63:56>(v2048)
  t460 = extract<55:48>(v2048)
  t461 = extract<47:40>(v2048)
  t462 = extract<39:32>(v2048)
  t463 = extract<31:24>(v2048)
  t464 = extract<23:16>(v2048)
  t465 = extract<15:8>(v2048)
  t466 = extract<63:56>(v2049)
  t467 = extract<55:48>(v2049)
  t468 = extract<47:40>(v2049)
  t469 = extract<39:32>(v2049)
  t470 = extract<31:24>(v2049)
  t471 = extract<23:16>(v2049)
  t472 = extract<15:8>(v2049)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2054)
  t481 = extract<55:48>(v2054)
  t482 = extract<47:40>(v2054)
  t483 = extract<39:32>(v2054)
  t484 = extract<31:24>(v2054)
  t485 = extract<23:16>(v2054)
  t486 = extract<15:8>(v2054)
  t487 = extract<63:56>(v2051)
  t488 = extract<55:48>(v2051)
  t489 = extract<47:40>(v2051)
  t490 = extract<39:32>(v2051)
  t491 = extract<31:24>(v2051)
  t492 = extract<23:16>(v2051)
  t493 = extract<15:8>(v2051)
  t494 = extract<63:56>(v2247)
  t495 = extract<55:48>(v2247)
  t496 = extract<47:40>(v2247)
  t497 = extract<39:32>(v2247)
  t498 = extract<31:24>(v2247)
  t499 = extract<23:16>(v2247)
  t500 = extract<15:8>(v2247)
  t501 = extract<63:56>(v2058)
  t502 = extract<55:48>(v2058)
  t503 = extract<47:40>(v2058)
  t504 = extract<39:32>(v2058)
  t505 = extract<31:24>(v2058)
  t506 = extract<23:16>(v2058)
  t507 = extract<15:8>(v2058)
  t508 = extract<63:56>(v2053)
  t509 = extract<55:48>(v2053)
  t510 = extract<47:40>(v2053)
  t511 = extract<39:32>(v2053)
  t512 = extract<31:24>(v2053)
  t513 = extract<23:16>(v2053)
  t514 = extract<15:8>(v2053)
  t515 = extract<63:56>(v2057)
  t516 = extract<55:48>(v2057)
  t517 = extract<47:40>(v2057)
  t518 = extract<39:32>(v2057)
  t519 = extract<31:24>(v2057)
  t520 = extract<23:16>(v2057)
  t521 = extract<15:8>(v2057)
  t522 = extract<63:56>(v2792)
  t523 = extract<55:48>(v2792)
  t524 = extract<47:40>(v2792)
  t525 = extract<39:32>(v2792)
  t526 = extract<31:24>(v2792)
  t527 = extract<23:16>(v2792)
  t528 = extract<15:8>(v2792)
  t529 = extract<63:56>(v3033)
  t530 = extract<55:48>(v3033)
  t531 = extract<47:40>(v3033)
  t532 = extract<39:32>(v3033)
  t533 = extract<31:24>(v3033)
  t534 = extract<23:16>(v3033)
  t535 = extract<15:8>(v3033)
  t536 = (v3202 - v3209)
  t537 = (extract<31:0>(v3240) & extract<31:0>(v3149))
  t538 = extract<63:56>(v3243)
  t539 = extract<55:48>(v3243)
  t540 = extract<47:40>(v3243)
  t541 = extract<39:32>(v3243)
  t542 = extract<31:24>(v3242)
  t543 = extract<23:16>(v3242)
  t544 = extract<15:8>(v3242)
  t545 = extract<63:56>(v3267)
  t546 = extract<55:48>(v3267)
  t547 = extract<47:40>(v3267)
  t548 = extract<39:32>(v3267)
  t549 = extract<31:24>(v3267)
  t550 = extract<23:16>(v3267)
  t551 = extract<15:8>(v3267)
  t552 = extract<63:56>(v3288)
  t553 = extract<55:48>(v3288)
  t554 = extract<47:40>(v3288)
  t555 = extract<39:32>(v3288)
  t556 = extract<31:24>(v3288)
  t557 = extract<23:16>(v3288)
  t558 = extract<15:8>(v3288)
  t559 = extract<63:56>(v3301)
  t560 = extract<55:48>(v3301)
  t561 = extract<47:40>(v3301)
  t562 = extract<39:32>(v3301)
  t563 = extract<31:24>(v3301)
  t564 = extract<23:16>(v3301)
  t565 = extract<15:8>(v3301)
  t566 = extract<63:56>(v3318)
  t567 = extract<55:48>(v3318)
  t568 = extract<47:40>(v3318)
  t569 = extract<39:32>(v3318)
  t570 = extract<31:24>(v3318)
  t571 = extract<23:16>(v3318)
  t572 = extract<15:8>(v3318)
  t573 = extract<63:56>(v3361)
  t574 = extract<55:48>(v3361)
  t575 = extract<47:40>(v3361)
  t576 = extract<39:32>(v3361)
  t577 = extract<31:24>(v3361)
  t578 = extract<23:16>(v3361)
  t579 = extract<15:8>(v3361)
  t580 = extract<63:56>(v3314)
  t581 = extract<55:48>(v3314)
  t582 = extract<47:40>(v3314)
  t583 = extract<39:32>(v3314)
  t584 = extract<31:24>(v3314)
  t585 = extract<23:16>(v3314)
  t586 = extract<15:8>(v3314)
  t587 = extract<63:56>(v3316)
  t588 = extract<55:48>(v3316)
  t589 = extract<47:40>(v3316)
  t590 = extract<39:32>(v3316)
  t591 = extract<31:24>(v3316)
  t592 = extract<23:16>(v3316)
  t593 = extract<15:8>(v3316)
  t594 = extract<63:56>(v3346)
  t595 = extract<55:48>(v3346)
  t596 = extract<47:40>(v3346)
  t597 = extract<39:32>(v3346)
  t598 = extract<31:24>(v3346)
  t599 = extract<23:16>(v3346)
  t600 = extract<15:8>(v3346)
  t601 = (v3615 - 0x8)
  t602 = extract<31:0>(v3606)
  t603 = (v3630 + zext<?>(v3624))
  t604 = extract<63:56>(v3762)
  t605 = extract<55:48>(v3762)
  t606 = extract<47:40>(v3762)
  t607 = extract<39:32>(v3762)
  t608 = extract<31:24>(v3762)
  t609 = extract<23:16>(v3762)
  t610 = extract<15:8>(v3762)
  t611 = extract<63:56>(v3286)
  t612 = extract<55:48>(v3286)
  t613 = extract<47:40>(v3286)
  t614 = extract<39:32>(v3286)
  t615 = extract<31:24>(v3286)
  t616 = extract<23:16>(v3286)
  t617 = extract<15:8>(v3286)
  t618 = (v3879 - v3597)
  t619 = (extract<31:0>(v3606) + zext<?>(v3897))
  t620 = extract<63:56>(v4015)
  t621 = extract<55:48>(v4015)
  t622 = extract<47:40>(v4015)
  t623 = extract<39:32>(v4015)
  t624 = extract<31:24>(v4015)
  t625 = extract<23:16>(v4015)
  t626 = extract<15:8>(v4015)
  t627 = extract<63:56>(v4162)
  t628 = extract<55:48>(v4162)
  t629 = extract<47:40>(v4162)
  t630 = extract<39:32>(v4162)
  t631 = extract<31:24>(v4162)
  t632 = extract<23:16>(v4162)
  t633 = extract<15:8>(v4162)
  t634 = extract<63:56>(v4522)
  t635 = extract<55:48>(v4522)
  t636 = extract<47:40>(v4522)
  t637 = extract<39:32>(v4522)
  t638 = extract<31:24>(v4522)
  t639 = extract<23:16>(v4522)
  t640 = extract<15:8>(v4522)
  t641 = extract<63:56>(v4972)
  t642 = extract<55:48>(v4972)
  t643 = extract<47:40>(v4972)
  t644 = extract<39:32>(v4972)
  t645 = extract<31:24>(v4972)
  t646 = extract<23:16>(v4972)
  t647 = extract<15:8>(v4972)
  t648 = extract<63:56>(v6359)
  t649 = extract<55:48>(v6359)
  t650 = extract<47:40>(v6359)
  t651 = extract<39:32>(v6359)
  t652 = extract<31:24>(v6359)
  t653 = extract<23:16>(v6359)
  t654 = extract<15:8>(v6359)
  t655 = extract<63:56>(v6390)
  t656 = extract<55:48>(v6390)
  t657 = extract<47:40>(v6390)
  t658 = extract<39:32>(v6390)
  t659 = extract<31:24>(v6390)
  t660 = extract<23:16>(v6390)
  t661 = extract<15:8>(v6390)
  t662 = extract<63:56>(v6460)
  t663 = extract<55:48>(v6460)
  t664 = extract<47:40>(v6460)
  t665 = extract<39:32>(v6460)
  t666 = extract<31:24>(v6460)
  t667 = extract<23:16>(v6460)
  t668 = extract<15:8>(v6460)
  t669 = extract<63:56>(v6656)
  t670 = extract<55:48>(v6656)
  t671 = extract<47:40>(v6656)
  t672 = extract<39:32>(v6656)
  t673 = extract<31:24>(v6656)
  t674 = extract<23:16>(v6656)
  t675 = extract<15:8>(v6656)
  t676 = extract<63:56>(v6883)
  t677 = extract<55:48>(v6883)
  t678 = extract<47:40>(v6883)
  t679 = extract<39:32>(v6883)
  t680 = extract<31:24>(v6883)
  t681 = extract<23:16>(v6883)
  t682 = extract<15:8>(v6883)
  t683 = extract<63:56>(v7066)
  t684 = extract<55:48>(v7066)
  t685 = extract<47:40>(v7066)
  t686 = extract<39:32>(v7066)
  t687 = extract<31:24>(v7066)
  t688 = extract<23:16>(v7066)
  t689 = extract<15:8>(v7066)
  t690 = extract<63:56>(v7213)
  t691 = extract<55:48>(v7213)
  t692 = extract<47:40>(v7213)
  t693 = extract<39:32>(v7213)
  t694 = extract<31:24>(v7213)
  t695 = extract<23:16>(v7213)
  t696 = extract<15:8>(v7213)
  t697 = extract<63:56>(v7299)
  t698 = extract<55:48>(v7299)
  t699 = extract<47:40>(v7299)
  t700 = extract<39:32>(v7299)
  t701 = extract<31:24>(v7299)
  t702 = extract<23:16>(v7299)
  t703 = extract<15:8>(v7299)
  t704 = extract<63:56>(v7536)
  t705 = extract<55:48>(v7536)
  t706 = extract<47:40>(v7536)
  t707 = extract<39:32>(v7536)
  t708 = extract<31:24>(v7536)
  t709 = extract<23:16>(v7536)
  t710 = extract<15:8>(v7536)
  t711 = extract<63:56>(v7526)
  t712 = extract<55:48>(v7526)
  t713 = extract<47:40>(v7526)
  t714 = extract<39:32>(v7526)
  t715 = extract<31:24>(v7526)
  t716 = extract<23:16>(v7526)
  t717 = extract<15:8>(v7526)
  t718 = extract<63:56>(v7610)
  t719 = extract<55:48>(v7610)
  t720 = extract<47:40>(v7610)
  t721 = extract<39:32>(v7610)
  t722 = extract<31:24>(v7610)
  t723 = extract<23:16>(v7610)
  t724 = extract<15:8>(v7610)
  t725 = extract<63:56>(v7639)
  t726 = extract<55:48>(v7639)
  t727 = extract<47:40>(v7639)
  t728 = extract<39:32>(v7639)
  t729 = extract<31:24>(v7639)
  t730 = extract<23:16>(v7639)
  t731 = extract<15:8>(v7639)
  t732 = extract<63:56>(v7733)
  t733 = extract<55:48>(v7733)
  t734 = extract<47:40>(v7733)
  t735 = extract<39:32>(v7733)
  t736 = extract<31:24>(v7733)
  t737 = extract<23:16>(v7733)
  t738 = extract<15:8>(v7733)
  t739 = extract<63:56>(v7800)
  t740 = extract<55:48>(v7800)
  t741 = extract<47:40>(v7800)
  t742 = extract<39:32>(v7800)
  t743 = extract<31:24>(v7800)
  t744 = extract<23:16>(v7800)
  t745 = extract<15:8>(v7800)
  t746 = extract<63:56>(v7960)
  t747 = extract<55:48>(v7960)
  t748 = extract<47:40>(v7960)
  t749 = extract<39:32>(v7960)
  t750 = extract<31:24>(v7960)
  t751 = extract<23:16>(v7960)
  t752 = extract<15:8>(v7960)
  t753 = extract<63:56>(v7964)
  t754 = extract<55:48>(v7964)
  t755 = extract<47:40>(v7964)
  t756 = extract<39:32>(v7964)
  t757 = extract<31:24>(v7964)
  t758 = extract<23:16>(v7964)
  t759 = extract<15:8>(v7964)
  t760 = extract<63:56>(v7984)
  t761 = extract<55:48>(v7984)
  t762 = extract<47:40>(v7984)
  t763 = extract<39:32>(v7984)
  t764 = extract<31:24>(v7984)
  t765 = extract<23:16>(v7984)
  t766 = extract<15:8>(v7984)
  t767 = extract<63:56>(v7980)
  t768 = extract<55:48>(v7980)
  t769 = extract<47:40>(v7980)
  t770 = extract<39:32>(v7980)
  t771 = extract<31:24>(v7980)
  t772 = extract<23:16>(v7980)
  t773 = extract<15:8>(v7980)
  t774 = extract<63:56>(v7938)
  t775 = extract<55:48>(v7938)
  t776 = extract<47:40>(v7938)
  t777 = extract<39:32>(v7938)
  t778 = extract<31:24>(v7938)
  t779 = extract<23:16>(v7938)
  t780 = extract<15:8>(v7938)
  t781 = extract<63:56>(v7972)
  t782 = extract<55:48>(v7972)
  t783 = extract<47:40>(v7972)
  t784 = extract<39:32>(v7972)
  t785 = extract<31:24>(v7972)
  t786 = extract<23:16>(v7972)
  t787 = extract<15:8>(v7972)
  t788 = extract<63:56>(v8165)
  t789 = extract<55:48>(v8165)
  t790 = extract<47:40>(v8165)
  t791 = extract<39:32>(v8165)
  t792 = extract<31:24>(v8165)
  t793 = extract<23:16>(v8165)
  t794 = extract<15:8>(v8165)
  t795 = extract<63:56>(v8136)
  t796 = extract<55:48>(v8136)
  t797 = extract<47:40>(v8136)
  t798 = extract<39:32>(v8136)
  t799 = extract<31:24>(v8136)
  t800 = extract<23:16>(v8136)
  t801 = extract<15:8>(v8136)
  t802 = extract<63:56>(v8162)
  t803 = extract<55:48>(v8162)
  t804 = extract<47:40>(v8162)
  t805 = extract<39:32>(v8162)
  t806 = extract<31:24>(v8162)
  t807 = extract<23:16>(v8162)
  t808 = extract<15:8>(v8162)
  t809 = extract<63:56>(v8129)
  t810 = extract<55:48>(v8129)
  t811 = extract<47:40>(v8129)
  t812 = extract<39:32>(v8129)
  t813 = extract<31:24>(v8129)
  t814 = extract<23:16>(v8129)
  t815 = extract<15:8>(v8129)
  t816 = extract<63:56>(v7954)
  t817 = extract<55:48>(v7954)
  t818 = extract<47:40>(v7954)
  t819 = extract<39:32>(v7954)
  t820 = extract<31:24>(v7954)
  t821 = extract<23:16>(v7954)
  t822 = extract<15:8>(v7954)
  t823 = extract<63:56>(v8180)
  t824 = extract<55:48>(v8180)
  t825 = extract<47:40>(v8180)
  t826 = extract<39:32>(v8180)
  t827 = extract<31:24>(v8180)
  t828 = extract<23:16>(v8180)
  t829 = extract<15:8>(v8180)
  t830 = extract<63:56>(v8177)
  t831 = extract<55:48>(v8177)
  t832 = extract<47:40>(v8177)
  t833 = extract<39:32>(v8177)
  t834 = extract<31:24>(v8177)
  t835 = extract<23:16>(v8177)
  t836 = extract<15:8>(v8177)
  t837 = extract<63:56>(v7966)
  t838 = extract<55:48>(v7966)
  t839 = extract<47:40>(v7966)
  t840 = extract<39:32>(v7966)
  t841 = extract<31:24>(v7966)
  t842 = extract<23:16>(v7966)
  t843 = extract<15:8>(v7966)
  t844 = extract<63:56>(v8372)
  t845 = extract<55:48>(v8372)
  t846 = extract<47:40>(v8372)
  t847 = extract<39:32>(v8372)
  t848 = extract<31:24>(v8372)
  t849 = extract<23:16>(v8372)
  t850 = extract<15:8>(v8372)
  t851 = extract<63:56>(v8168)
  t852 = extract<55:48>(v8168)
  t853 = extract<47:40>(v8168)
  t854 = extract<39:32>(v8168)
  t855 = extract<31:24>(v8168)
  t856 = extract<23:16>(v8168)
  t857 = extract<15:8>(v8168)
  t858 = extract<63:56>(v8174)
  t859 = extract<55:48>(v8174)
  t860 = extract<47:40>(v8174)
  t861 = extract<39:32>(v8174)
  t862 = extract<31:24>(v8174)
  t863 = extract<23:16>(v8174)
  t864 = extract<15:8>(v8174)
  t865 = extract<63:56>(v7994)
  t866 = extract<55:48>(v7994)
  t867 = extract<47:40>(v7994)
  t868 = extract<39:32>(v7994)
  t869 = extract<31:24>(v7994)
  t870 = extract<23:16>(v7994)
  t871 = extract<15:8>(v7994)
  t872 = extract<63:56>(v8930)
  t873 = extract<55:48>(v8930)
  t874 = extract<47:40>(v8930)
  t875 = extract<39:32>(v8930)
  t876 = extract<31:24>(v8930)
  t877 = extract<23:16>(v8930)
  t878 = extract<15:8>(v8930)
  t879 = extract<63:56>(v8943)
  t880 = extract<55:48>(v8943)
  t881 = extract<47:40>(v8943)
  t882 = extract<39:32>(v8943)
  t883 = extract<31:24>(v8943)
  t884 = extract<23:16>(v8943)
  t885 = extract<15:8>(v8943)
  t886 = extract<63:56>(v9116)
  t887 = extract<55:48>(v9116)
  t888 = extract<47:40>(v9116)
  t889 = extract<39:32>(v9116)
  t890 = extract<31:24>(v9116)
  t891 = extract<23:16>(v9116)
  t892 = extract<15:8>(v9116)
  t893 = extract<63:56>(v9129)
  t894 = extract<55:48>(v9129)
  t895 = extract<47:40>(v9129)
  t896 = extract<39:32>(v9129)
  t897 = extract<31:24>(v9129)
  t898 = extract<23:16>(v9129)
  t899 = extract<15:8>(v9129)
  t900 = extract<63:56>(v9144)
  t901 = extract<55:48>(v9144)
  t902 = extract<47:40>(v9144)
  t903 = extract<39:32>(v9144)
  t904 = extract<31:24>(v9144)
  t905 = extract<23:16>(v9144)
  t906 = extract<15:8>(v9144)
  t907 = extract<63:56>(v9170)
  t908 = extract<55:48>(v9170)
  t909 = extract<47:40>(v9170)
  t910 = extract<39:32>(v9170)
  t911 = extract<31:24>(v9170)
  t912 = extract<23:16>(v9170)
  t913 = extract<15:8>(v9170)
  t914 = extract<63:56>(v9183)
  t915 = extract<55:48>(v9183)
  t916 = extract<47:40>(v9183)
  t917 = extract<39:32>(v9183)
  t918 = extract<31:24>(v9183)
  t919 = extract<23:16>(v9183)
  t920 = extract<15:8>(v9183)
  t921 = extract<63:56>(v9235)
  t922 = extract<55:48>(v9235)
  t923 = extract<47:40>(v9235)
  t924 = extract<39:32>(v9235)
  t925 = extract<31:24>(v9235)
  t926 = extract<23:16>(v9235)
  t927 = extract<15:8>(v9235)
  t928 = extract<63:56>(v9142)
  t929 = extract<55:48>(v9142)
  t930 = extract<47:40>(v9142)
  t931 = extract<39:32>(v9142)
  t932 = extract<31:24>(v9142)
  t933 = extract<23:16>(v9142)
  t934 = extract<15:8>(v9142)
  t935 = extract<63:56>(v9887)
  t936 = extract<55:48>(v9887)
  t937 = extract<47:40>(v9887)
  t938 = extract<39:32>(v9887)
  t939 = extract<31:24>(v9887)
  t940 = extract<23:16>(v9887)
  t941 = extract<15:8>(v9887)
  t942 = (v9880 - v9871)
  t943 = (extract<31:0>(v9887) + zext<?>(v9907))
  t944 = (v10673 - v10649)
  t945 = (extract<31:0>(v10688) + zext<?>(v10682))
  t946 = (v11490 - v11497)
  t947 = (v11564 - v11571)
  t948 = ((v11579 == 1) ? 0x1 : 0x0)
  t949 = (v11640 - v11647)
  t950 = ((v11655 == 1) ? 0x1 : 0x0)
  t951 = extract<63:56>(v11714)
  t952 = extract<55:48>(v11714)
  t953 = extract<47:40>(v11714)
  t954 = extract<39:32>(v11714)
  t955 = extract<31:24>(v11714)
  t956 = extract<23:16>(v11714)
  t957 = extract<15:8>(v11714)
  t958 = ((((v11579 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)) & ((v11655 == 1) ? 0x1 : 0x0))
  t959 = zext<?>(v11880)
  t960 = extract<63:56>(v11915)
  t961 = extract<55:48>(v11915)
  t962 = extract<47:40>(v11915)
  t963 = extract<39:32>(v11915)
  t964 = extract<31:24>(v11915)
  t965 = extract<23:16>(v11915)
  t966 = extract<15:8>(v11915)
  t967 = ((v11920 == 0) ? 0x1 : 0x0)
  t968 = extract<63:56>(v11999)
  t969 = extract<55:48>(v11999)
  t970 = extract<47:40>(v11999)
  t971 = extract<39:32>(v11999)
  t972 = extract<31:24>(v11999)
  t973 = extract<23:16>(v11999)
  t974 = extract<15:8>(v11999)
  t975 = ((v12004 == 0) ? 0x1 : 0x0)
  t976 = (v12072 - v12086)
  t977 = ((v12101 == 0) ? 0x1 : 0x0)
  t978 = ((((v12004 == 0) ? 0x1 : 0x0) | ((v11920 == 0) ? 0x1 : 0x0)) | ((v12101 == 0) ? 0x1 : 0x0))
  t979 = zext<?>(v12241)
  t980 = (v12797 - v12804)
  t981 = ((v12812 == 1) ? 0x1 : 0x0)
  t982 = (v12869 - v12876)
  t983 = ((v12884 == 1) ? 0x1 : 0x0)
  t984 = (v12941 - v12948)
  t985 = extract<31:0>(v13093)
  t986 = ((((v12884 == 1) ? 0x1 : 0x0) & ((v12812 == 1) ? 0x1 : 0x0)) & ((v12956 == 1) ? 0x1 : 0x0))
  t987 = zext<?>(v13114)
  t988 = ((((v12956 == 1) ? 0x1 : 0x0) & ((v12884 == 1) ? 0x1 : 0x0)) & ((v12812 == 1) ? 0x1 : 0x0))
  t989 = zext<?>(v13419)
  t990 = ((((v11655 == 1) ? 0x1 : 0x0) & ((v11505 == 1) ? 0x1 : 0x0)) & ((v11579 == 1) ? 0x1 : 0x0))
  t991 = zext<?>(v13478)
  t992 = (extract<31:0>(v13710) & extract<31:0>(v13708))
  t993 = (v13712 | 0x1)
  t994 = extract<63:56>(v13362)
  t995 = extract<55:48>(v13362)
  t996 = extract<47:40>(v13362)
  t997 = extract<39:32>(v13362)
  t998 = extract<31:24>(v13362)
  t999 = extract<23:16>(v13362)
  t1000 = extract<15:8>(v13362)
  t1001 = extract<63:56>(v13761)
  t1002 = extract<55:48>(v13761)
  t1003 = extract<47:40>(v13761)
  t1004 = extract<39:32>(v13761)
  t1005 = extract<31:24>(v13761)
  t1006 = extract<23:16>(v13761)
  t1007 = extract<15:8>(v13761)
  t1008 = (0x1 & v13810)
  t1009 = extract<63:56>(v13966)
  t1010 = extract<55:48>(v13966)
  t1011 = extract<47:40>(v13966)
  t1012 = extract<39:32>(v13966)
  t1013 = extract<31:24>(v13966)
  t1014 = extract<23:16>(v13966)
  t1015 = extract<15:8>(v13966)
  t1016 = extract<63:56>(v14304)
  t1017 = extract<55:48>(v14304)
  t1018 = extract<47:40>(v14304)
  t1019 = extract<39:32>(v14304)
  t1020 = extract<31:24>(v14304)
  t1021 = extract<23:16>(v14304)
  t1022 = extract<15:8>(v14304)
  t1023 = concat(v14569, v14570, v14571, v14572, v14573, v14574, v14575, v14576, v14313, v14314, v14315, v14316, v14317, v14318, v14319, v14320)
  t1024 = concat(v13975, v13976, v13977, v13978, v13979, v13980, v13981, v13982, v8526, v8527, v8528, v8529, v8530, v8531, v8532, v8533)
  t1025 = concat(v8490, v8491, v8492, v8493, v8494, v8495, v8496, v8497, v8471, v8472, v8473, v8474, v8475, v8476, v8477, v8478)
  t1026 = concat(v8441, v8442, v8443, v8444, v8445, v8446, v8447, v8448, v13913, v13914, v13915, v13916, v13917, v13918, v13919, v13920)
  t1027 = concat(v8419, v8420, v8421, v8422, v8423, v8424, v8425, v8426, v13902, v13903, v13904, v13905, v13906, v13907, v13908, v13909)
  t1028 = concat(v13854, v13855, v13856, v13857, v13858, v13859, v13860, v13861, v8271, v8272, v8273, v8274, v8275, v8276, v8277, v8278)
  t1029 = extract<63:56>(v14809)
  t1030 = extract<55:48>(v14809)
  t1031 = extract<47:40>(v14809)
  t1032 = extract<39:32>(v14809)
  t1033 = extract<31:24>(v14809)
  t1034 = extract<23:16>(v14809)
  t1035 = extract<15:8>(v14809)
  t1036 = extract<63:56>(v15964)
  t1037 = extract<55:48>(v15964)
  t1038 = extract<47:40>(v15964)
  t1039 = extract<39:32>(v15964)
  t1040 = extract<31:24>(v15964)
  t1041 = extract<23:16>(v15964)
  t1042 = extract<15:8>(v15964)
  t1043 = extract<63:56>(v15977)
  t1044 = extract<55:48>(v15977)
  t1045 = extract<47:40>(v15977)
  t1046 = extract<39:32>(v15977)
  t1047 = extract<31:24>(v15977)
  t1048 = extract<23:16>(v15977)
  t1049 = extract<15:8>(v15977)
  t1050 = extract<63:56>(v15990)
  t1051 = extract<55:48>(v15990)
  t1052 = extract<47:40>(v15990)
  t1053 = extract<39:32>(v15990)
  t1054 = extract<31:24>(v15990)
  t1055 = extract<23:16>(v15990)
  t1056 = extract<15:8>(v15990)
  t1057 = (v19968 - v19975)
  t1058 = (extract<31:0>(v19987) & extract<31:0>(v19915))
  t1059 = extract<63:56>(v19990)
  t1060 = extract<55:48>(v19990)
  t1061 = extract<47:40>(v19990)
  t1062 = extract<39:32>(v19990)
  t1063 = extract<31:24>(v19989)
  t1064 = extract<23:16>(v19989)
  t1065 = extract<15:8>(v19989)
  t1066 = extract<63:56>(v20430)
  t1067 = extract<55:48>(v20430)
  t1068 = extract<47:40>(v20430)
  t1069 = extract<39:32>(v20430)
  t1070 = extract<31:24>(v20430)
  t1071 = extract<23:16>(v20430)
  t1072 = extract<15:8>(v20430)
  t1073 = extract<63:56>(v20496)
  t1074 = extract<55:48>(v20496)
  t1075 = extract<47:40>(v20496)
  t1076 = extract<39:32>(v20496)
  t1077 = extract<31:24>(v20496)
  t1078 = extract<23:16>(v20496)
  t1079 = extract<15:8>(v20496)
  t1080 = extract<63:56>(v20515)
  t1081 = extract<55:48>(v20515)
  t1082 = extract<47:40>(v20515)
  t1083 = extract<39:32>(v20515)
  t1084 = extract<31:24>(v20515)
  t1085 = extract<23:16>(v20515)
  t1086 = extract<15:8>(v20515)
  t1087 = extract<63:56>(v21624)
  t1088 = extract<55:48>(v21624)
  t1089 = extract<47:40>(v21624)
  t1090 = extract<39:32>(v21624)
  t1091 = extract<31:24>(v21624)
  t1092 = extract<23:16>(v21624)
  t1093 = extract<15:8>(v21624)
  t1094 = extract<63:56>(v22234)
  t1095 = extract<55:48>(v22234)
  t1096 = extract<47:40>(v22234)
  t1097 = extract<39:32>(v22234)
  t1098 = extract<31:24>(v22234)
  t1099 = extract<23:16>(v22234)
  t1100 = extract<15:8>(v22234)
  t1101 = extract<63:56>(v22354)
  t1102 = extract<55:48>(v22354)
  t1103 = extract<47:40>(v22354)
  t1104 = extract<39:32>(v22354)
  t1105 = extract<31:24>(v22354)
  t1106 = extract<23:16>(v22354)
  t1107 = extract<15:8>(v22354)
  t1108 = extract<63:56>(v22537)
  t1109 = extract<55:48>(v22537)
  t1110 = extract<47:40>(v22537)
  t1111 = extract<39:32>(v22537)
  t1112 = extract<31:24>(v22537)
  t1113 = extract<23:16>(v22537)
  t1114 = extract<15:8>(v22537)
  t1115 = extract<63:56>(v23345)
  t1116 = extract<55:48>(v23345)
  t1117 = extract<47:40>(v23345)
  t1118 = extract<39:32>(v23345)
  t1119 = extract<31:24>(v23345)
  t1120 = extract<23:16>(v23345)
  t1121 = extract<15:8>(v23345)
  t1122 = extract<63:56>(v23423)
  t1123 = extract<55:48>(v23423)
  t1124 = extract<47:40>(v23423)
  t1125 = extract<39:32>(v23423)
  t1126 = extract<31:24>(v23423)
  t1127 = extract<23:16>(v23423)
  t1128 = extract<15:8>(v23423)
  t1129 = extract<63:56>(v23436)
  t1130 = extract<55:48>(v23436)
  t1131 = extract<47:40>(v23436)
  t1132 = extract<39:32>(v23436)
  t1133 = extract<31:24>(v23436)
  t1134 = extract<23:16>(v23436)
  t1135 = extract<15:8>(v23436)
  t1136 = extract<63:56>(v23449)
  t1137 = extract<55:48>(v23449)
  t1138 = extract<47:40>(v23449)
  t1139 = extract<39:32>(v23449)
  t1140 = extract<31:24>(v23449)
  t1141 = extract<23:16>(v23449)
  t1142 = extract<15:8>(v23449)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18163cd0d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804d9f3c: mov rbp, rsp
    rbp = v2770;

    // 0x1804d9f46: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1804d9f4b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1804d9f7b: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1804d9faa: mov rcx, r9
    rcx = v2840;

    // 0x1804d9fb0: mov rax, rsi
    rax = v2874;

    // 0x1804d9fc3: imul r9, rdi
    r9 = v2894;

    // 0x1804d9fca: mov r13, rcx
    r13 = v2872;

    // 0x1804d9fd7: mov r10, rdx
    r10 = v2792;

    // 0x1804d9fda: xor r10, rax
    r10 = t1;

    // 0x1804d9fdd: imul r10, rax
    r10 = t2;

    // 0x1804d9fe1: mov rcx, r10
    rcx = v2927;

    // 0x1804d9fe4: shr rcx, 0x3c
    rcx = t3;

    // 0x1804d9fe8: mov r11, r10
    r11 = v2927;

    // 0x1804d9feb: shr r11, 0x20
    r11 = t4;

    // 0x1804d9fef: shr r11, cl
    r11 = t5;

    // 0x1804d9ff5: xor r11, r10
    r11 = t6;

    // 0x1804d9ff8: imul r11, rax
    r11 = t7;

    // 0x1804da006: mov r9, rdx
    r9 = v2792;

    // 0x1804da009: xor r9, rax
    r9 = t8;

    // 0x1804da00c: imul r9, rax
    r9 = t9;

    // 0x1804da010: mov rcx, r9
    rcx = v2986;

    // 0x1804da013: shr rcx, 0x3c
    rcx = t10;

    // 0x1804da017: mov r10, r9
    r10 = v2986;

    // 0x1804da01a: shr r10, 0x20
    r10 = t11;

    // 0x1804da01e: shr r10, cl
    r10 = t12;

    // 0x1804da021: xor r10, r9
    r10 = t13;

    // 0x1804da024: imul r10, rax
    r10 = t14;

    // 0x1804da028: xor r10, r11
    r10 = t15;

    // 0x1804da02b: mov rbx, r11
    rbx = v2971;

    // 0x1804da038: xor rax, r10
    rax = t16;

    // 0x1804da045: mov r10, rdx
    r10 = v2792;

    // 0x1804da04c: xor r10, r9
    r10 = t17;

    // 0x1804da04f: imul r10, r9
    r10 = t18;

    // 0x1804da053: mov rcx, r10
    rcx = v3066;

    // 0x1804da056: shr rcx, 0x3c
    rcx = t19;

    // 0x1804da05a: mov r11, r10
    r11 = v3066;

    // 0x1804da05d: shr r11, 0x20
    r11 = t20;

    // 0x1804da061: shr r11, cl
    r11 = t21;

    // 0x1804da064: xor r11, r10
    r11 = t22;

    // 0x1804da067: imul r11, r9
    r11 = t23;

    // 0x1804da06b: xor r11, rbx
    r11 = t24;

    // 0x1804da06e: mov r14, rbx
    r14 = v3033;

    // 0x1804da07f: xor rcx, r11
    rcx = t25;

    // 0x1804da084: or rcx, rax
    rcx = t26;

    // 0x1804da087: sete bl
    rbx = t27;

    // 0x1804da094: mov r9, rdx
    r9 = v2792;

    // 0x1804da097: xor r9, rax
    r9 = t28;

    // 0x1804da09a: imul r9, rax
    r9 = t29;

    // 0x1804da09e: mov rcx, r9
    rcx = v3162;

    // 0x1804da0a1: shr rcx, 0x3c
    rcx = t30;

    // 0x1804da0a5: mov r10, r9
    r10 = v3162;

    // 0x1804da0a8: shr r10, 0x20
    r10 = t31;

    // 0x1804da0ac: shr r10, cl
    r10 = t32;

    // 0x1804da0af: xor r10, r9
    r10 = t33;

    // 0x1804da0b2: imul r10, rax
    r10 = t34;

    // 0x1804da0b6: xor r10, r14
    r10 = t35;

    // 0x1804da0c6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804da0eb: sete cl
    rcx = t36;

    // 0x1804da0ee: and ecx, ebx
    rcx = t37;

    // 0x1804da101: imul rax, rcx
    rax = t38;

    // 0x1804da105: add rax, qword ptr [r12 + 0x50]
    rax = t39;

    // 0x1804da111: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1804da116: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1804da11f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1804da12e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1804da136: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1804da13e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1804da156: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1804da15e: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x1804da166: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1804da172: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x1804da199: mov r8, rsi
    r8 = v2874;

    // 0x1804da1ac: imul r14, rdi
    r14 = v3408;

    // 0x1804da1d1: mov r8, rsi
    r8 = v2874;

    // 0x1804da1e4: imul r14, rdi
    r14 = v3470;

    // 0x1804da1eb: mov r10, r13
    r10 = v2914;

    // 0x1804da210: mov r8, rsi
    r8 = v2874;

    // 0x1804da223: imul rbx, rdi
    rbx = v3545;

    // 0x1804da24b: mov rbx, rcx
    rbx = v3286;

    // 0x1804da24e: and rbx, r8
    rbx = t40;

    // 0x1804da251: mov r11, rcx
    r11 = v3286;

    // 0x1804da254: shr r11, 0x29
    r11 = t41;

    // 0x1804da258: lea r13, [rcx + 8]
    r13 = t42;

    // 0x1804da25c: and r13, r8
    r13 = t43;

    // 0x1804da263: mov r8d, r11d
    r8 = t44;

    // 0x1804da266: adc r8d, 0
    r8 = t45;

    // 0x1804da274: mov r15, qword ptr [rbp - 0x10]
    r15 = v3331;

    // 0x1804da27c: shl r8, 0x29
    r8 = t46;

    // 0x1804da28d: add r13, rax
    r13 = t47;

    // 0x1804da290: add r13, r8
    r13 = t48;

    // 0x1804da293: sub r13, r10
    r13 = t49;

    // 0x1804da296: imul r13, rdi
    r13 = v3690;

    // 0x1804da29d: sub rax, r13
    rax = t50;

    // 0x1804da2a3: add r12, r13
    r12 = t51;

    // 0x1804da2a6: mov r13, qword ptr [rbp - 0x48]
    r13 = v2827;

    // 0x1804da2ae: add r12, rax
    r12 = v3726;

    // 0x1804da2b1: mov rax, rcx
    rax = v3286;

    // 0x1804da2b4: sub rax, rdx
    rax = t52;

    // 0x1804da2b7: imul rax, rdi
    rax = v3750;

    // 0x1804da2bb: add rax, rdx
    rax = t53;

    // 0x1804da2d6: mov r12, qword ptr [rbp - 0x60]
    r12 = v2794;

    // 0x1804da2ea: lea r14, [r8 + rcx]
    r14 = t54;

    // 0x1804da2ee: sub r14, r10
    r14 = t55;

    // 0x1804da2f1: imul r14, rdi
    r14 = v3806;

    // 0x1804da2f8: sub r8, r14
    r8 = t56;

    // 0x1804da2fe: add rax, r14
    rax = t57;

    // 0x1804da305: add rax, r8
    rax = v3842;

    // 0x1804da316: lea rax, [rcx + 0x10]
    rax = t58;

    // 0x1804da324: and rax, r8
    rax = t59;

    // 0x1804da337: adc r11d, 0
    r11 = t60;

    // 0x1804da33b: shl r11, 0x29
    r11 = t61;

    // 0x1804da34c: add rax, r8
    rax = t62;

    // 0x1804da34f: add rax, r11
    rax = t63;

    // 0x1804da352: sub rax, r10
    rax = t64;

    // 0x1804da355: imul rax, rdi
    rax = v3945;

    // 0x1804da35c: sub r8, rax
    r8 = t65;

    // 0x1804da362: add r14, rax
    r14 = t66;

    // 0x1804da369: add r14, r8
    r14 = v3981;

    // 0x1804da36c: mov rax, qword ptr [rbp - 0x68]
    rax = v3361;

    // 0x1804da370: sub rcx, rax
    rcx = t67;

    // 0x1804da373: imul rcx, rdi
    rcx = v4003;

    // 0x1804da377: add rcx, rax
    rcx = t68;

    // 0x1804da395: sub r9, r10
    r9 = t69;

    // 0x1804da398: add r9, rax
    r9 = t70;

    // 0x1804da3a8: sub r9, rax
    r9 = t71;

    // 0x1804da3b5: add rcx, r9
    rcx = t72;

    // 0x1804da3b8: imul rcx, rdi
    rcx = v4080;

    // 0x1804da3bc: mov r8, rsi
    r8 = v2874;

    // 0x1804da3c2: sub r8, rcx
    r8 = t73;

    // 0x1804da3cf: add r9, r8
    r9 = t74;

    // 0x1804da3d5: add rax, rcx
    rax = t75;

    // 0x1804da3dc: add rax, r9
    rax = v4128;

    // 0x1804da3df: mov rcx, qword ptr [rbp - 8]
    rcx = v3318;

    // 0x1804da3e3: sub rdx, rcx
    rdx = t76;

    // 0x1804da3e6: imul rdx, rdi
    rdx = v4150;

    // 0x1804da3ea: add rdx, rcx
    rdx = t77;

    // 0x1804da408: mov rcx, rsi
    rcx = v2874;

    // 0x1804da41b: imul rdx, rdi
    rdx = v4204;

    // 0x1804da440: mov rcx, rsi
    rcx = v2874;

    // 0x1804da453: imul rdx, rdi
    rdx = v4274;

    // 0x1804da478: mov rcx, rsi
    rcx = v2874;

    // 0x1804da48b: imul rdx, rdi
    rdx = v4344;

    // 0x1804da4cd: imul rdx, rdi
    rdx = v4421;

    // 0x1804da4d1: mov rax, rsi
    rax = v2874;

    // 0x1804da4f1: add rcx, r8
    rcx = v4469;

    // 0x1804da501: mov r8, qword ptr [rbp - 0x58]
    r8 = v3288;

    // 0x1804da505: sub rax, r8
    rax = t78;

    // 0x1804da512: add rdx, rax
    rdx = t79;

    // 0x1804da515: imul rdx, rdi
    rdx = v4510;

    // 0x1804da519: add rdx, r8
    rdx = t80;

    // 0x1804da537: mov rcx, rsi
    rcx = v2874;

    // 0x1804da54a: imul rdx, rdi
    rdx = v4564;

    // 0x1804da59e: mov rcx, rsi
    rcx = v2874;

    // 0x1804da5b1: imul rdx, rdi
    rdx = v4674;

    // 0x1804da5d7: mov rcx, rsi
    rcx = v2874;

    // 0x1804da5ea: imul rdx, rdi
    rdx = v4744;

    // 0x1804da617: mov rdx, rax
    rdx = v4806;

    // 0x1804da62b: imul rax, rdi
    rax = v4836;

    // 0x1804da62f: mov r8, rax
    r8 = v4844;

    // 0x1804da63c: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x1804da640: xor rax, r9
    rax = t81;

    // 0x1804da643: imul rax, r9
    rax = t82;

    // 0x1804da647: mov rcx, rax
    rcx = v4861;

    // 0x1804da64a: shr rcx, 0x3c
    rcx = t83;

    // 0x1804da64e: mov rsi, rax
    rsi = v4861;

    // 0x1804da651: shr rsi, 0x20
    rsi = t84;

    // 0x1804da655: shr rsi, cl
    rsi = t85;

    // 0x1804da662: xor rsi, rax
    rsi = t86;

    // 0x1804da665: imul rsi, r9
    rsi = t87;

    // 0x1804da669: mov r8, rsi
    r8 = v4924;

    // 0x1804da676: mov r10, qword ptr [rbp - 0x40]
    r10 = v3348;

    // 0x1804da67a: mov rdx, r10
    rdx = v4932;

    // 0x1804da67d: xor rdx, rax
    rdx = v4930;

    // 0x1804da684: mov rcx, rdx
    rcx = v4943;

    // 0x1804da68b: mov rsi, rdx
    rsi = v4943;

    // 0x1804da695: xor r8, qword ptr [rbp - 0x18]
    r8 = t88;

    // 0x1804da699: mov r11, r8
    r11 = v4972;

    // 0x1804da6b1: mov rdx, r10
    rdx = v4932;

    // 0x1804da6b4: xor rdx, rax
    rdx = v5003;

    // 0x1804da6bb: mov rcx, rdx
    rcx = v5014;

    // 0x1804da6c2: mov rbx, rdx
    rbx = v5014;

    // 0x1804da6ed: mov rdx, r10
    rdx = v4932;

    // 0x1804da6f0: xor rdx, rax
    rdx = v5070;

    // 0x1804da6f7: mov rcx, rdx
    rcx = v5081;

    // 0x1804da6fe: mov rbx, rdx
    rbx = v5081;

    // 0x1804da729: add rdx, r11
    rdx = t89;

    // 0x1804da72c: imul rdx, qword ptr [rbp - 0x98]
    rdx = t90;

    // 0x1804da747: sub rbx, rdx
    rbx = t91;

    // 0x1804da74a: imul rbx, rcx
    rbx = v5173;

    // 0x1804da75e: mov r14, r10
    r14 = v4932;

    // 0x1804da761: xor r14, r8
    r14 = v5194;

    // 0x1804da768: mov rcx, r14
    rcx = v5205;

    // 0x1804da76f: mov r15, r14
    r15 = v5205;

    // 0x1804da798: mov r11, rcx
    r11 = v5276;

    // 0x1804da7a9: mov r8, r10
    r8 = v4932;

    // 0x1804da7ac: xor r8, rdi
    r8 = v5282;

    // 0x1804da7b3: mov rcx, r8
    rcx = v5293;

    // 0x1804da7ba: mov r15, r8
    r15 = v5293;

    // 0x1804da7c7: mov r14, r11
    r14 = v5322;

    // 0x1804da7df: add rbx, rdx
    rbx = t92;

    // 0x1804da7e2: mov rax, r15
    rax = v5353;

    // 0x1804da7e5: sub rax, rbx
    rax = t93;

    // 0x1804da7f2: add r11, rax
    r11 = t94;

    // 0x1804da7f5: mov rax, r10
    rax = v4932;

    // 0x1804da7f8: xor rax, r9
    rax = v4850;

    // 0x1804da7ff: mov rcx, rax
    rcx = v5408;

    // 0x1804da806: mov rsi, rax
    rsi = v5408;

    // 0x1804da814: add r11, rbx
    r11 = v5371;

    // 0x1804da828: mov r8, r10
    r8 = v4932;

    // 0x1804da82b: xor r8, rdi
    r8 = v5460;

    // 0x1804da832: mov rcx, r8
    rcx = v5471;

    // 0x1804da839: mov rax, r8
    rax = v5471;

    // 0x1804da857: mov r8, r10
    r8 = v4932;

    // 0x1804da85a: xor r8, rdi
    r8 = v5518;

    // 0x1804da861: mov rcx, r8
    rcx = v5529;

    // 0x1804da868: mov r9, r8
    r9 = v5529;

    // 0x1804da899: mov rdx, r13
    rdx = v3734;

    // 0x1804da8a8: sub r14, r11
    r14 = t95;

    // 0x1804da8cb: mov r8, r10
    r8 = v4932;

    // 0x1804da8ce: xor r8, rdi
    r8 = v5648;

    // 0x1804da8d5: mov rcx, r8
    rcx = v5659;

    // 0x1804da8dc: mov r9, r8
    r9 = v5659;

    // 0x1804da918: mov r8, r10
    r8 = v4932;

    // 0x1804da91b: xor r8, rdi
    r8 = v5740;

    // 0x1804da922: mov rcx, r8
    rcx = v5751;

    // 0x1804da929: mov rdx, r8
    rdx = v5751;

    // 0x1804da941: mov rcx, rdx
    rcx = v5791;

    // 0x1804da944: sub rcx, r11
    rcx = t96;

    // 0x1804da947: sub rcx, r14
    rcx = v5811;

    // 0x1804da954: add rdx, rcx
    rdx = t97;

    // 0x1804da961: mov r9, r10
    r9 = v4932;

    // 0x1804da964: xor r9, r8
    r9 = v5837;

    // 0x1804da96b: mov rcx, r9
    rcx = v5848;

    // 0x1804da972: mov rdi, r9
    rdi = v5848;

    // 0x1804da986: mov r15, r10
    r15 = v4932;

    // 0x1804da989: mov rsi, r10
    rsi = v4932;

    // 0x1804da98c: xor r15, rbx
    r15 = v5877;

    // 0x1804da993: mov rcx, r15
    rcx = v5890;

    // 0x1804da99a: mov r12, r15
    r12 = v5890;

    // 0x1804da9cc: mov r9, r10
    r9 = v4932;

    // 0x1804da9cf: xor r9, r8
    r9 = v5957;

    // 0x1804da9d6: mov rcx, r9
    rcx = v5968;

    // 0x1804da9dd: mov r15, r9
    r15 = v5968;

    // 0x1804daa03: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x1804daa14: add r8, r11
    r8 = v5441;

    // 0x1804daa21: sub r9, r8
    r9 = t98;

    // 0x1804daa40: mov r10, rsi
    r10 = v5881;

    // 0x1804daa43: xor r10, r15
    r10 = v6087;

    // 0x1804daa4a: mov rcx, r10
    rcx = v6098;

    // 0x1804daa51: mov r12, r10
    r12 = v6098;

    // 0x1804daa65: mov r13, qword ptr [rbp - 0x80]
    r13 = v4898;

    // 0x1804daa8d: mov r15, rax
    r15 = v6192;

    // 0x1804daa9a: mov rax, rsi
    rax = v5881;

    // 0x1804daa9d: xor rax, r10
    rax = v6196;

    // 0x1804daaa4: mov rcx, rax
    rcx = v6207;

    // 0x1804daaab: mov rsi, rax
    rsi = v6207;

    // 0x1804daad0: mov rcx, rsi
    rcx = v6267;

    // 0x1804daad3: sub rcx, r11
    rcx = t99;

    // 0x1804daad6: sub rcx, r14
    rcx = v6287;

    // 0x1804daad9: sub rcx, rdx
    rcx = v6295;

    // 0x1804daadc: sub rcx, r9
    rcx = v6303;

    // 0x1804daae9: add rax, rcx
    rax = t100;

    // 0x1804daaec: add r8, qword ptr [rbp - 0xa0]
    r8 = t101;

    // 0x1804daaf3: add r8, r9
    r8 = v6329;

    // 0x1804dab00: add rcx, r8
    rcx = t102;

    // 0x1804dab07: add rcx, rax
    rcx = v6347;

    // 0x1804dab18: add rdx, qword ptr [rbp - 0x10]
    rdx = t103;

    // 0x1804dab1c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3243;

    // 0x1804dab23: imul rdx, rdi
    rdx = t104;

    // 0x1804dab2b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5353;

    // 0x1804dab2f: sub rcx, rdx
    rcx = t105;

    // 0x1804dab3c: add rsi, rcx
    rsi = t106;

    // 0x1804dab3f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5322;

    // 0x1804dab58: imul rbx, rdi
    rbx = t107;

    // 0x1804dab66: add rax, rbx
    rax = t108;

    // 0x1804dab69: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5153;

    // 0x1804dab6d: imul rax, rcx
    rax = v6450;

    // 0x1804dab78: sub rbx, rax
    rbx = t109;

    // 0x1804dab85: add r13, rbx
    r13 = t110;

    // 0x1804dab88: mov rax, rdx
    rax = v6425;

    // 0x1804dab96: or rax, rcx
    rax = v6458;

    // 0x1804dab99: mov r8, rax
    r8 = v6510;

    // 0x1804dabb4: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x1804dabc8: xor r15, qword ptr [rbp - 8]
    r15 = t111;

    // 0x1804dabf4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3490;

    // 0x1804dabff: imul r10, rdi
    r10 = t112;

    // 0x1804dac0b: add r15, rdx
    r15 = t113;

    // 0x1804dac0e: sub r15, r10
    r15 = t114;

    // 0x1804dac1b: add r15, rdx
    r15 = t115;

    // 0x1804dac1e: imul r15, r8
    r15 = v6631;

    // 0x1804dac22: mov r11, r8
    r11 = v6517;

    // 0x1804dac2c: lea rdx, [r10 + r15]
    rdx = t116;

    // 0x1804dac37: sub rcx, rdx
    rcx = t117;

    // 0x1804dac3a: add rax, rcx
    rax = t118;

    // 0x1804dac3d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5615;

    // 0x1804dac5a: sub rcx, rdx
    rcx = t119;

    // 0x1804dac5d: sub rcx, rax
    rcx = v6708;

    // 0x1804dac6a: add r14, rcx
    r14 = t120;

    // 0x1804dacbb: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3301;

    // 0x1804dacc2: sub rsi, rdx
    rsi = t121;

    // 0x1804daccf: mov rax, r9
    rax = v6531;

    // 0x1804dacd5: add r8, rsi
    r8 = t122;

    // 0x1804dace2: add r9, r8
    r9 = t123;

    // 0x1804dacf2: add r8, rsi
    r8 = t124;

    // 0x1804dacf5: imul r9, r11
    r9 = v6824;

    // 0x1804dacf9: sub r8, r9
    r8 = t125;

    // 0x1804dad06: add r12, r8
    r12 = t126;

    // 0x1804dad0d: add r12, r9
    r12 = v6849;

    // 0x1804dad10: lea rax, [rdx + r12]
    rax = t127;

    // 0x1804dad18: mov r8, rdx
    r8 = v6793;

    // 0x1804dad1b: sub rcx, rax
    rcx = t128;

    // 0x1804dad28: add r11, rcx
    r11 = t129;

    // 0x1804dad2b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6427;

    // 0x1804dad2f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6390;

    // 0x1804dad33: lea rsi, [rdx + rcx]
    rsi = v6918;

    // 0x1804dad37: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5791;

    // 0x1804dad3b: sub rcx, rsi
    rcx = t130;

    // 0x1804dad48: add r9, rcx
    r9 = t131;

    // 0x1804dad4b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5722;

    // 0x1804dad5b: mov rcx, rdi
    rcx = v6685;

    // 0x1804dad5e: mov rax, rdi
    rax = v6685;

    // 0x1804dad61: or rax, qword ptr [rbp - 0x48]
    rax = v6061;

    // 0x1804dad65: or rax, rdx
    rax = v6942;

    // 0x1804dad6c: mov rdi, rdx
    rdi = v6942;

    // 0x1804dad6f: sub rbx, r13
    rbx = v6475;

    // 0x1804dad7c: add r13, rbx
    r13 = t132;

    // 0x1804dad8a: mov rdx, rcx
    rdx = v6963;

    // 0x1804dad8d: sub rbx, r13
    rbx = v6987;

    // 0x1804dad9a: add rcx, rbx
    rcx = t133;

    // 0x1804dada5: mov rcx, rdi
    rcx = v6985;

    // 0x1804dada8: or rcx, rdx
    rcx = v7020;

    // 0x1804dadab: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x1804dadaf: sub rdx, r8
    rdx = t134;

    // 0x1804dadb6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6517;

    // 0x1804dadbd: or rax, r13
    rax = v7085;

    // 0x1804dadc4: imul r13, rdx
    r13 = v7066;

    // 0x1804dadc8: mov rax, qword ptr [rbp - 0x68]
    rax = v3361;

    // 0x1804dadcc: sub rax, r8
    rax = t135;

    // 0x1804dadcf: sub rax, r13
    rax = t136;

    // 0x1804dade4: sub r14, qword ptr [rbp - 0xb8]
    r14 = t137;

    // 0x1804dadf5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3288;

    // 0x1804dadf9: imul rdx, rcx
    rdx = t138;

    // 0x1804dadfd: mov rax, qword ptr [rbp - 8]
    rax = v6598;

    // 0x1804dae01: lea rdi, [rcx + rax]
    rdi = t139;

    // 0x1804dae05: add rdx, rax
    rdx = t140;

    // 0x1804dae08: add rdi, r14
    rdi = t141;

    // 0x1804dae0b: add rdx, r14
    rdx = t142;

    // 0x1804dae12: add r11, r12
    r11 = v6875;

    // 0x1804dae15: lea rax, [r8 + r13]
    rax = t143;

    // 0x1804dae2a: imul r8, rax
    r8 = t144;

    // 0x1804dae2e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3219;

    // 0x1804dae35: lea r14, [rsi + rcx]
    r14 = t145;

    // 0x1804dae40: add r14, r9
    r14 = v7234;

    // 0x1804dae4d: sub r12, r14
    r12 = t146;

    // 0x1804dae50: mov rax, qword ptr [rbp - 0xe0]
    rax = v6267;

    // 0x1804dae57: sub rax, rsi
    rax = t147;

    // 0x1804dae5a: mov r14, qword ptr [rbp - 0x48]
    r14 = v6061;

    // 0x1804dae62: sub rax, r9
    rax = v7267;

    // 0x1804dae65: sub rax, r12
    rax = v7281;

    // 0x1804dae72: add rcx, rax
    rcx = t148;

    // 0x1804dae79: sub rbx, qword ptr [rbp - 0x38]
    rbx = v7022;

    // 0x1804dae87: add rax, rbx
    rax = t149;

    // 0x1804dae92: sub rbx, rax
    rbx = v7318;

    // 0x1804dae9f: add rbx, rax
    rbx = t150;

    // 0x1804daea2: mov rax, qword ptr [rbp - 0x28]
    rax = v6687;

    // 0x1804daea6: sub rdi, rax
    rdi = v7172;

    // 0x1804daea9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6944;

    // 0x1804daead: sub rdi, rcx
    rdi = v7371;

    // 0x1804daeb4: sub rdx, rax
    rdx = v7180;

    // 0x1804daeb7: sub rdx, rcx
    rdx = v7393;

    // 0x1804daeba: sub rdx, rdi
    rdx = v7401;

    // 0x1804daebd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6238;

    // 0x1804daec5: sub r8, r11
    r8 = t151;

    // 0x1804daec8: neg r11
    r11 = t152;

    // 0x1804daecf: sub r8, r11
    r8 = v7423;

    // 0x1804daed6: mov r9, qword ptr [rbp - 0x18]
    r9 = v7087;

    // 0x1804daeda: or r9, rcx
    r9 = v7455;

    // 0x1804daedd: mov rax, qword ptr [rbp - 8]
    rax = v7299;

    // 0x1804daeed: or rcx, r14
    rcx = v7275;

    // 0x1804daef0: mov rax, qword ptr [rbp - 0x70]
    rax = v7066;

    // 0x1804daef7: mov r14, qword ptr [rbp - 0x68]
    r14 = v7127;

    // 0x1804daefb: mov r13, qword ptr [rbp - 0x90]
    r13 = v7213;

    // 0x1804daf02: add r13, r14
    r13 = v7504;

    // 0x1804daf05: sub rax, r14
    rax = v7494;

    // 0x1804daf0c: add rax, r13
    rax = v7506;

    // 0x1804daf0f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x1804daf16: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6359;

    // 0x1804daf21: add r10, qword ptr [rbp - 0xd0]
    r10 = t153;

    // 0x1804daf28: add r10, r15
    r10 = t154;

    // 0x1804daf2b: add r10, qword ptr [rbp - 0x28]
    r10 = v7568;

    // 0x1804daf2f: add r10, qword ptr [rbp - 0x20]
    r10 = v7576;

    // 0x1804daf33: add r10, rdi
    r10 = v7584;

    // 0x1804daf40: add rcx, r10
    rcx = t155;

    // 0x1804daf43: add rcx, rdx
    rcx = v7602;

    // 0x1804daf4a: mov rax, qword ptr [rbp - 0x30]
    rax = v6883;

    // 0x1804daf4e: add rax, r11
    rax = v7629;

    // 0x1804daf51: add r8, rax
    r8 = v7631;

    // 0x1804daf76: mov rax, qword ptr [rbp - 0x78]
    rax = v6778;

    // 0x1804daf7d: imul rcx, qword ptr [rbp - 0x98]
    rcx = t156;

    // 0x1804daf85: sub rax, rcx
    rax = t157;

    // 0x1804daf88: mov rdx, rax
    rdx = v7691;

    // 0x1804daf95: add rax, rdx
    rax = t158;

    // 0x1804daf98: imul rax, r9
    rax = v7703;

    // 0x1804daf9c: add rcx, qword ptr [rbp - 0x88]
    rcx = t159;

    // 0x1804dafad: add rdx, rcx
    rdx = t160;

    // 0x1804dafb0: add rdx, rax
    rdx = t161;

    // 0x1804dafba: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3219;

    // 0x1804dafc1: mov rax, qword ptr [rbp - 0x40]
    rax = v6390;

    // 0x1804dafc5: add rax, rcx
    rax = t162;

    // 0x1804dafc8: add rax, qword ptr [rbp - 0x10]
    rax = v7756;

    // 0x1804dafcc: add rax, qword ptr [rbp - 0xc0]
    rax = v7764;

    // 0x1804dafd3: add rax, r12
    rax = v7772;

    // 0x1804dafd6: mov rdx, rax
    rdx = v7780;

    // 0x1804dafe3: add rax, rdx
    rax = t163;

    // 0x1804dafe6: add rax, qword ptr [rbp - 8]
    rax = v7792;

    // 0x1804db005: mov rax, qword ptr [rbp - 0xb0]
    rax = v6460;

    // 0x1804db00c: add rax, qword ptr [rbp - 0xf8]
    rax = t164;

    // 0x1804db013: add rax, qword ptr [rbp - 0xd8]
    rax = v7842;

    // 0x1804db01a: add rax, qword ptr [rbp - 0xc8]
    rax = v7850;

    // 0x1804db021: add rax, qword ptr [rbp - 0x38]
    rax = v7858;

    // 0x1804db025: add rax, qword ptr [rbp - 0x58]
    rax = v7866;

    // 0x1804db029: add rax, rbx
    rax = v7874;

    // 0x1804db02c: mov rcx, rax
    rcx = v7882;

    // 0x1804db039: add rax, rcx
    rax = t165;

    // 0x1804db03c: add rax, qword ptr [rbp - 0x50]
    rax = t166;

    // 0x1804db040: mov r12, rsi
    r12 = v7534;

    // 0x1804db04a: pop rbp
    rbp = v2057;

    // 0x1803b1e94: mov rsp, r12
    rsp = v7910;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7526;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7610;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7639;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18001bc31: mov rdi, rcx
    rdi = v7952;

    // 0x18001bc3e: mov r15, rcx
    r15 = v7952;

    // 0x18001bc41: imul r15, rax
    r15 = t167;

    // 0x18001bc45: mov r8, r15
    r8 = v8114;

    // 0x18001bc48: shr r8, 0x20
    r8 = t168;

    // 0x18001bc4c: mov rcx, r15
    rcx = v8114;

    // 0x18001bc4f: shr rcx, 0x3c
    rcx = t169;

    // 0x18001bc53: shr r8, cl
    r8 = t170;

    // 0x18001bd99: pop rbx
    rbx = v7972;

    // 0x18001bd9a: pop rdi
    rdi = v7938;

    // 0x18001bd9b: pop rsi
    rsi = v7980;

    // 0x18001bd9c: pop r12
    r12 = v7974;

    // 0x18001bd9e: pop r13
    r13 = v7984;

    // 0x18001bda0: pop r14
    r14 = v7964;

    // 0x18001bda2: pop r15
    r15 = v7960;

    // 0x180390143: pop rax
    rax = v8110;

    // 0x18039025e: pop rbx
    rbx = v8162;

    // 0x18039025f: pop rax
    rax = v8248;

    // 0x1803901b4: pop rax
    rax = v8375;

    // 0x180ca5013: mov rax, qword ptr [r12]
    rax = v8802;

    // 0x181721014: mov rbp, rsp
    rbp = v8895;

    // 0x18172101e: mov rax, qword ptr [r12]
    rax = v8835;

    // 0x181721029: mov rax, qword ptr [r12 + 8]
    rax = v8165;

    // 0x181721032: mov rax, qword ptr [r12 + 0x38]
    rax = v8136;

    // 0x18172103e: mov rax, qword ptr [r12 + 0x50]
    rax = v8359;

    // 0x18172104a: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v8523;

    // 0x181721052: mov r13, qword ptr [r12 + 0x198]
    r13 = v8856;

    // 0x181721084: mov rcx, r10
    rcx = v9003;

    // 0x1817210a7: mov r15, rdi
    r15 = v8999;

    // 0x1817210b1: add rax, rdx
    rax = v9061;

    // 0x1817210d8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7954;

    // 0x1817210e4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v8177;

    // 0x1817210f3: mov r14, qword ptr [r12 + 0xc8]
    r14 = v7966;

    // 0x1817210fb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8372;

    // 0x18172110a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8171;

    // 0x181721119: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8168;

    // 0x181721128: mov rcx, qword ptr [r12 + 0x138]
    rcx = v8174;

    // 0x181721155: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8536;

    // 0x181721161: mov rcx, qword ptr [r12 + 0x178]
    rcx = v7994;

    // 0x181721170: mov rcx, qword ptr [r12 + 0x190]
    rcx = v7998;

    // 0x18172119b: mov rcx, r10
    rcx = v9003;

    // 0x1817211b5: add rax, rdx
    rax = v9298;

    // 0x1817211d4: mov rcx, r10
    rcx = v9003;

    // 0x1817211ee: add rax, rdx
    rax = v9351;

    // 0x18172120d: mov rcx, r10
    rcx = v9003;

    // 0x181721227: add rax, rdx
    rax = v9404;

    // 0x18172124c: mov rcx, r10
    rcx = v9003;

    // 0x181721266: add rax, rdx
    rax = v9468;

    // 0x18172128b: mov rcx, r10
    rcx = v9003;

    // 0x1817212a5: add rax, rdx
    rax = v9532;

    // 0x1817212ca: mov rcx, r10
    rcx = v9003;

    // 0x1817212e4: add rax, rdx
    rax = v9596;

    // 0x181721309: mov rcx, r10
    rcx = v9003;

    // 0x181721323: add rax, rdx
    rax = v9660;

    // 0x181721348: mov rax, r10
    rax = v9003;

    // 0x181721362: add rcx, rdx
    rcx = v9724;

    // 0x181721365: mov r11, rbx
    r11 = v8969;

    // 0x18172137c: mov rdi, r10
    rdi = v9003;

    // 0x18172138f: mov r9, rdi
    r9 = v9782;

    // 0x1817213d7: mov rdx, r14
    rdx = v9142;

    // 0x1817213da: and rdx, rsi
    rdx = t171;

    // 0x1817213dd: lea r15, [r14 + 0x20]
    r15 = t172;

    // 0x1817213e1: and r15, rsi
    r15 = t173;

    // 0x1817213e4: shr r14, 0x25
    r14 = t174;

    // 0x1817213ef: adc r14d, 0
    r14 = t175;

    // 0x1817213f3: shl r14, 0x25
    r14 = t176;

    // 0x1817213f7: add r14, r15
    r14 = t177;

    // 0x1817213fa: mov rdx, r11
    rdx = v9753;

    // 0x1817213fd: sub rdx, r9
    rdx = v9937;

    // 0x181721400: add r14, rdx
    r14 = t178;

    // 0x181721403: sub r14, rax
    r14 = t179;

    // 0x181721410: add r14, rdx
    r14 = t180;

    // 0x18172144a: sub rdi, r14
    rdi = v9782;

    // 0x18172144d: sub rdi, r9
    rdi = v10033;

    // 0x181721453: add rax, r9
    rax = v10049;

    // 0x181721456: add rax, r14
    rax = v10057;

    // 0x18172145d: add rax, rdi
    rax = v10065;

    // 0x18172148b: mov rax, r10
    rax = v10108;

    // 0x181721497: mov r8, qword ptr [rbp - 0x68]
    r8 = v9222;

    // 0x18172149b: mov rsi, r8
    rsi = v10133;

    // 0x1817214a2: mov rcx, rbx
    rcx = v10087;

    // 0x1817214a9: mov rdx, rbx
    rdx = v10087;

    // 0x1817214bc: mov rdi, r8
    rdi = v10133;

    // 0x1817214c2: mov rax, r8
    rax = v10133;

    // 0x1817214c5: mov r14, r8
    r14 = v10133;

    // 0x1817214c8: sub rax, rbx
    rax = v10181;

    // 0x1817214e8: mov rcx, rbx
    rcx = v10087;

    // 0x181721521: mov rdx, rsi
    rdx = v10322;

    // 0x18172152b: mov rcx, rdx
    rcx = v10351;

    // 0x181721532: mov rdi, rdx
    rdi = v10351;

    // 0x181721546: mov rax, rsi
    rax = v10322;

    // 0x181721550: mov rcx, rax
    rcx = v10391;

    // 0x181721557: mov rbx, rax
    rbx = v10391;

    // 0x181721589: mov r8, rsi
    r8 = v10322;

    // 0x181721593: mov rcx, r8
    rcx = v10469;

    // 0x18172159a: mov rbx, r8
    rbx = v10469;

    // 0x1817215cf: mov rcx, rsi
    rcx = v10541;

    // 0x1817215d6: mov r8, rsi
    r8 = v10541;

    // 0x181721621: mov r15, qword ptr [rbp - 0x58]
    r15 = v9142;

    // 0x181721625: lea rax, [rcx + r15]
    rax = t181;

    // 0x181721633: and rax, rdi
    rax = t182;

    // 0x181721639: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9887;

    // 0x18172163d: adc ecx, 0
    rcx = t183;

    // 0x181721640: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10118;

    // 0x181721644: sub r11, rdx
    r11 = v9753;

    // 0x18172164a: add r11, rax
    r11 = t184;

    // 0x181721657: add r11, rax
    r11 = t185;

    // 0x18172165a: mov rax, rcx
    rax = v10691;

    // 0x18172165d: shl rax, 0x25
    rax = t186;

    // 0x181721661: add r11, rax
    r11 = t187;

    // 0x181721664: sub r10, rdx
    r10 = v10108;

    // 0x181721667: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8969;

    // 0x18172166e: add r9, rdx
    r9 = v10762;

    // 0x181721676: sub r10, r11
    r10 = v10752;

    // 0x181721679: add r9, r11
    r9 = v10770;

    // 0x18172167c: mov r8, qword ptr [rbp - 0x88]
    r8 = v10005;

    // 0x181721687: add r9, r10
    r9 = v10790;

    // 0x1817216b7: or r12, rax
    r12 = v10829;

    // 0x1817216ba: mov rax, qword ptr [rbp - 0xa0]
    rax = v9813;

    // 0x1817216c1: or rax, r8
    rax = v10873;

    // 0x1817216cb: mov r13, rcx
    r13 = v10882;

    // 0x1817216d1: imul r13, rax
    r13 = v10886;

    // 0x1817216df: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8971;

    // 0x1817216e6: mov rdx, rsi
    rdx = v10760;

    // 0x1817216fc: mov r9, rax
    r9 = v10929;

    // 0x181721709: mov r11, qword ptr [rbp - 0x98]
    r11 = v9422;

    // 0x181721710: mov rsi, r11
    rsi = v10941;

    // 0x181721713: xor rsi, rax
    rsi = v10939;

    // 0x18172171a: mov rcx, rsi
    rcx = v10952;

    // 0x181721721: mov rdx, rsi
    rdx = v10952;

    // 0x181721735: mov r10, r11
    r10 = v10941;

    // 0x181721738: mov r14, r11
    r14 = v10941;

    // 0x18172173b: xor r10, rdi
    r10 = v10981;

    // 0x181721742: mov rcx, r10
    rcx = v10994;

    // 0x181721749: mov r11, r10
    r11 = v10994;

    // 0x18172177b: mov rdi, r14
    rdi = v10985;

    // 0x18172177e: xor rdi, rsi
    rdi = v11062;

    // 0x181721785: mov rcx, rdi
    rcx = v11073;

    // 0x18172178c: mov r10, rdi
    r10 = v11073;

    // 0x1817217b7: mov r10, r14
    r10 = v10985;

    // 0x1817217ba: xor r10, rdi
    r10 = v11129;

    // 0x1817217c1: mov rcx, r10
    rcx = v11140;

    // 0x1817217c8: mov r11, r10
    r11 = v11140;

    // 0x1817217cf: shr r11, cl
    r11 = v11155;

    // 0x18172181a: mov r10, r14
    r10 = v10985;

    // 0x18172181d: xor r10, rsi
    r10 = v11251;

    // 0x181721824: mov rcx, r10
    rcx = v11262;

    // 0x18172182b: mov r11, r10
    r11 = v11262;

    // 0x18172185d: mov r11, r15
    r11 = v10667;

    // 0x181721860: mov r10, r15
    r10 = v10667;

    // 0x181721863: xor r10, rdx
    r10 = t188;

    // 0x181721866: imul r10, rdx
    r10 = t189;

    // 0x18172186a: mov rcx, r10
    rcx = v11341;

    // 0x18172186d: shr rcx, 0x3c
    rcx = t190;

    // 0x181721871: mov rsi, r10
    rsi = v11341;

    // 0x181721874: shr rsi, 0x20
    rsi = t191;

    // 0x181721878: shr rsi, cl
    rsi = t192;

    // 0x181721882: xor rsi, r10
    rsi = t193;

    // 0x181721885: imul rsi, rdx
    rsi = t194;

    // 0x181721893: mov rdx, r15
    rdx = v10667;

    // 0x181721896: xor rdx, rax
    rdx = t195;

    // 0x181721899: imul rdx, rax
    rdx = t196;

    // 0x18172189d: mov rcx, rdx
    rcx = v11403;

    // 0x1817218a0: shr rcx, 0x3c
    rcx = t197;

    // 0x1817218a4: mov rdi, rdx
    rdi = v11403;

    // 0x1817218a7: shr rdi, 0x20
    rdi = t198;

    // 0x1817218ab: shr rdi, cl
    rdi = t199;

    // 0x1817218ae: xor rdi, rdx
    rdi = t200;

    // 0x1817218b1: imul rdi, rax
    rdi = t201;

    // 0x1817218b7: mov r15, qword ptr [rbp - 0x20]
    r15 = v8999;

    // 0x1817218cc: sub rdx, r14
    rdx = v11465;

    // 0x1817218da: xor rdi, rsi
    rdi = t202;

    // 0x1817218ea: sete r10b
    r10 = t203;

    // 0x1817218fc: mov rax, r11
    rax = v11330;

    // 0x1817218ff: xor rax, r8
    rax = t204;

    // 0x181721902: imul rax, r8
    rax = t205;

    // 0x181721906: mov rcx, rax
    rcx = v11524;

    // 0x181721909: shr rcx, 0x3c
    rcx = t206;

    // 0x18172190d: mov rdi, rax
    rdi = v11524;

    // 0x181721910: shr rdi, 0x20
    rdi = t207;

    // 0x181721914: shr rdi, cl
    rdi = t208;

    // 0x181721917: xor rdi, rax
    rdi = t209;

    // 0x18172191a: imul rdi, r8
    rdi = t210;

    // 0x18172191e: xor rdi, rsi
    rdi = t211;

    // 0x18172192e: sete r9b
    r9 = t212;

    // 0x181721940: mov rdi, r11
    rdi = v11330;

    // 0x181721943: mov rbx, r11
    rbx = v11330;

    // 0x181721946: xor rdi, rax
    rdi = t213;

    // 0x181721949: imul rdi, rax
    rdi = t214;

    // 0x18172194d: mov rcx, rdi
    rcx = v11600;

    // 0x181721950: shr rcx, 0x3c
    rcx = t215;

    // 0x181721954: mov r11, rdi
    r11 = v11600;

    // 0x181721957: shr r11, 0x20
    r11 = t216;

    // 0x18172195b: shr r11, cl
    r11 = t217;

    // 0x18172195e: xor r11, rdi
    r11 = t218;

    // 0x181721961: imul r11, rax
    r11 = t219;

    // 0x181721965: xor r11, rsi
    r11 = t220;

    // 0x181721975: sete r8b
    r8 = t221;

    // 0x181721987: mov rdi, rbx
    rdi = v11591;

    // 0x18172198a: xor rdi, rax
    rdi = t222;

    // 0x18172198d: imul rdi, rax
    rdi = t223;

    // 0x181721991: mov rcx, rdi
    rcx = v11674;

    // 0x181721994: shr rcx, 0x3c
    rcx = t224;

    // 0x181721998: mov r11, rdi
    r11 = v11674;

    // 0x18172199b: shr r11, 0x20
    r11 = t225;

    // 0x18172199f: shr r11, cl
    r11 = t226;

    // 0x1817219a2: xor r11, rdi
    r11 = t227;

    // 0x1817219a5: imul r11, rax
    r11 = t228;

    // 0x1817219a9: xor r11, rsi
    r11 = t229;

    // 0x1817219b3: add rdx, r14
    rdx = v11377;

    // 0x1817219b6: sub r11, rdx
    r11 = v11714;

    // 0x1817219c3: imul rax, qword ptr [rbp - 0x60]
    rax = t230;

    // 0x1817219d2: mov r14, rax
    r14 = v11750;

    // 0x1817219d5: xor r14, rbx
    r14 = t231;

    // 0x1817219d8: imul r14, rbx
    r14 = t232;

    // 0x1817219dc: mov rcx, r14
    rcx = v11765;

    // 0x1817219df: shr rcx, 0x3c
    rcx = t233;

    // 0x1817219e3: mov rdi, r14
    rdi = v11765;

    // 0x1817219e6: shr rdi, 0x20
    rdi = t234;

    // 0x1817219ea: shr rdi, cl
    rdi = t235;

    // 0x1817219f7: add rsi, r11
    rsi = t236;

    // 0x1817219fa: xor rdi, r14
    rdi = t237;

    // 0x1817219fd: imul rdi, rbx
    rdi = t238;

    // 0x181721a0b: mov rbx, rax
    rbx = v11750;

    // 0x181721a0e: xor rbx, r11
    rbx = t239;

    // 0x181721a11: imul rbx, r11
    rbx = t240;

    // 0x181721a15: mov rcx, rbx
    rcx = v11826;

    // 0x181721a18: shr rcx, 0x3c
    rcx = t241;

    // 0x181721a1c: mov r14, rbx
    r14 = v11826;

    // 0x181721a1f: shr r14, 0x20
    r14 = t242;

    // 0x181721a23: shr r14, cl
    r14 = t243;

    // 0x181721a26: xor r14, rbx
    r14 = t244;

    // 0x181721a29: imul r14, r11
    r14 = t245;

    // 0x181721a2d: and r9b, r10b
    r9 = t246;

    // 0x181721a30: and r9b, r8b
    r9 = t247;

    // 0x181721a33: movzx ecx, r9b
    rcx = t248;

    // 0x181721a42: xor r14, rdi
    r14 = t249;

    // 0x181721a4f: xor rcx, r14
    rcx = t250;

    // 0x181721a59: setne r8b
    r8 = t251;

    // 0x181721a6b: mov rbx, rax
    rbx = v11750;

    // 0x181721a6e: xor rbx, r11
    rbx = t252;

    // 0x181721a71: imul rbx, r11
    rbx = t253;

    // 0x181721a75: mov rcx, rbx
    rcx = v11950;

    // 0x181721a78: shr rcx, 0x3c
    rcx = t254;

    // 0x181721a7c: mov r14, rbx
    r14 = v11950;

    // 0x181721a7f: shr r14, 0x20
    r14 = t255;

    // 0x181721a83: shr r14, cl
    r14 = t256;

    // 0x181721a86: xor r14, rbx
    r14 = t257;

    // 0x181721a89: imul r14, r11
    r14 = t258;

    // 0x181721a8d: xor r14, rdi
    r14 = t259;

    // 0x181721a9a: xor rcx, r14
    rcx = t260;

    // 0x181721aa4: setne bl
    rbx = t261;

    // 0x181721ab4: xor rax, r11
    rax = t262;

    // 0x181721ab7: imul rax, r11
    rax = t263;

    // 0x181721abb: mov rcx, rax
    rcx = v12032;

    // 0x181721abe: shr rcx, 0x3c
    rcx = t264;

    // 0x181721ac2: mov r15, rax
    r15 = v12032;

    // 0x181721ac5: shr r15, 0x20
    r15 = t265;

    // 0x181721ac9: shr r15, cl
    r15 = t266;

    // 0x181721acc: xor r15, rax
    r15 = t267;

    // 0x181721acf: imul r15, r11
    r15 = t268;

    // 0x181721ad3: xor r15, rdi
    r15 = t269;

    // 0x181721ad6: or bl, r8b
    rbx = t270;

    // 0x181721aee: sete cl
    rcx = t271;

    // 0x181721af8: setne r10b
    r10 = t272;

    // 0x181721b0a: mov r8, r9
    r8 = v12103;

    // 0x181721b0d: xor r8, rax
    r8 = v12124;

    // 0x181721b14: mov rcx, r8
    rcx = v12135;

    // 0x181721b1b: mov rdi, r8
    rdi = v12135;

    // 0x181721b25: add rsi, rdx
    rsi = v11732;

    // 0x181721b39: mov r8, r9
    r8 = v12103;

    // 0x181721b3c: xor r8, rdx
    r8 = v12183;

    // 0x181721b43: mov rcx, r8
    rcx = v12194;

    // 0x181721b4a: mov rax, r8
    rax = v12194;

    // 0x181721b5b: or bl, r10b
    rbx = t273;

    // 0x181721b5e: movzx ecx, bl
    rcx = t274;

    // 0x181721b61: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9843;

    // 0x181721b75: sub r8, rsi
    r8 = v12265;

    // 0x181721b98: mov r10, rdx
    r10 = v12313;

    // 0x181721bac: mov rdi, r9
    rdi = v12103;

    // 0x181721baf: xor rdi, rdx
    rdi = v12328;

    // 0x181721bb6: mov rcx, rdi
    rcx = v12339;

    // 0x181721bbd: mov r11, rdi
    r11 = v12339;

    // 0x181721be5: sete r14b
    r14 = t275;

    // 0x181721bf7: mov rdi, r9
    rdi = v12103;

    // 0x181721bfa: xor rdi, rdx
    rdi = v12412;

    // 0x181721c01: mov rcx, rdi
    rcx = v12423;

    // 0x181721c08: mov r11, rdi
    r11 = v12423;

    // 0x181721c4e: xor r9, r11
    r9 = v12524;

    // 0x181721c55: mov rcx, r9
    rcx = v12533;

    // 0x181721c5c: mov rdi, r9
    rdi = v12533;

    // 0x181721c77: mov r11, rdi
    r11 = v12573;

    // 0x181721c7a: sub r11, rsi
    r11 = v12591;

    // 0x181721c7d: sub r11, r8
    r11 = v12593;

    // 0x181721c8a: mov r12, qword ptr [rbp - 0x60]
    r12 = v9116;

    // 0x181721c8e: mov r15, r12
    r15 = v12611;

    // 0x181721c91: xor r15, rbx
    r15 = t276;

    // 0x181721c94: imul r15, rbx
    r15 = t277;

    // 0x181721c98: mov rcx, r15
    rcx = v12622;

    // 0x181721c9b: shr rcx, 0x3c
    rcx = t278;

    // 0x181721c9f: mov rax, r15
    rax = v12622;

    // 0x181721ca2: shr rax, 0x20
    rax = t279;

    // 0x181721ca6: shr rax, cl
    rax = t280;

    // 0x181721cb6: xor rax, r15
    rax = t281;

    // 0x181721cb9: imul rax, rbx
    rax = t282;

    // 0x181721cbd: mov r11, r12
    r11 = v12611;

    // 0x181721cca: xor r11, rdi
    r11 = t283;

    // 0x181721ccd: imul r11, rdi
    r11 = t284;

    // 0x181721cd1: mov rcx, r11
    rcx = v12683;

    // 0x181721cd4: shr rcx, 0x3c
    rcx = t285;

    // 0x181721cd8: mov rbx, r11
    rbx = v12683;

    // 0x181721cdb: shr rbx, 0x20
    rbx = t286;

    // 0x181721cdf: shr rbx, cl
    rbx = t287;

    // 0x181721ce2: xor rbx, r11
    rbx = t288;

    // 0x181721ce5: imul rbx, rdi
    rbx = t289;

    // 0x181721cf7: mov r13, qword ptr [rbp - 0x88]
    r13 = v10005;

    // 0x181721d01: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8971;

    // 0x181721d0b: add rdi, rsi
    rdi = v12164;

    // 0x181721d18: sub rdx, rdi
    rdx = v12770;

    // 0x181721d29: xor rbx, rax
    rbx = t290;

    // 0x181721d47: mov r11, r12
    r11 = v12611;

    // 0x181721d4a: xor r11, r10
    r11 = t291;

    // 0x181721d4d: imul r11, r10
    r11 = t292;

    // 0x181721d51: mov rcx, r11
    rcx = v12829;

    // 0x181721d54: shr rcx, 0x3c
    rcx = t293;

    // 0x181721d58: mov rbx, r11
    rbx = v12829;

    // 0x181721d5b: shr rbx, 0x20
    rbx = t294;

    // 0x181721d5f: shr rbx, cl
    rbx = t295;

    // 0x181721d62: xor rbx, r11
    rbx = t296;

    // 0x181721d65: imul rbx, r10
    rbx = t297;

    // 0x181721d69: xor rbx, rax
    rbx = t298;

    // 0x181721d87: mov r11, r12
    r11 = v12611;

    // 0x181721d8a: xor r11, r10
    r11 = t299;

    // 0x181721d8d: imul r11, r10
    r11 = t300;

    // 0x181721d91: mov rcx, r11
    rcx = v12901;

    // 0x181721d94: shr rcx, 0x3c
    rcx = t301;

    // 0x181721d98: mov rbx, r11
    rbx = v12901;

    // 0x181721d9b: shr rbx, 0x20
    rbx = t302;

    // 0x181721d9f: shr rbx, cl
    rbx = t303;

    // 0x181721da2: xor rbx, r11
    rbx = t304;

    // 0x181721da5: imul rbx, r10
    rbx = t305;

    // 0x181721da9: xor rbx, rax
    rbx = t306;

    // 0x181721db9: sete bl
    rbx = t307;

    // 0x181721dc6: mov r11, r12
    r11 = v12611;

    // 0x181721dc9: xor r11, r10
    r11 = t308;

    // 0x181721dcc: imul r11, r10
    r11 = t309;

    // 0x181721dd0: mov rcx, r11
    rcx = v12971;

    // 0x181721dd3: shr rcx, 0x3c
    rcx = t310;

    // 0x181721dd7: mov r12, r11
    r12 = v12971;

    // 0x181721dda: shr r12, 0x20
    r12 = t311;

    // 0x181721dde: shr r12, cl
    r12 = t312;

    // 0x181721de8: mov r15, qword ptr [rbp - 0x30]
    r15 = v11196;

    // 0x181721dec: mov r14, qword ptr [rbp - 0x50]
    r14 = v11220;

    // 0x181721df4: xor r12, r11
    r12 = t313;

    // 0x181721df7: imul r12, r10
    r12 = t314;

    // 0x181721dfb: xor r12, rax
    r12 = t315;

    // 0x181721dfe: sub r12, rsi
    r12 = v13028;

    // 0x181721e01: sub r12, r8
    r12 = v13035;

    // 0x181721e04: sub r12, r9
    r12 = v13043;

    // 0x181721e07: sub r12, rdx
    r12 = v13051;

    // 0x181721e14: add rax, r12
    rax = t316;

    // 0x181721e17: add rdi, qword ptr [rbp - 0xa8]
    rdi = v8917;

    // 0x181721e1e: add rdi, rdx
    rdi = v13077;

    // 0x181721e21: mov r14b, byte ptr [rbp - 1]
    r14 = t317;

    // 0x181721e25: mov ecx, r14d
    rcx = t318;

    // 0x181721e28: mov r11b, byte ptr [rbp - 2]
    r11 = t319;

    // 0x181721e2c: and cl, r11b
    rcx = t320;

    // 0x181721e2f: and cl, bl
    rcx = t321;

    // 0x181721e31: movzx r15d, cl
    r15 = t322;

    // 0x181721e38: mov r8, r13
    r8 = v12747;

    // 0x181721e50: add rdi, rax
    rdi = v13144;

    // 0x181721e57: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8930;

    // 0x181721e5b: mov rax, qword ptr [rbp - 0x120]
    rax = v9550;

    // 0x181721e62: sub rdx, rax
    rdx = v13171;

    // 0x181721e65: or r15, qword ptr [rbp - 0x90]
    r15 = v12780;

    // 0x181721e6c: mov r13, r15
    r13 = v13183;

    // 0x181721e6f: or r13, qword ptr [rbp - 0x40]
    r13 = v11447;

    // 0x181721e73: or r13, qword ptr [rbp - 0x38]
    r13 = v11884;

    // 0x181721e77: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12247;

    // 0x181721e7b: or r13, rdi
    r13 = v13206;

    // 0x181721e7e: mov r9, qword ptr [rbp - 0x18]
    r9 = v12725;

    // 0x181721e82: or r13, r9
    r13 = v13215;

    // 0x181721e89: add rdx, rax
    rdx = v13173;

    // 0x181721e9a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8943;

    // 0x181721ea1: imul rax, rdx
    rax = t323;

    // 0x181721ea5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9142;

    // 0x181721ea9: sub rax, rcx
    rax = t324;

    // 0x181721eac: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10636;

    // 0x181721eb3: imul rsi, rax
    rsi = v13257;

    // 0x181721eb7: add rsi, rcx
    rsi = t325;

    // 0x181721ec4: imul rax, rsi
    rax = t326;

    // 0x181721ed2: imul rcx, rsi
    rcx = t327;

    // 0x181721ed6: sub rax, rdx
    rax = t328;

    // 0x181721edd: sub rcx, rdx
    rcx = t329;

    // 0x181721ee0: sub rcx, rax
    rcx = v13303;

    // 0x181721ee7: add rcx, rax
    rcx = v13299;

    // 0x181721eea: add rdx, rcx
    rdx = v13249;

    // 0x181721efb: add rcx, rdx
    rcx = v13331;

    // 0x181721f08: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9077;

    // 0x181721f0f: sub rdi, r10
    rdi = v13374;

    // 0x181721f17: mov r12, qword ptr [rbp - 0x150]
    r12 = v9031;

    // 0x181721f1e: sbb r12, r9
    r12 = v13386;

    // 0x181721f21: and bl, r14b
    rbx = t330;

    // 0x181721f24: and bl, r11b
    rbx = t331;

    // 0x181721f27: mov rax, qword ptr [rbp - 0x48]
    rax = v8971;

    // 0x181721f2e: movzx edx, bl
    rdx = t332;

    // 0x181721f31: mov rsi, r8
    rsi = v13125;

    // 0x181721f38: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8999;

    // 0x181721f40: or rdx, rax
    rdx = v13448;

    // 0x181721f43: mov al, byte ptr [rbp - 7]
    rax = t333;

    // 0x181721f46: and al, byte ptr [rbp - 8]
    rax = t334;

    // 0x181721f49: and al, byte ptr [rbp - 9]
    rax = t335;

    // 0x181721f4c: movzx eax, al
    rax = t336;

    // 0x181721f51: or rax, rdx
    rax = v13455;

    // 0x181721f5a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9843;

    // 0x181721f64: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12313;

    // 0x181721f6e: mov dl, byte ptr [rbp - 5]
    rdx = t337;

    // 0x181721f71: or dl, byte ptr [rbp - 4]
    rdx = t338;

    // 0x181721f74: or dl, byte ptr [rbp - 6]
    rdx = t339;

    // 0x181721f7d: or rsi, rax
    rsi = v13489;

    // 0x181721f80: or rsi, r8
    rsi = v13518;

    // 0x181721f83: mov r14, r12
    r14 = v13388;

    // 0x181721f8a: mov rax, rsi
    rax = v13557;

    // 0x181721f90: mov r11, rdx
    r11 = v13573;

    // 0x181721f93: add r11, r14
    r11 = v13566;

    // 0x181721f96: add rax, r10
    rax = v13372;

    // 0x181721faa: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9103;

    // 0x181721fb1: sub rdx, r9
    rdx = v13618;

    // 0x181721fb9: mov rax, qword ptr [rbp - 0x170]
    rax = v9090;

    // 0x181721fc0: sbb rax, r10
    rax = v13630;

    // 0x181721fc7: mov r14, rax
    r14 = v13640;

    // 0x181721fca: mov rax, rsi
    rax = v13557;

    // 0x181721fd0: mov rdi, rax
    rdi = v13648;

    // 0x181721fd3: mov rax, rdx
    rax = v13649;

    // 0x181721fd6: add rax, r14
    rax = v13644;

    // 0x181721fd9: add rdi, r9
    rdi = v13616;

    // 0x181721fe6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v11999;

    // 0x181721fed: or rdi, qword ptr [rbp - 0xe8]
    rdi = t340;

    // 0x181721ff4: sete r9b
    r9 = t341;

    // 0x181721ff8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v12105;

    // 0x181721fff: and edi, r9d
    rdi = t342;

    // 0x181722002: mov r14, r15
    r14 = v13183;

    // 0x181722005: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9813;

    // 0x18172200c: or r14, r8
    r14 = v13722;

    // 0x18172200f: or r14, rdi
    r14 = t343;

    // 0x181722012: or r14, qword ptr [rbp - 0x18]
    r14 = v13731;

    // 0x181722020: imul r10, r14
    r10 = t344;

    // 0x18172202e: add r9, r10
    r9 = t345;

    // 0x181722031: imul r9, qword ptr [rbp - 0x60]
    r9 = t346;

    // 0x181722036: mov r10, qword ptr [rbp - 0x178]
    r10 = v9129;

    // 0x18172203d: mov rbx, qword ptr [rbp - 0x130]
    rbx = v10087;

    // 0x181722044: sub r10, rbx
    r10 = v13765;

    // 0x18172204b: add r10, rbx
    r10 = v13767;

    // 0x18172204e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v12495;

    // 0x181722055: or r15, qword ptr [rbp - 0xd0]
    r15 = v12295;

    // 0x18172205c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v10814;

    // 0x181722063: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9142;

    // 0x181722067: sub rdx, rbx
    rdx = v13800;

    // 0x18172206a: or edi, r8d
    rdi = t347;

    // 0x18172206d: or r15, qword ptr [rbp - 0xc8]
    r15 = v12388;

    // 0x181722074: mov r12, qword ptr [rbp - 0x128]
    r12 = v8798;

    // 0x18172207b: mov r15, qword ptr [rbp - 0x30]
    r15 = v13152;

    // 0x181722083: mov r15, qword ptr [rbp - 0x70]
    r15 = v13228;

    // 0x181722091: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13587;

    // 0x18172209f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13665;

    // 0x1817220c7: and eax, edi
    rax = t348;

    // 0x1817220c9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v13183;

    // 0x1817220d0: or rax, r8
    rax = v13946;

    // 0x1817220d3: imul rax, rdx
    rax = t349;

    // 0x1817220d7: add rax, rbx
    rax = v13962;

    // 0x1817220e2: mov rax, qword ptr [rbp - 0x188]
    rax = v9144;

    // 0x1817220e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9422;

    // 0x1817220f0: sub rax, rcx
    rax = v13985;

    // 0x1817220f7: add rax, rcx
    rax = v13987;

    // 0x181722102: mov rax, qword ptr [rbp - 0x190]
    rax = v9157;

    // 0x181722109: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9678;

    // 0x181722110: sub rax, rcx
    rax = v14020;

    // 0x181722117: add rax, rcx
    rax = v14022;

    // 0x181722122: mov rax, qword ptr [rbp - 0x198]
    rax = v9170;

    // 0x181722129: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9614;

    // 0x181722130: sub rax, rcx
    rax = v14055;

    // 0x181722137: add rax, rcx
    rax = v14057;

    // 0x181722142: mov rax, qword ptr [rbp - 0x1a0]
    rax = v9183;

    // 0x181722149: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10020;

    // 0x181722150: sub rax, rcx
    rax = v14090;

    // 0x181722157: add rax, rcx
    rax = v14092;

    // 0x18172215a: mov r9, rax
    r9 = v14106;

    // 0x181722167: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9209;

    // 0x18172216e: sub rdx, rcx
    rdx = v14120;

    // 0x181722176: mov rax, qword ptr [rbp - 0x1b0]
    rax = v9196;

    // 0x18172217d: sbb rax, rdi
    rax = v14132;

    // 0x181722184: mov r10, rax
    r10 = v14142;

    // 0x181722187: mov rax, rsi
    rax = v13557;

    // 0x18172218d: add rdx, r10
    rdx = v14146;

    // 0x181722190: add rax, rcx
    rax = v14118;

    // 0x1817221ae: mov rax, qword ptr [rbp - 0x68]
    rax = v9222;

    // 0x1817221c4: add rcx, rax
    rcx = v14212;

    // 0x1817221cf: mov rax, qword ptr [rbp - 0x1b8]
    rax = v9235;

    // 0x1817221d6: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9486;

    // 0x1817221dd: sub rax, rcx
    rax = v14243;

    // 0x1817221e4: add rax, rcx
    rax = v14245;

    // 0x1817221f9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10649;

    // 0x181722212: add rcx, qword ptr [rbp - 0x1c0]
    rcx = v14288;

    // 0x181722219: imul rcx, r14
    rcx = t350;

    // 0x18172221d: add rcx, rax
    rcx = t351;

    // 0x181722232: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8971;

    // 0x181722239: sub rcx, rbx
    rcx = v14327;

    // 0x181722256: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8917;

    // 0x18172225d: mov rdx, rsi
    rdx = v14361;

    // 0x181722260: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v8956;

    // 0x18172226a: mov rdi, rsi
    rdi = v14367;

    // 0x18172228a: add rdi, qword ptr [rbp - 0x100]
    rdi = t352;

    // 0x181722291: mov r10, qword ptr [rbp - 0x40]
    r10 = v11447;

    // 0x181722299: sub rdi, r8
    rdi = v14405;

    // 0x1817222a6: add r9, rdi
    r9 = t353;

    // 0x1817222a9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11884;

    // 0x1817222b1: or rdi, r10
    rdi = v14413;

    // 0x1817222b8: sub rdx, rbx
    rdx = v14363;

    // 0x1817222bf: sub rdx, rax
    rdx = v14454;

    // 0x1817222cf: mov r14, qword ptr [rbp - 0x80]
    r14 = v12247;

    // 0x1817222d7: add r10, rax
    r10 = v14484;

    // 0x1817222da: sub rdx, rax
    rdx = v14464;

    // 0x1817222f1: mov r15, qword ptr [rbp - 0x18]
    r15 = v12725;

    // 0x1817222f9: add r10, rax
    r10 = v14524;

    // 0x1817222fc: sub rdx, rax
    rdx = v14496;

    // 0x18172230c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v12780;

    // 0x181722317: add rax, r10
    rax = v14528;

    // 0x181722322: add r8, rcx
    r8 = v14354;

    // 0x181722332: add rax, r9
    rax = v14589;

    // 0x18172233d: add rsi, qword ptr [rbp - 0x108]
    rsi = v14379;

    // 0x181722379: add rcx, r8
    rcx = v14655;

    // 0x181722380: sub r8, rcx
    r8 = v14651;

    // 0x18172238d: add rdx, r8
    rdx = v14677;

    // 0x18172239b: sub r8, rdx
    r8 = v14669;

    // 0x1817223a8: add rsi, r8
    rsi = v14707;

    // 0x1817223af: sub r8, rsi
    r8 = v14699;

    // 0x1817223bc: add rdi, r8
    rdi = v14729;

    // 0x1817223c4: add rax, r11
    rax = v14365;

    // 0x1817223c7: add rax, rcx
    rax = v14743;

    // 0x1817223ca: add rax, rdx
    rax = v14751;

    // 0x1817223cd: add rax, rsi
    rax = v14759;

    // 0x1817223d0: add rax, rdi
    rax = v14767;

    // 0x1817223eb: pop rbp
    rbp = v7994;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14597;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14616;

    // 0x180390c4e: mov rsp, r12
    rsp = v13825;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t354;
    zmm0 = t355;
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;

    // 0x180390c85: mov r12, rsp
    r12 = v15617;

    // 0x1808df443: mov rbp, rsp
    rbp = v15709;

    // 0x1808df44d: mov rax, qword ptr [r12]
    rax = v15649;

    // 0x1808df464: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v15670;

    // 0x1808df4c3: mov rax, rcx
    rax = v15757;

    // 0x1808df4df: mov r9, rax
    r9 = v15837;

    // 0x1808df4fd: mov rax, rdi
    rax = v15875;

    // 0x1808df543: mov rdx, qword ptr [r12 + 0x78]
    rdx = v8129;

    // 0x1808df54f: mov rdx, qword ptr [r12 + 0x80]
    rdx = v13761;

    // 0x1808df55b: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v8180;

    // 0x1808df613: imul r8, r13
    r8 = v16160;

    // 0x1808df623: mov rsi, r10
    rsi = v16120;

    // 0x1808df626: mov r11, r10
    r11 = v16120;

    // 0x1808df63f: mov r10, rsi
    r10 = v16222;

    // 0x1808df646: or r9, r10
    r9 = v16176;

    // 0x1808df649: mov r10, r11
    r10 = v16185;

    // 0x1808df67d: add rdx, r11
    rdx = v16311;

    // 0x1808df692: add rax, rdx
    rax = v16353;

    // 0x1808df6b6: mov rsi, r8
    rsi = v16386;

    // 0x1808df6b9: mov r10, r8
    r10 = v16386;

    // 0x1808df6d6: or rax, rsi
    rax = v16401;

    // 0x1808df6dc: mov rsi, r10
    rsi = v16410;

    // 0x1808df6fe: or rax, rdx
    rax = v16505;

    // 0x1808df708: mov rdx, r11
    rdx = v16519;

    // 0x1808df712: imul rdx, r13
    rdx = v16523;

    // 0x1808df716: mov rsi, r10
    rsi = v16410;

    // 0x1808df731: mov rax, rdx
    rax = v16576;

    // 0x1808df734: mov r8, rdx
    r8 = v16576;

    // 0x1808df746: mov rsi, rax
    rsi = v16615;

    // 0x1808df74d: or r9, rsi
    r9 = v16580;

    // 0x1808df750: mov rsi, r8
    rsi = v16589;

    // 0x1808df76e: or r9, rax
    r9 = v16681;

    // 0x1808df78f: mov r14, r11
    r14 = v16519;

    // 0x1808df795: imul r14, r13
    r14 = v16736;

    // 0x1808df7a2: mov rax, r10
    rax = v16410;

    // 0x1808df7b6: mov r10, r8
    r10 = v16589;

    // 0x1808df7c4: mov rcx, rax
    rcx = v16760;

    // 0x1808df7c7: mov r13, rax
    r13 = v16760;

    // 0x1808df7fd: or rsi, rdx
    rsi = v16902;

    // 0x1808df803: mov rdx, r8
    rdx = v16589;

    // 0x1808df80a: mov r8, r13
    r8 = v16810;

    // 0x1808df866: or rsi, r12
    rsi = v17074;

    // 0x1808df873: mov rdx, rsi
    rdx = v17090;

    // 0x1808df876: mov r10, rsi
    r10 = v17090;

    // 0x1808df879: xor rdx, rax
    rdx = v17097;

    // 0x1808df880: mov rcx, rdx
    rcx = v17110;

    // 0x1808df887: mov rsi, rdx
    rsi = v17110;

    // 0x1808df89e: mov r8, r10
    r8 = v17101;

    // 0x1808df8a1: mov r12, r10
    r12 = v17101;

    // 0x1808df8a4: xor r8, rdx
    r8 = v17146;

    // 0x1808df8ab: mov rcx, r8
    rcx = v17159;

    // 0x1808df8b2: mov r10, r8
    r10 = v17159;

    // 0x1808df8ca: mov r11, rsi
    r11 = v17188;

    // 0x1808df8f1: mov rdx, r12
    rdx = v17150;

    // 0x1808df8fb: xor rdx, rax
    rdx = v17240;

    // 0x1808df902: mov rcx, rdx
    rcx = v17262;

    // 0x1808df909: mov r8, rdx
    r8 = v17262;

    // 0x1808df949: mov rdx, r12
    rdx = v17150;

    // 0x1808df94c: xor rdx, rax
    rdx = v17348;

    // 0x1808df953: mov rcx, rdx
    rcx = v17359;

    // 0x1808df95a: mov r8, rdx
    r8 = v17359;

    // 0x1808df997: imul rbx, rdx
    rbx = v16726;

    // 0x1808df99b: mov r10, rdx
    r10 = v17459;

    // 0x1808df9a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v15839;

    // 0x1808df9be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15837;

    // 0x1808df9c5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16131;

    // 0x1808df9e6: mov r9, qword ptr [rbp - 0x28]
    r9 = v16697;

    // 0x1808df9ea: mov rdi, r9
    rdi = v17539;

    // 0x1808df9fd: imul rcx, qword ptr [rbp - 0x40]
    rcx = v17522;

    // 0x1808dfa15: imul r8, r10
    r8 = v17553;

    // 0x1808dfa20: mov r11, qword ptr [rbp - 0x10]
    r11 = v15841;

    // 0x1808dfa2e: add rax, rdi
    rax = v17624;

    // 0x1808dfa4c: mov rcx, r9
    rcx = v17539;

    // 0x1808dfa5f: mov rcx, r11
    rcx = v17614;

    // 0x1808dfa80: imul rdx, r10
    rdx = v17669;

    // 0x1808dfad9: mov rsi, r12
    rsi = v17646;

    // 0x1808dfaeb: mov rax, r12
    rax = v17646;

    // 0x1808dfb3e: mov rsi, r12
    rsi = v17646;

    // 0x1808dfb4c: mov r13, r12
    r13 = v17646;

    // 0x1808dfbd2: mov r8, qword ptr [rbp - 0x28]
    r8 = v16697;

    // 0x1808dfbd6: mov rdx, r8
    rdx = v18216;

    // 0x1808dfbfa: imul rdi, qword ptr [rbp - 0x30]
    rdi = v18230;

    // 0x1808dfc1d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v17779;

    // 0x1808dfc49: mov rax, qword ptr [rbp - 0xb8]
    rax = v17877;

    // 0x1808dfc6a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v17841;

    // 0x1808dfd3f: imul rdx, qword ptr [rbp - 0x30]
    rdx = v18664;

    // 0x1808dfd4d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v17646;

    // 0x1808dfd59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17779;

    // 0x1808dfd62: mov rsi, rdx
    rsi = v18704;

    // 0x1808dfd81: mov rdi, rsi
    rdi = v18721;

    // 0x1808dfdb5: mov rax, r12
    rax = v18843;

    // 0x1808dfdbc: or r13, rax
    r13 = v18800;

    // 0x1808dfdbf: mov rax, qword ptr [rbp - 0x78]
    rax = v17841;

    // 0x1808dfddc: mov r9, qword ptr [rbp - 0xb8]
    r9 = v17877;

    // 0x1808dfe58: or r13, r10
    r13 = v19108;

    // 0x1808dfe65: mov r15, qword ptr [rbp - 0x20]
    r15 = v15837;

    // 0x1808dfe6c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16697;

    // 0x1808dfe91: mov r12, qword ptr [rbp - 0x30]
    r12 = v17470;

    // 0x1808dfe95: imul rcx, r12
    rcx = v19145;

    // 0x1808dfea6: mov rax, qword ptr [rbp - 0x78]
    rax = v17841;

    // 0x1808dfed9: mov r8, qword ptr [rbp - 0x128]
    r8 = v18016;

    // 0x1808dff10: mov r9, qword ptr [rbp - 0x90]
    r9 = v18268;

    // 0x1808dff17: mov r10, qword ptr [rbp - 0x88]
    r10 = v18627;

    // 0x1808dff2b: mov rax, qword ptr [rbp - 0xc8]
    rax = v17996;

    // 0x1808dff5b: mov r9, rdx
    r9 = v19347;

    // 0x1808dff6b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15899;

    // 0x1808dff7c: mov rcx, rdx
    rcx = v19479;

    // 0x1808dff7f: mov r8, rdx
    r8 = v19479;

    // 0x1808dff92: mov rcx, rsi
    rcx = v19475;

    // 0x1808dffa8: imul rdx, r12
    rdx = v19501;

    // 0x1808dffaf: mov r11, rsi
    r11 = v19541;

    // 0x1808dffdf: mov r10, rcx
    r10 = v19588;

    // 0x1808dffec: mov r8, qword ptr [rbp - 0x68]
    r8 = v15977;

    // 0x1808dfff0: mov rdi, r8
    rdi = v19600;

    // 0x1808dfff3: xor rdi, rsi
    rdi = t360;

    // 0x1808dfff6: imul rdi, rsi
    rdi = t361;

    // 0x1808dfffa: mov rcx, rdi
    rcx = v19611;

    // 0x1808dfffd: shr rcx, 0x3c
    rcx = t362;

    // 0x1808e0001: mov rdx, rdi
    rdx = v19611;

    // 0x1808e0004: shr rdx, 0x20
    rdx = t363;

    // 0x1808e0008: shr rdx, cl
    rdx = t364;

    // 0x1808e000b: imul rax, r12
    rax = v19570;

    // 0x1808e0012: mov rbx, r10
    rbx = v19644;

    // 0x1808e0015: xor rdx, rdi
    rdx = t365;

    // 0x1808e0018: imul rdx, rsi
    rdx = t366;

    // 0x1808e0026: mov rsi, r8
    rsi = v19600;

    // 0x1808e0029: mov r10, r8
    r10 = v19600;

    // 0x1808e002c: xor rsi, rax
    rsi = t367;

    // 0x1808e002f: imul rsi, rax
    rsi = t368;

    // 0x1808e0033: mov rcx, rsi
    rcx = v19678;

    // 0x1808e0036: shr rcx, 0x3c
    rcx = t369;

    // 0x1808e003a: mov rdi, rsi
    rdi = v19678;

    // 0x1808e003d: shr rdi, 0x20
    rdi = t370;

    // 0x1808e0041: shr rdi, cl
    rdi = t371;

    // 0x1808e0044: xor rdi, rsi
    rdi = t372;

    // 0x1808e0047: imul rdi, rax
    rdi = t373;

    // 0x1808e004b: xor rdi, rdx
    rdi = t374;

    // 0x1808e0058: mov r9, r10
    r9 = v19669;

    // 0x1808e005b: xor r9, r8
    r9 = t375;

    // 0x1808e005e: imul r9, r8
    r9 = t376;

    // 0x1808e0062: mov rcx, r9
    rcx = v19736;

    // 0x1808e0065: shr rcx, 0x3c
    rcx = t377;

    // 0x1808e0069: mov rsi, r9
    rsi = v19736;

    // 0x1808e006c: shr rsi, 0x20
    rsi = t378;

    // 0x1808e0070: shr rsi, cl
    rsi = t379;

    // 0x1808e007d: add rax, rdi
    rax = t380;

    // 0x1808e0080: xor rsi, r9
    rsi = t381;

    // 0x1808e0083: imul rsi, r8
    rsi = t382;

    // 0x1808e0087: xor rsi, rdx
    rsi = t383;

    // 0x1808e0094: mov r8, r10
    r8 = v19669;

    // 0x1808e0097: xor r8, rdi
    r8 = t384;

    // 0x1808e009a: imul r8, rdi
    r8 = t385;

    // 0x1808e009e: mov rcx, r8
    rcx = v19804;

    // 0x1808e00a1: shr rcx, 0x3c
    rcx = t386;

    // 0x1808e00a5: mov r9, r8
    r9 = v19804;

    // 0x1808e00a8: shr r9, 0x20
    r9 = t387;

    // 0x1808e00ac: shr r9, cl
    r9 = t388;

    // 0x1808e00b9: xor rcx, rsi
    rcx = t389;

    // 0x1808e00bc: xor r9, r8
    r9 = t390;

    // 0x1808e00bf: imul r9, rdi
    r9 = t391;

    // 0x1808e00c3: xor r9, rdx
    r9 = t392;

    // 0x1808e00d0: xor rdi, r9
    rdi = t393;

    // 0x1808e00d3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15839;

    // 0x1808e00ec: or rdi, rcx
    rdi = t394;

    // 0x1808e00ef: sete sil
    rsi = t395;

    // 0x1808e00fd: mov r8, r10
    r8 = v19669;

    // 0x1808e0100: xor r8, rdi
    r8 = t396;

    // 0x1808e0103: imul r8, rdi
    r8 = t397;

    // 0x1808e0107: mov rcx, r8
    rcx = v19928;

    // 0x1808e010a: shr rcx, 0x3c
    rcx = t398;

    // 0x1808e010e: mov r9, r8
    r9 = v19928;

    // 0x1808e0111: shr r9, 0x20
    r9 = t399;

    // 0x1808e0115: shr r9, cl
    r9 = t400;

    // 0x1808e0118: xor r9, r8
    r9 = t401;

    // 0x1808e011b: imul r9, rdi
    r9 = t402;

    // 0x1808e011f: xor r9, rdx
    r9 = t403;

    // 0x1808e0134: sete cl
    rcx = t404;

    // 0x1808e0137: and ecx, esi
    rcx = t405;

    // 0x1808e0139: mov rbx, rcx
    rbx = v19990;

    // 0x1808e014d: mov r11, qword ptr [rbp - 0x98]
    r11 = v15744;

    // 0x1808e0154: mov r8, r11
    r8 = v20012;

    // 0x1808e0157: xor r8, rsi
    r8 = v20010;

    // 0x1808e015e: mov rcx, r8
    rcx = v20023;

    // 0x1808e0165: mov rdi, r8
    rdi = v20023;

    // 0x1808e0179: mov r10, r11
    r10 = v20012;

    // 0x1808e017c: xor r10, r9
    r10 = v20052;

    // 0x1808e0183: mov rcx, r10
    rcx = v20063;

    // 0x1808e018a: mov rdx, r10
    rdx = v20063;

    // 0x1808e01bc: mov r8, r11
    r8 = v20012;

    // 0x1808e01bf: xor r8, rdi
    r8 = v20130;

    // 0x1808e01c6: mov rcx, r8
    rcx = v20141;

    // 0x1808e01cd: mov r9, r8
    r9 = v20141;

    // 0x1808e01f8: mov r9, r11
    r9 = v20012;

    // 0x1808e01fb: xor r9, r8
    r9 = v20197;

    // 0x1808e0202: mov rcx, r9
    rcx = v20208;

    // 0x1808e0209: mov r10, r9
    r10 = v20208;

    // 0x1808e022d: imul rax, rbx
    rax = t406;

    // 0x1808e0234: mov r8, qword ptr [rbp - 0x40]
    r8 = v15818;

    // 0x1808e024c: sub rsi, rax
    rsi = t407;

    // 0x1808e024f: imul rsi, r9
    rsi = v20299;

    // 0x1808e0261: mov r10, rcx
    r10 = v20322;

    // 0x1808e0272: mov r9, r11
    r9 = v20012;

    // 0x1808e0275: xor r9, rdi
    r9 = v20342;

    // 0x1808e027c: mov rcx, r9
    rcx = v20353;

    // 0x1808e0283: mov r8, r9
    r8 = v20353;

    // 0x1808e0297: add rsi, rax
    rsi = t408;

    // 0x1808e029a: sub r8, rsi
    r8 = t409;

    // 0x1808e02a7: add rcx, r8
    rcx = t410;

    // 0x1808e02ae: add rcx, rsi
    rcx = v20400;

    // 0x1808e02c5: sub rdx, rcx
    rdx = t411;

    // 0x1808e02da: add rcx, rdx
    rcx = v20430;

    // 0x1808e02e4: neg rcx
    rcx = t412;

    // 0x1808e02f4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16081;

    // 0x1808e02ff: mov rax, qword ptr [rbp - 0x50]
    rax = v16003;

    // 0x1808e0307: mov r10, rax
    r10 = v20549;

    // 0x1808e030f: mov rax, rsi
    rax = v20536;

    // 0x1808e0312: mov r8, rsi
    r8 = v20536;

    // 0x1808e031f: mov rsi, r10
    rsi = v20561;

    // 0x1808e0322: mov rbx, r10
    rbx = v20561;

    // 0x1808e0359: mov rax, r8
    rax = v20580;

    // 0x1808e0366: mov r8, rbx
    r8 = v20600;

    // 0x1808e03c9: mov rax, qword ptr [rbp - 0x50]
    rax = v16003;

    // 0x1808e03d1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16081;

    // 0x1808e0434: mov rdx, r13
    rdx = v21035;

    // 0x1808e043e: mov rcx, rdx
    rcx = v21053;

    // 0x1808e0445: mov r11, rdx
    r11 = v21053;

    // 0x1808e0459: mov rdi, r13
    rdi = v21035;

    // 0x1808e0463: mov rcx, rdi
    rcx = v21093;

    // 0x1808e046a: mov r8, rdi
    r8 = v21093;

    // 0x1808e048c: mov rsi, r8
    rsi = v21144;

    // 0x1808e048f: mov r9, qword ptr [rbp - 0x140]
    r9 = v20496;

    // 0x1808e0496: sub rsi, r9
    rsi = t413;

    // 0x1808e04a3: mov r8, r13
    r8 = v21035;

    // 0x1808e04ad: mov rcx, r8
    rcx = v21185;

    // 0x1808e04b4: mov rdx, r8
    rdx = v21185;

    // 0x1808e04c8: add rax, rsi
    rax = t414;

    // 0x1808e04df: mov rdi, r13
    rdi = v21035;

    // 0x1808e04e9: mov rcx, rdi
    rcx = v21253;

    // 0x1808e04f0: mov r8, rdi
    r8 = v21253;

    // 0x1808e0535: mov rcx, r13
    rcx = v21336;

    // 0x1808e053c: mov rdi, r13
    rdi = v21336;

    // 0x1808e054d: mov r8, qword ptr [rbp - 0x158]
    r8 = v19871;

    // 0x1808e055a: mov r8, qword ptr [rbp - 0x80]
    r8 = v19886;

    // 0x1808e0590: mov r15, rsi
    r15 = v21416;

    // 0x1808e059d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v17150;

    // 0x1808e05a4: xor rsi, rdx
    rsi = v21429;

    // 0x1808e05ab: mov rcx, rsi
    rcx = v21440;

    // 0x1808e05b2: mov rdi, rsi
    rdi = v21440;

    // 0x1808e05bc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v20515;

    // 0x1808e05c3: sub rcx, rax
    rcx = v21469;

    // 0x1808e05d0: add rcx, r8
    rcx = t415;

    // 0x1808e05d3: mov r8, rcx
    r8 = v21481;

    // 0x1808e05eb: mov rcx, rdi
    rcx = v21502;

    // 0x1808e05ee: sub rcx, r9
    rcx = t416;

    // 0x1808e05f1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15837;

    // 0x1808e05f5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15839;

    // 0x1808e0603: mov r12, rdx
    r12 = v21541;

    // 0x1808e0606: sub rcx, rax
    rcx = v21522;

    // 0x1808e0609: sub rcx, r8
    rcx = v21549;

    // 0x1808e0616: add rdx, rcx
    rdx = t417;

    // 0x1808e0619: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20430;

    // 0x1808e061d: add rcx, qword ptr [rbp - 0x138]
    rcx = t418;

    // 0x1808e0624: add rcx, qword ptr [rbp - 0x150]
    rcx = v21577;

    // 0x1808e062b: add rcx, rax
    rcx = v21585;

    // 0x1808e062e: add rcx, r8
    rcx = v21593;

    // 0x1808e0631: mov rax, qword ptr [rbp - 0x30]
    rax = v17470;

    // 0x1808e063b: mov r13, rax
    r13 = v21611;

    // 0x1808e063e: add rcx, rdx
    rcx = v21601;

    // 0x1808e064f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v15925;

    // 0x1808e065e: mov r8, qword ptr [rbp - 0xd8]
    r8 = v15912;

    // 0x1808e0692: or r11, rsi
    r11 = v21716;

    // 0x1808e0695: mov rdx, r8
    rdx = v21661;

    // 0x1808e0698: imul rdx, r11
    rdx = v21730;

    // 0x1808e069c: mov rsi, rdi
    rsi = v21649;

    // 0x1808e069f: imul rsi, r11
    rsi = v21736;

    // 0x1808e06c1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v15951;

    // 0x1808e06d0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v15938;

    // 0x1808e06da: imul rdx, r11
    rdx = v21798;

    // 0x1808e06de: imul rsi, r11
    rsi = v21786;

    // 0x1808e06f6: mov r14, qword ptr [rbp - 0xb0]
    r14 = v17646;

    // 0x1808e0713: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17779;

    // 0x1808e072e: mov rax, r14
    rax = v21852;

    // 0x1808e0739: mov r8, r14
    r8 = v21852;

    // 0x1808e076f: mov r9, r14
    r9 = v21852;

    // 0x1808e0776: mov r10, r14
    r10 = v21852;

    // 0x1808e07c2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v20322;

    // 0x1808e07c6: or rsi, qword ptr [rbp - 0x88]
    rsi = v20279;

    // 0x1808e07cd: mov rax, qword ptr [rbp - 0xf0]
    rax = v15964;

    // 0x1808e07d4: sub rax, rcx
    rax = t419;

    // 0x1808e07db: mov rdx, r12
    rdx = v21547;

    // 0x1808e07de: mov rdi, qword ptr [rbp - 0x40]
    rdi = v20468;

    // 0x1808e07e2: or rdx, rdi
    rdx = v22198;

    // 0x1808e07e5: or rdx, rsi
    rdx = v22168;

    // 0x1808e07e8: mov r8, rsi
    r8 = v22168;

    // 0x1808e07eb: or rdx, r15
    rdx = v22207;

    // 0x1808e07ee: or rdx, r13
    rdx = v22216;

    // 0x1808e07f1: imul rax, rdx
    rax = v22177;

    // 0x1808e07f5: add rax, rcx
    rax = t420;

    // 0x1808e07ff: mov rax, qword ptr [rbp - 0x180]
    rax = v16107;

    // 0x1808e0806: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v15990;

    // 0x1808e080d: sub rax, rcx
    rax = t421;

    // 0x1808e0810: imul rax, rsi
    rax = v22257;

    // 0x1808e0814: add rax, rcx
    rax = t422;

    // 0x1808e0817: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16081;

    // 0x1808e081b: sub rcx, rax
    rcx = t423;

    // 0x1808e081e: mov rsi, r15
    rsi = v21427;

    // 0x1808e0821: mov rbx, r15
    rbx = v21427;

    // 0x1808e0824: or rsi, rdi
    rsi = v22198;

    // 0x1808e082b: mov r15, qword ptr [rbp - 0x170]
    r15 = v16589;

    // 0x1808e0832: mov r9, r15
    r9 = v22302;

    // 0x1808e0835: sub r9, rax
    r9 = t424;

    // 0x1808e0838: add rax, rsi
    rax = v22269;

    // 0x1808e083b: sub r9, rsi
    r9 = v22306;

    // 0x1808e0842: mov rcx, r13
    rcx = v21622;

    // 0x1808e0845: or rcx, r12
    rcx = v21547;

    // 0x1808e084c: add r9, rax
    r9 = v22314;

    // 0x1808e0856: mov rax, qword ptr [rbp - 0x178]
    rax = v16760;

    // 0x1808e085d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16003;

    // 0x1808e0861: sub rcx, rax
    rcx = v22375;

    // 0x1808e0864: mov r12, rdi
    r12 = v22198;

    // 0x1808e086a: mov rsi, r8
    rsi = v22214;

    // 0x1808e0874: mov rdi, rbx
    rdi = v22289;

    // 0x1808e0889: add r10, rax
    r10 = v22373;

    // 0x1808e088c: mov rax, qword ptr [rbp - 0x188]
    rax = v16016;

    // 0x1808e0893: mov r9, rax
    r9 = v22451;

    // 0x1808e0896: sub r9, r14
    r9 = v22453;

    // 0x1808e0899: mov r8, r9
    r8 = v22455;

    // 0x1808e08a0: mov rsi, r14
    rsi = v21852;

    // 0x1808e08a3: add rsi, r8
    rsi = v22465;

    // 0x1808e08b4: sub rax, rsi
    rax = v22481;

    // 0x1808e08bb: add rsi, rax
    rsi = v22493;

    // 0x1808e08be: add rax, r8
    rax = v22465;

    // 0x1808e08c1: sub r9, rax
    r9 = v22455;

    // 0x1808e08c4: mov rax, qword ptr [rbp - 0x68]
    rax = v15977;

    // 0x1808e08c8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v17486;

    // 0x1808e08cf: sub rax, rcx
    rax = v22521;

    // 0x1808e08d2: imul rax, rdx
    rax = v22525;

    // 0x1808e08d6: add rax, rcx
    rax = v22533;

    // 0x1808e08dd: mov r8, rbx
    r8 = v22289;

    // 0x1808e08f2: mov rax, rcx
    rax = v22523;

    // 0x1808e0906: mov r12, rax
    r12 = v22610;

    // 0x1808e090d: or rbx, r12
    rbx = v22577;

    // 0x1808e0937: or rbx, r12
    rbx = v22681;

    // 0x1808e093e: sub rbx, rsi
    rbx = v22695;

    // 0x1808e0945: sub rbx, r8
    rbx = v22699;

    // 0x1808e0948: sub r9, r8
    r9 = v22513;

    // 0x1808e094b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v21547;

    // 0x1808e0953: add rax, rbx
    rax = v22727;

    // 0x1808e0956: sub r9, rbx
    r9 = v22717;

    // 0x1808e0959: mov r14, qword ptr [rbp - 0x30]
    r14 = v21622;

    // 0x1808e0961: add r9, rax
    r9 = v22731;

    // 0x1808e0964: mov rax, qword ptr [rbp - 0xf8]
    rax = v16029;

    // 0x1808e096b: sub rax, r15
    rax = v22761;

    // 0x1808e0972: add rax, r15
    rax = v22302;

    // 0x1808e0990: mov r15, qword ptr [rbp - 0x100]
    r15 = v16042;

    // 0x1808e09a1: or rbx, rdi
    rbx = v22815;

    // 0x1808e09a4: mov rdi, rbx
    rdi = v22822;

    // 0x1808e09b5: mov rax, rdi
    rax = v22831;

    // 0x1808e09bc: add rax, rsi
    rax = v22809;

    // 0x1808e09c3: mov rdx, r15
    rdx = v22807;

    // 0x1808e09e2: mov rsi, r15
    rsi = v22807;

    // 0x1808e09e9: add rdx, rdi
    rdx = v22873;

    // 0x1808e09ec: add rsi, rdi
    rsi = v22851;

    // 0x1808e09f3: add rax, rdx
    rax = v22903;

    // 0x1808e09f6: sub rsi, rdx
    rsi = v22895;

    // 0x1808e09f9: mov rcx, r14
    rcx = v22747;

    // 0x1808e0a00: add rsi, rax
    rsi = v22907;

    // 0x1808e0a18: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v16068;

    // 0x1808e0a2c: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v16055;

    // 0x1808e0a4a: imul rsi, r11
    rsi = v22981;

    // 0x1808e0a51: adc rdi, rdx
    rdi = v22967;

    // 0x1808e0a72: mov r13, qword ptr [rbp - 0x198]
    r13 = v16120;

    // 0x1808e0a79: mov rax, qword ptr [rbp - 0x70]
    rax = v16081;

    // 0x1808e0a84: add r13, rax
    r13 = v23054;

    // 0x1808e0a94: mov rcx, qword ptr [rbp - 0x130]
    rcx = v16094;

    // 0x1808e0aad: mov rdi, rbx
    rdi = v23091;

    // 0x1808e0ab4: add rdi, rax
    rdi = v23087;

    // 0x1808e0abd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v17646;

    // 0x1808e0ac9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17779;

    // 0x1808e0aed: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v17877;

    // 0x1808e0b08: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17841;

    // 0x1808e0b2b: mov rax, qword ptr [rbp - 0x128]
    rax = v18016;

    // 0x1808e0b61: mov rax, qword ptr [rbp - 0x28]
    rax = v21624;

    // 0x1808e0b65: lea rax, [r8 + rax + 0x524c0]
    rax = t425;

    // 0x1808e0b71: mov r11, qword ptr [rbp - 0x190]
    r11 = v15626;

    // 0x1808e0b7b: mov rax, qword ptr [rbp - 0xd0]
    rax = v21742;

    // 0x1808e0b86: mov rax, qword ptr [rbp - 0xd8]
    rax = v21761;

    // 0x1808e0b91: mov rax, qword ptr [rbp - 0xe0]
    rax = v21814;

    // 0x1808e0b9c: mov rax, qword ptr [rbp - 0xe8]
    rax = v21833;

    // 0x1808e0ba7: mov rax, qword ptr [rbp - 0xf0]
    rax = v22234;

    // 0x1808e0bb2: mov rax, qword ptr [rbp - 0x68]
    rax = v22537;

    // 0x1808e0bbd: mov rax, qword ptr [rbp - 0xa8]
    rax = v22354;

    // 0x1808e0bd9: mov rax, qword ptr [rbp - 0xf8]
    rax = v22775;

    // 0x1808e0be7: mov rax, qword ptr [rbp - 0x100]
    rax = v22929;

    // 0x1808e0bfc: mov rax, qword ptr [rbp - 0x50]
    rax = v23023;

    // 0x1808e0c0e: mov r13, r11
    r13 = v23358;

    // 0x1808e0c11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17996;

    // 0x1808e0c46: mov rsi, qword ptr [rbp - 0x130]
    rsi = v16094;

    // 0x1808e0c4d: mov rcx, rsi
    rcx = v23602;

    // 0x1808e0c65: mov rcx, rsi
    rcx = v23602;

    // 0x1808e0c6c: add rax, rbx
    rax = v23618;

    // 0x1808e0c6f: add rcx, rbx
    rcx = v23598;

    // 0x1808e0c72: mov r15, qword ptr [rbp - 0x48]
    r15 = v21547;

    // 0x1808e0c7a: add rdi, rax
    rdi = v23646;

    // 0x1808e0c7d: sub rcx, rax
    rcx = v23636;

    // 0x1808e0c80: mov r12, qword ptr [rbp - 0x30]
    r12 = v21622;

    // 0x1808e0c88: add rcx, rdi
    rcx = v23650;

    // 0x1808e0c9c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v19990;

    // 0x1808e0ca3: imul rax, rbx
    rax = t426;

    // 0x1808e0cb1: add rcx, rax
    rcx = t427;

    // 0x1808e0cb4: imul rcx, qword ptr [rbp - 0x10]
    rcx = v23701;

    // 0x1808e0cb9: sub rax, rcx
    rax = t428;

    // 0x1808e0cc6: lea rsi, [rax + rdx]
    rsi = t429;

    // 0x1808e0ccf: sub rax, rsi
    rax = v23713;

    // 0x1808e0cd2: lea rdi, [rax + r8]
    rdi = t430;

    // 0x1808e0cd6: mov r9, qword ptr [rbp - 0x80]
    r9 = v22289;

    // 0x1808e0cec: mov r11, qword ptr [rbp - 0x138]
    r11 = v15731;

    // 0x1808e0d0a: add r10, r9
    r10 = v23777;

    // 0x1808e0d14: mov r10, qword ptr [rbp - 0x98]
    r10 = v21144;

    // 0x1808e0d1b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v21502;

    // 0x1808e0d35: mov r11, r10
    r11 = v23826;

    // 0x1808e0d49: add r10, r9
    r10 = v23838;

    // 0x1808e0d5d: imul r9, rbx
    r9 = t431;

    // 0x1808e0d61: sub rax, rdi
    rax = v23729;

    // 0x1808e0d64: add rdx, rax
    rdx = t432;

    // 0x1808e0d6b: sub rax, rdx
    rax = v23875;

    // 0x1808e0d6e: add rax, r8
    rax = t433;

    // 0x1808e0d75: add r9, qword ptr [rbp - 0xc0]
    r9 = t434;

    // 0x1808e0d7c: add r9, rcx
    r9 = t435;

    // 0x1808e0d7f: add r9, rsi
    r9 = v23923;

    // 0x1808e0d82: add r9, rdi
    r9 = v23931;

    // 0x1808e0d85: add r9, rdx
    r9 = v23939;

    // 0x1808e0d88: add r9, rax
    r9 = v23947;

    // 0x1808e0d95: add rax, r9
    rax = t436;

    // 0x1808e0d98: add rax, qword ptr [rbp - 0x20]
    rax = t437;

    // 0x1808e0d9c: mov r12, r13
    r12 = v23545;

    // 0x1808e0da6: pop rbp
    rbp = v14809;

    // 0x1803c8155: mov rsp, r12
    rsp = v23981;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13362;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v23423;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v23436;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v23449;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v22443;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13966;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v22753;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v23484;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v23497;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v23068;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v23672;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v14304;

    // 0x1803c8165: ret
    rsp = 0x7fff001ff360;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t445;
    *(uint8_t*)0x7fff001fee7e = t446;
    *(uint8_t*)0x7fff001fee7d = t447;
    *(uint8_t*)0x7fff001fee7c = t448;
    *(uint8_t*)0x7fff001fee7b = t449;
    *(uint8_t*)0x7fff001fee7a = t450;
    *(uint8_t*)0x7fff001fee79 = t451;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t452;
    *(uint8_t*)0x7fff001fee26 = t453;
    *(uint8_t*)0x7fff001fee25 = t454;
    *(uint8_t*)0x7fff001fee24 = t455;
    *(uint8_t*)0x7fff001fee23 = t456;
    *(uint8_t*)0x7fff001fee22 = t457;
    *(uint8_t*)0x7fff001fee21 = t458;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t459;
    *(uint8_t*)0x7fff001feebe = t460;
    *(uint8_t*)0x7fff001feebd = t461;
    *(uint8_t*)0x7fff001feebc = t462;
    *(uint8_t*)0x7fff001feebb = t463;
    *(uint8_t*)0x7fff001feeba = t464;
    *(uint8_t*)0x7fff001feeb9 = t465;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t466;
    *(uint8_t*)0x7fff001feec6 = t467;
    *(uint8_t*)0x7fff001feec5 = t468;
    *(uint8_t*)0x7fff001feec4 = t469;
    *(uint8_t*)0x7fff001feec3 = t470;
    *(uint8_t*)0x7fff001feec2 = t471;
    *(uint8_t*)0x7fff001feec1 = t472;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t473;
    *(uint8_t*)0x7fff001feee6 = t474;
    *(uint8_t*)0x7fff001feee5 = t475;
    *(uint8_t*)0x7fff001feee4 = t476;
    *(uint8_t*)0x7fff001feee3 = t477;
    *(uint8_t*)0x7fff001feee2 = t478;
    *(uint8_t*)0x7fff001feee1 = t479;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t480;
    *(uint8_t*)0x7fff001feefe = t481;
    *(uint8_t*)0x7fff001feefd = t482;
    *(uint8_t*)0x7fff001feefc = t483;
    *(uint8_t*)0x7fff001feefb = t484;
    *(uint8_t*)0x7fff001feefa = t485;
    *(uint8_t*)0x7fff001feef9 = t486;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t487;
    *(uint8_t*)0x7fff001fef0e = t488;
    *(uint8_t*)0x7fff001fef0d = t489;
    *(uint8_t*)0x7fff001fef0c = t490;
    *(uint8_t*)0x7fff001fef0b = t491;
    *(uint8_t*)0x7fff001fef0a = t492;
    *(uint8_t*)0x7fff001fef09 = t493;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t494;
    *(uint8_t*)0x7fff001fef36 = t495;
    *(uint8_t*)0x7fff001fef35 = t496;
    *(uint8_t*)0x7fff001fef34 = t497;
    *(uint8_t*)0x7fff001fef33 = t498;
    *(uint8_t*)0x7fff001fef32 = t499;
    *(uint8_t*)0x7fff001fef31 = t500;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t501;
    *(uint8_t*)0x7fff001fef66 = t502;
    *(uint8_t*)0x7fff001fef65 = t503;
    *(uint8_t*)0x7fff001fef64 = t504;
    *(uint8_t*)0x7fff001fef63 = t505;
    *(uint8_t*)0x7fff001fef62 = t506;
    *(uint8_t*)0x7fff001fef61 = t507;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t508;
    *(uint8_t*)0x7fff001fef7e = t509;
    *(uint8_t*)0x7fff001fef7d = t510;
    *(uint8_t*)0x7fff001fef7c = t511;
    *(uint8_t*)0x7fff001fef7b = t512;
    *(uint8_t*)0x7fff001fef7a = t513;
    *(uint8_t*)0x7fff001fef79 = t514;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t515;
    *(uint8_t*)0x7fff001fefbe = t516;
    *(uint8_t*)0x7fff001fefbd = t517;
    *(uint8_t*)0x7fff001fefbc = t518;
    *(uint8_t*)0x7fff001fefbb = t519;
    *(uint8_t*)0x7fff001fefba = t520;
    *(uint8_t*)0x7fff001fefb9 = t521;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a537a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18163cd1e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18163cd2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804d9f3b: push rbp
    *(uint8_t*)0x7fff001fee37 = t515;
    *(uint8_t*)0x7fff001fee36 = t516;
    *(uint8_t*)0x7fff001fee35 = t517;
    *(uint8_t*)0x7fff001fee34 = t518;
    *(uint8_t*)0x7fff001fee33 = t519;
    *(uint8_t*)0x7fff001fee32 = t520;
    *(uint8_t*)0x7fff001fee31 = t521;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804d9f5d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc94ac86e40b0840c;

    // 0x1804d9f70: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeb13d75d90c5e704;

    // 0x1804d9f77: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2827;

    // 0x1804d9f8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x401664212bf558a6;

    // 0x1804da048: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t522;
    *(uint8_t*)0x7fff001fedc6 = t523;
    *(uint8_t*)0x7fff001fedc5 = t524;
    *(uint8_t*)0x7fff001fedc4 = t525;
    *(uint8_t*)0x7fff001fedc3 = t526;
    *(uint8_t*)0x7fff001fedc2 = t527;
    *(uint8_t*)0x7fff001fedc1 = t528;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1804da071: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v3033;

    // 0x1804da0c3: cmp r10, rax
    *(bytes<0>*)<sym> = t536;

    // 0x1804da0ca: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3219;

    // 0x1804da0ee: and ecx, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1804da0f0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v3243;

    // 0x1804da10a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t545;
    *(uint8_t*)0x7fff001fed3e = t546;
    *(uint8_t*)0x7fff001fed3d = t547;
    *(uint8_t*)0x7fff001fed3c = t548;
    *(uint8_t*)0x7fff001fed3b = t549;
    *(uint8_t*)0x7fff001fed3a = t550;
    *(uint8_t*)0x7fff001fed39 = t551;
    *(uint64_t*)0x7fff001fed38 = v3267;

    // 0x1804da11b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t552;
    *(uint8_t*)0x7fff001fedde = t553;
    *(uint8_t*)0x7fff001feddd = t554;
    *(uint8_t*)0x7fff001feddc = t555;
    *(uint8_t*)0x7fff001feddb = t556;
    *(uint8_t*)0x7fff001fedda = t557;
    *(uint8_t*)0x7fff001fedd9 = t558;
    *(uint64_t*)0x7fff001fedd8 = v3288;

    // 0x1804da127: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t559;
    *(uint8_t*)0x7fff001fed4e = t560;
    *(uint8_t*)0x7fff001fed4d = t561;
    *(uint8_t*)0x7fff001fed4c = t562;
    *(uint8_t*)0x7fff001fed4b = t563;
    *(uint8_t*)0x7fff001fed4a = t564;
    *(uint8_t*)0x7fff001fed49 = t565;
    *(uint64_t*)0x7fff001fed48 = v3301;

    // 0x1804da146: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t566;
    *(uint8_t*)0x7fff001fee2e = t567;
    *(uint8_t*)0x7fff001fee2d = t568;
    *(uint8_t*)0x7fff001fee2c = t569;
    *(uint8_t*)0x7fff001fee2b = t570;
    *(uint8_t*)0x7fff001fee2a = t571;
    *(uint8_t*)0x7fff001fee29 = t572;
    *(uint64_t*)0x7fff001fee28 = v3318;

    // 0x1804da152: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3331;

    // 0x1804da16e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3348;

    // 0x1804da17a: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t573;
    *(uint8_t*)0x7fff001fedce = t574;
    *(uint8_t*)0x7fff001fedcd = t575;
    *(uint8_t*)0x7fff001fedcc = t576;
    *(uint8_t*)0x7fff001fedcb = t577;
    *(uint8_t*)0x7fff001fedca = t578;
    *(uint8_t*)0x7fff001fedc9 = t579;
    *(uint64_t*)0x7fff001fedc8 = v3361;

    // 0x1804da188: mov qword ptr [r14 + r8], rax
    *(uint8_t*)0x7fff001fed27 = t580;
    *(uint8_t*)0x7fff001fed26 = t581;
    *(uint8_t*)0x7fff001fed25 = t582;
    *(uint8_t*)0x7fff001fed24 = t583;
    *(uint8_t*)0x7fff001fed23 = t584;
    *(uint8_t*)0x7fff001fed22 = t585;
    *(uint8_t*)0x7fff001fed21 = t586;
    *(uint64_t*)0x7fff001fed20 = v3314;

    // 0x1804da1c0: mov qword ptr [r8 + rax], r9
    *(uint8_t*)0x7fff001fed27 = t587;
    *(uint8_t*)0x7fff001fed26 = t588;
    *(uint8_t*)0x7fff001fed25 = t589;
    *(uint8_t*)0x7fff001fed24 = t590;
    *(uint8_t*)0x7fff001fed23 = t591;
    *(uint8_t*)0x7fff001fed22 = t592;
    *(uint8_t*)0x7fff001fed21 = t593;
    *(uint64_t*)0x7fff001fed20 = v3316;

    // 0x1804da1fb: mov qword ptr [r8 + rax], rbx
    *(uint8_t*)0x7fff001fed27 = t594;
    *(uint8_t*)0x7fff001fed26 = t595;
    *(uint8_t*)0x7fff001fed25 = t596;
    *(uint8_t*)0x7fff001fed24 = t597;
    *(uint8_t*)0x7fff001fed23 = t598;
    *(uint8_t*)0x7fff001fed22 = t599;
    *(uint8_t*)0x7fff001fed21 = t600;
    *(uint64_t*)0x7fff001fed20 = v3346;

    // 0x1804da209: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1804da22d: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x1804da25f: cmp r13, 8
    *(bytes<0>*)<sym> = t601;

    // 0x1804da263: mov r8d, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x1804da266: adc r8d, 0
    *(bytes<0>*)<sym> = t603;

    // 0x1804da278: mov qword ptr [r14 + rax], r15
    *(uint64_t*)0x7fff001fed20 = v3644;

    // 0x1804da2c8: mov qword ptr [r8 + r12], rax
    *(uint8_t*)0xf = t604;
    *(uint8_t*)0xe = t605;
    *(uint8_t*)0xd = t606;
    *(uint8_t*)0xc = t607;
    *(uint8_t*)0xb = t608;
    *(uint8_t*)0xa = t609;
    *(uint8_t*)0x9 = t610;
    *(uint64_t*)0x8 = v3762;

    // 0x1804da312: mov qword ptr [r8 + rax], rcx
    *(uint8_t*)0x7 = t611;
    *(uint8_t*)0x6 = t612;
    *(uint8_t*)0x5 = t613;
    *(uint8_t*)0x4 = t614;
    *(uint8_t*)0x3 = t615;
    *(uint8_t*)0x2 = t616;
    *(uint8_t*)0x1 = t617;
    *(uint64_t*)0x0 = v3286;

    // 0x1804da334: cmp rax, rbx
    *(bytes<0>*)<sym> = t618;

    // 0x1804da337: adc r11d, 0
    *(bytes<0>*)<sym> = t619;

    // 0x1804da384: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x17 = t620;
    *(uint8_t*)0x16 = t621;
    *(uint8_t*)0x15 = t622;
    *(uint8_t*)0x14 = t623;
    *(uint8_t*)0x13 = t624;
    *(uint8_t*)0x12 = t625;
    *(uint8_t*)0x11 = t626;
    *(uint64_t*)0x10 = v4015;

    // 0x1804da3f7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x67 = t627;
    *(uint8_t*)0x66 = t628;
    *(uint8_t*)0x65 = t629;
    *(uint8_t*)0x64 = t630;
    *(uint8_t*)0x63 = t631;
    *(uint8_t*)0x62 = t632;
    *(uint8_t*)0x61 = t633;
    *(uint64_t*)0x60 = v4162;

    // 0x1804da526: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff0df = t634;
    *(uint8_t*)0x7fff001ff0de = t635;
    *(uint8_t*)0x7fff001ff0dd = t636;
    *(uint8_t*)0x7fff001ff0dc = t637;
    *(uint8_t*)0x7fff001ff0db = t638;
    *(uint8_t*)0x7fff001ff0da = t639;
    *(uint8_t*)0x7fff001ff0d9 = t640;
    *(uint64_t*)0x7fff001ff0d8 = v4522;

    // 0x1804da5f1: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3490;

    // 0x1804da61a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4806;

    // 0x1804da65e: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4898;

    // 0x1804da69c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t641;
    *(uint8_t*)0x7fff001fee26 = t642;
    *(uint8_t*)0x7fff001fee25 = t643;
    *(uint8_t*)0x7fff001fee24 = t644;
    *(uint8_t*)0x7fff001fee23 = t645;
    *(uint8_t*)0x7fff001fee22 = t646;
    *(uint8_t*)0x7fff001fee21 = t647;
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x1804da739: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5153;

    // 0x1804da792: cmp r15, rax
    *(bytes<0>*)<sym> = 0x38bd8c2f276e6813;

    // 0x1804da7ca: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v5322;

    // 0x1804da7db: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v5353;

    // 0x1804da8ae: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5615;

    // 0x1804da8fa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4b797e0d35aeca8;

    // 0x1804da90a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5722;

    // 0x1804da93d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5791;

    // 0x1804daa28: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6061;

    // 0x1804daa69: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x2bca585dccfa94ca;

    // 0x1804daa87: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb95c3a9034848064;

    // 0x1804daabb: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v6238;

    // 0x1804daac9: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v6267;

    // 0x1804dab0a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t648;
    *(uint8_t*)0x7fff001fede6 = t649;
    *(uint8_t*)0x7fff001fede5 = t650;
    *(uint8_t*)0x7fff001fede4 = t651;
    *(uint8_t*)0x7fff001fede3 = t652;
    *(uint8_t*)0x7fff001fede2 = t653;
    *(uint8_t*)0x7fff001fede1 = t654;
    *(uint64_t*)0x7fff001fede0 = v6359;

    // 0x1804dab27: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t655;
    *(uint8_t*)0x7fff001fedf6 = t656;
    *(uint8_t*)0x7fff001fedf5 = t657;
    *(uint8_t*)0x7fff001fedf4 = t658;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v6390;

    // 0x1804dab4a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6427;

    // 0x1804dab71: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t662;
    *(uint8_t*)0x7fff001fed86 = t663;
    *(uint8_t*)0x7fff001fed85 = t664;
    *(uint8_t*)0x7fff001fed84 = t665;
    *(uint8_t*)0x7fff001fed83 = t666;
    *(uint8_t*)0x7fff001fed82 = t667;
    *(uint8_t*)0x7fff001fed81 = t668;
    *(uint64_t*)0x7fff001fed80 = v6460;

    // 0x1804dab8f: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v6495;

    // 0x1804dac07: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6598;

    // 0x1804dac25: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6517;

    // 0x1804dac30: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t669;
    *(uint8_t*)0x7fff001fed7e = t670;
    *(uint8_t*)0x7fff001fed7d = t671;
    *(uint8_t*)0x7fff001fed7c = t672;
    *(uint8_t*)0x7fff001fed7b = t673;
    *(uint8_t*)0x7fff001fed7a = t674;
    *(uint8_t*)0x7fff001fed79 = t675;
    *(uint64_t*)0x7fff001fed78 = v6656;

    // 0x1804dac48: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6687;

    // 0x1804dac7b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6736;

    // 0x1804daca2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6761;

    // 0x1804dacb7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbb = 0xd1;
    *(uint8_t*)0x7fff001fedba = 0x52;
    *(uint8_t*)0x7fff001fedb9 = 0xa0;
    *(uint64_t*)0x7fff001fedb8 = v6778;

    // 0x1804dad14: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t676;
    *(uint8_t*)0x7fff001fee06 = t677;
    *(uint8_t*)0x7fff001fee05 = t678;
    *(uint8_t*)0x7fff001fee04 = t679;
    *(uint8_t*)0x7fff001fee03 = t680;
    *(uint8_t*)0x7fff001fee02 = t681;
    *(uint8_t*)0x7fff001fee01 = t682;
    *(uint64_t*)0x7fff001fee00 = v6883;

    // 0x1804dad53: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v6944;

    // 0x1804dad83: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v7005;

    // 0x1804dada1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7040;

    // 0x1804dadb2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t683;
    *(uint8_t*)0x7fff001fedc6 = t684;
    *(uint8_t*)0x7fff001fedc5 = t685;
    *(uint8_t*)0x7fff001fedc4 = t686;
    *(uint8_t*)0x7fff001fedc3 = t687;
    *(uint8_t*)0x7fff001fedc2 = t688;
    *(uint8_t*)0x7fff001fedc1 = t689;
    *(uint64_t*)0x7fff001fedc0 = v7066;

    // 0x1804dadc0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7087;

    // 0x1804dadd6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7127;

    // 0x1804dae0e: add qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t676;
    *(uint8_t*)0x7fff001fee06 = t677;
    *(uint8_t*)0x7fff001fee05 = t678;
    *(uint8_t*)0x7fff001fee04 = t679;
    *(uint8_t*)0x7fff001fee03 = t680;
    *(uint8_t*)0x7fff001fee02 = t681;
    *(uint8_t*)0x7fff001fee01 = t682;
    *(uint64_t*)0x7fff001fee00 = v6883;

    // 0x1804dae19: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t690;
    *(uint8_t*)0x7fff001feda6 = t691;
    *(uint8_t*)0x7fff001feda5 = t692;
    *(uint8_t*)0x7fff001feda4 = t693;
    *(uint8_t*)0x7fff001feda3 = t694;
    *(uint8_t*)0x7fff001feda2 = t695;
    *(uint8_t*)0x7fff001feda1 = t696;
    *(uint64_t*)0x7fff001feda0 = v7213;

    // 0x1804dae39: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v6981;

    // 0x1804dae75: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t697;
    *(uint8_t*)0x7fff001fee2e = t698;
    *(uint8_t*)0x7fff001fee2d = t699;
    *(uint8_t*)0x7fff001fee2c = t700;
    *(uint8_t*)0x7fff001fee2b = t701;
    *(uint8_t*)0x7fff001fee2a = t702;
    *(uint8_t*)0x7fff001fee29 = t703;
    *(uint64_t*)0x7fff001fee28 = v7299;

    // 0x1804dae8e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7336;

    // 0x1804daee5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7466;

    // 0x1804daf1a: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v7536;

    // 0x1804daf1d: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t711;
    *(uint8_t*)0x7fff001fee7e = t712;
    *(uint8_t*)0x7fff001fee7d = t713;
    *(uint8_t*)0x7fff001fee7c = t714;
    *(uint8_t*)0x7fff001fee7b = t715;
    *(uint8_t*)0x7fff001fee7a = t716;
    *(uint8_t*)0x7fff001fee79 = t717;
    *(uint64_t*)0x7fff001fee78 = v7526;

    // 0x1804daf46: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t718;
    *(uint8_t*)0x7fff001feebe = t719;
    *(uint8_t*)0x7fff001feebd = t720;
    *(uint8_t*)0x7fff001feebc = t721;
    *(uint8_t*)0x7fff001feebb = t722;
    *(uint8_t*)0x7fff001feeba = t723;
    *(uint8_t*)0x7fff001feeb9 = t724;
    *(uint64_t*)0x7fff001feeb8 = v7610;

    // 0x1804daf54: mov qword ptr [rsi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t725;
    *(uint8_t*)0x7fff001feec6 = t726;
    *(uint8_t*)0x7fff001feec5 = t727;
    *(uint8_t*)0x7fff001feec4 = t728;
    *(uint8_t*)0x7fff001feec3 = t729;
    *(uint8_t*)0x7fff001feec2 = t730;
    *(uint8_t*)0x7fff001feec1 = t731;
    *(uint64_t*)0x7fff001feec0 = v7639;

    // 0x1804dafb3: mov qword ptr [rsi + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t732;
    *(uint8_t*)0x7fff001fef06 = t733;
    *(uint8_t*)0x7fff001fef05 = t734;
    *(uint8_t*)0x7fff001fef04 = t735;
    *(uint8_t*)0x7fff001fef03 = t736;
    *(uint8_t*)0x7fff001fef02 = t737;
    *(uint8_t*)0x7fff001fef01 = t738;
    *(uint64_t*)0x7fff001fef00 = v7733;

    // 0x1804dafea: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v7800;

    // 0x1804daffe: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7821;

    // 0x18001bc22: push r15
    *(uint8_t*)0x7fff001feff7 = t746;
    *(uint8_t*)0x7fff001feff6 = t747;
    *(uint8_t*)0x7fff001feff5 = t748;
    *(uint8_t*)0x7fff001feff4 = t749;
    *(uint8_t*)0x7fff001feff3 = t750;
    *(uint8_t*)0x7fff001feff2 = t751;
    *(uint8_t*)0x7fff001feff1 = t752;
    *(uint64_t*)0x7fff001feff0 = v7960;

    // 0x18001bc24: push r14
    *(uint8_t*)0x7fff001fefef = t753;
    *(uint8_t*)0x7fff001fefee = t754;
    *(uint8_t*)0x7fff001fefed = t755;
    *(uint8_t*)0x7fff001fefec = t756;
    *(uint8_t*)0x7fff001fefeb = t757;
    *(uint8_t*)0x7fff001fefea = t758;
    *(uint8_t*)0x7fff001fefe9 = t759;
    *(uint64_t*)0x7fff001fefe8 = v7964;

    // 0x18001bc26: push r13
    *(uint8_t*)0x7fff001fefe7 = t760;
    *(uint8_t*)0x7fff001fefe6 = t761;
    *(uint8_t*)0x7fff001fefe5 = t762;
    *(uint8_t*)0x7fff001fefe4 = t763;
    *(uint8_t*)0x7fff001fefe3 = t764;
    *(uint8_t*)0x7fff001fefe2 = t765;
    *(uint8_t*)0x7fff001fefe1 = t766;
    *(uint64_t*)0x7fff001fefe0 = v7984;

    // 0x18001bc28: push r12
    *(uint64_t*)0x7fff001fefd8 = v7974;

    // 0x18001bc2a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t767;
    *(uint8_t*)0x7fff001fefd6 = t768;
    *(uint8_t*)0x7fff001fefd5 = t769;
    *(uint8_t*)0x7fff001fefd4 = t770;
    *(uint8_t*)0x7fff001fefd3 = t771;
    *(uint8_t*)0x7fff001fefd2 = t772;
    *(uint8_t*)0x7fff001fefd1 = t773;
    *(uint64_t*)0x7fff001fefd0 = v7980;

    // 0x18001bc2b: push rdi
    *(uint8_t*)0x7fff001fefcf = t774;
    *(uint8_t*)0x7fff001fefce = t775;
    *(uint8_t*)0x7fff001fefcd = t776;
    *(uint8_t*)0x7fff001fefcc = t777;
    *(uint8_t*)0x7fff001fefcb = t778;
    *(uint8_t*)0x7fff001fefca = t779;
    *(uint8_t*)0x7fff001fefc9 = t780;
    *(uint64_t*)0x7fff001fefc8 = v7938;

    // 0x18001bc2c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t781;
    *(uint8_t*)0x7fff001fefc6 = t782;
    *(uint8_t*)0x7fff001fefc5 = t783;
    *(uint8_t*)0x7fff001fefc4 = t784;
    *(uint8_t*)0x7fff001fefc3 = t785;
    *(uint8_t*)0x7fff001fefc2 = t786;
    *(uint8_t*)0x7fff001fefc1 = t787;
    *(uint64_t*)0x7fff001fefc0 = v7972;

    // 0x18001bc59: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803b1eb1: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b1eb6;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t788;
    *(uint8_t*)0x7fff001fee4e = t789;
    *(uint8_t*)0x7fff001fee4d = t790;
    *(uint8_t*)0x7fff001fee4c = t791;
    *(uint8_t*)0x7fff001fee4b = t792;
    *(uint8_t*)0x7fff001fee4a = t793;
    *(uint8_t*)0x7fff001fee49 = t794;
    *(uint64_t*)0x7fff001fee48 = v8165;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8110;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8234;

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
    *(uint8_t*)0x7fff001fee7f = t795;
    *(uint8_t*)0x7fff001fee7e = t796;
    *(uint8_t*)0x7fff001fee7d = t797;
    *(uint8_t*)0x7fff001fee7c = t798;
    *(uint8_t*)0x7fff001fee7b = t799;
    *(uint8_t*)0x7fff001fee7a = t800;
    *(uint8_t*)0x7fff001fee79 = t801;
    *(uint64_t*)0x7fff001fee78 = v8136;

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
    *(uint64_t*)0x7fff001fee28 = v8248;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t802;
    *(uint8_t*)0x7fff001fee26 = t803;
    *(uint8_t*)0x7fff001fee25 = t804;
    *(uint8_t*)0x7fff001fee24 = t805;
    *(uint8_t*)0x7fff001fee23 = t806;
    *(uint8_t*)0x7fff001fee22 = t807;
    *(uint8_t*)0x7fff001fee21 = t808;
    *(uint64_t*)0x7fff001fee20 = v8162;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8359;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t809;
    *(uint8_t*)0x7fff001feebe = t810;
    *(uint8_t*)0x7fff001feebd = t811;
    *(uint8_t*)0x7fff001feebc = t812;
    *(uint8_t*)0x7fff001feebb = t813;
    *(uint8_t*)0x7fff001feeba = t814;
    *(uint8_t*)0x7fff001feeb9 = t815;
    *(uint64_t*)0x7fff001feeb8 = v8129;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t816;
    *(uint8_t*)0x7fff001feec6 = t817;
    *(uint8_t*)0x7fff001feec5 = t818;
    *(uint8_t*)0x7fff001feec4 = t819;
    *(uint8_t*)0x7fff001feec3 = t820;
    *(uint8_t*)0x7fff001feec2 = t821;
    *(uint8_t*)0x7fff001feec1 = t822;
    *(uint64_t*)0x7fff001feec0 = v7954;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7956;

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
    *(uint8_t*)0x7fff001feee7 = t823;
    *(uint8_t*)0x7fff001feee6 = t824;
    *(uint8_t*)0x7fff001feee5 = t825;
    *(uint8_t*)0x7fff001feee4 = t826;
    *(uint8_t*)0x7fff001feee3 = t827;
    *(uint8_t*)0x7fff001feee2 = t828;
    *(uint8_t*)0x7fff001feee1 = t829;
    *(uint64_t*)0x7fff001feee0 = v8180;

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
    *(uint8_t*)0x7fff001feeff = t830;
    *(uint8_t*)0x7fff001feefe = t831;
    *(uint8_t*)0x7fff001feefd = t832;
    *(uint8_t*)0x7fff001feefc = t833;
    *(uint8_t*)0x7fff001feefb = t834;
    *(uint8_t*)0x7fff001feefa = t835;
    *(uint8_t*)0x7fff001feef9 = t836;
    *(uint64_t*)0x7fff001feef8 = v8177;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8375;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8523;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t837;
    *(uint8_t*)0x7fff001fef0e = t838;
    *(uint8_t*)0x7fff001fef0d = t839;
    *(uint8_t*)0x7fff001fef0c = t840;
    *(uint8_t*)0x7fff001fef0b = t841;
    *(uint8_t*)0x7fff001fef0a = t842;
    *(uint8_t*)0x7fff001fef09 = t843;
    *(uint64_t*)0x7fff001fef08 = v7966;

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
    *(uint8_t*)0x7fff001fef37 = t844;
    *(uint8_t*)0x7fff001fef36 = t845;
    *(uint8_t*)0x7fff001fef35 = t846;
    *(uint8_t*)0x7fff001fef34 = t847;
    *(uint8_t*)0x7fff001fef33 = t848;
    *(uint8_t*)0x7fff001fef32 = t849;
    *(uint8_t*)0x7fff001fef31 = t850;
    *(uint64_t*)0x7fff001fef30 = v8372;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8171;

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
    *(uint8_t*)0x7fff001fef67 = t851;
    *(uint8_t*)0x7fff001fef66 = t852;
    *(uint8_t*)0x7fff001fef65 = t853;
    *(uint8_t*)0x7fff001fef64 = t854;
    *(uint8_t*)0x7fff001fef63 = t855;
    *(uint8_t*)0x7fff001fef62 = t856;
    *(uint8_t*)0x7fff001fef61 = t857;
    *(uint64_t*)0x7fff001fef60 = v8168;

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
    *(uint8_t*)0x7fff001fef7f = t858;
    *(uint8_t*)0x7fff001fef7e = t859;
    *(uint8_t*)0x7fff001fef7d = t860;
    *(uint8_t*)0x7fff001fef7c = t861;
    *(uint8_t*)0x7fff001fef7b = t862;
    *(uint8_t*)0x7fff001fef7a = t863;
    *(uint8_t*)0x7fff001fef79 = t864;
    *(uint64_t*)0x7fff001fef78 = v8174;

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
    *(uint64_t*)0x7fff001fefb0 = v8536;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t865;
    *(uint8_t*)0x7fff001fefbe = t866;
    *(uint8_t*)0x7fff001fefbd = t867;
    *(uint8_t*)0x7fff001fefbc = t868;
    *(uint8_t*)0x7fff001fefbb = t869;
    *(uint8_t*)0x7fff001fefba = t870;
    *(uint8_t*)0x7fff001fefb9 = t871;
    *(uint64_t*)0x7fff001fefb8 = v7994;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7998;

    // 0x1803b1ec0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8802;

    // 0x180ca5024: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8835;

    // 0x180ca5035: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8856;

    // 0x181721013: push rbp
    *(uint8_t*)0x7fff001fee37 = t865;
    *(uint8_t*)0x7fff001fee36 = t866;
    *(uint8_t*)0x7fff001fee35 = t867;
    *(uint8_t*)0x7fff001fee34 = t868;
    *(uint8_t*)0x7fff001fee33 = t869;
    *(uint8_t*)0x7fff001fee32 = t870;
    *(uint8_t*)0x7fff001fee31 = t871;
    *(uint64_t*)0x7fff001fee30 = v7994;

    // 0x181721022: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe2;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0xf6;
    *(uint8_t*)0x7fff001fed8c = 0x16;
    *(uint8_t*)0x7fff001fed8b = 0x63;
    *(uint8_t*)0x7fff001fed8a = 0xf4;
    *(uint8_t*)0x7fff001fed89 = 0xf7;
    *(uint64_t*)0x7fff001fed88 = v8917;

    // 0x18172102e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t872;
    *(uint8_t*)0x7fff001fedc6 = t873;
    *(uint8_t*)0x7fff001fedc5 = t874;
    *(uint8_t*)0x7fff001fedc4 = t875;
    *(uint8_t*)0x7fff001fedc3 = t876;
    *(uint8_t*)0x7fff001fedc2 = t877;
    *(uint8_t*)0x7fff001fedc1 = t878;
    *(uint64_t*)0x7fff001fedc0 = v8930;

    // 0x181721037: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t879;
    *(uint8_t*)0x7fff001fecee = t880;
    *(uint8_t*)0x7fff001feced = t881;
    *(uint8_t*)0x7fff001fecec = t882;
    *(uint8_t*)0x7fff001feceb = t883;
    *(uint8_t*)0x7fff001fecea = t884;
    *(uint8_t*)0x7fff001fece9 = t885;
    *(uint64_t*)0x7fff001fece8 = v8943;

    // 0x181721043: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v8956;

    // 0x181721073: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdca5a5919b42614e;

    // 0x18172109c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9031;

    // 0x1817210aa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8999;

    // 0x1817210b9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9077;

    // 0x1817210c5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9090;

    // 0x1817210d1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9103;

    // 0x1817210e0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t886;
    *(uint8_t*)0x7fff001fedd6 = t887;
    *(uint8_t*)0x7fff001fedd5 = t888;
    *(uint8_t*)0x7fff001fedd4 = t889;
    *(uint8_t*)0x7fff001fedd3 = t890;
    *(uint8_t*)0x7fff001fedd2 = t891;
    *(uint8_t*)0x7fff001fedd1 = t892;
    *(uint64_t*)0x7fff001fedd0 = v9116;

    // 0x1817210ec: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t893;
    *(uint8_t*)0x7fff001fecbe = t894;
    *(uint8_t*)0x7fff001fecbd = t895;
    *(uint8_t*)0x7fff001fecbc = t896;
    *(uint8_t*)0x7fff001fecbb = t897;
    *(uint8_t*)0x7fff001fecba = t898;
    *(uint8_t*)0x7fff001fecb9 = t899;
    *(uint64_t*)0x7fff001fecb8 = v9129;

    // 0x181721103: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t900;
    *(uint8_t*)0x7fff001fecae = t901;
    *(uint8_t*)0x7fff001fecad = t902;
    *(uint8_t*)0x7fff001fecac = t903;
    *(uint8_t*)0x7fff001fecab = t904;
    *(uint8_t*)0x7fff001fecaa = t905;
    *(uint8_t*)0x7fff001feca9 = t906;
    *(uint64_t*)0x7fff001feca8 = v9144;

    // 0x181721112: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v9157;

    // 0x181721121: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t907;
    *(uint8_t*)0x7fff001fec9e = t908;
    *(uint8_t*)0x7fff001fec9d = t909;
    *(uint8_t*)0x7fff001fec9c = t910;
    *(uint8_t*)0x7fff001fec9b = t911;
    *(uint8_t*)0x7fff001fec9a = t912;
    *(uint8_t*)0x7fff001fec99 = t913;
    *(uint64_t*)0x7fff001fec98 = v9170;

    // 0x181721130: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t914;
    *(uint8_t*)0x7fff001fec96 = t915;
    *(uint8_t*)0x7fff001fec95 = t916;
    *(uint8_t*)0x7fff001fec94 = t917;
    *(uint8_t*)0x7fff001fec93 = t918;
    *(uint8_t*)0x7fff001fec92 = t919;
    *(uint8_t*)0x7fff001fec91 = t920;
    *(uint64_t*)0x7fff001fec90 = v9183;

    // 0x18172113f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9196;

    // 0x18172114e: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v9209;

    // 0x18172115d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x94;
    *(uint8_t*)0x7fff001fedce = 0xd0;
    *(uint8_t*)0x7fff001fedcd = 0x49;
    *(uint8_t*)0x7fff001fedcc = 0xbb;
    *(uint8_t*)0x7fff001fedcb = 0x13;
    *(uint8_t*)0x7fff001fedca = 0x31;
    *(uint8_t*)0x7fff001fedc9 = 0x11;
    *(uint64_t*)0x7fff001fedc8 = v9222;

    // 0x181721169: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t921;
    *(uint8_t*)0x7fff001fec7e = t922;
    *(uint8_t*)0x7fff001fec7d = t923;
    *(uint8_t*)0x7fff001fec7c = t924;
    *(uint8_t*)0x7fff001fec7b = t925;
    *(uint8_t*)0x7fff001fec7a = t926;
    *(uint8_t*)0x7fff001fec79 = t927;
    *(uint64_t*)0x7fff001fec78 = v9235;

    // 0x181721178: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9248;

    // 0x181721238: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9422;

    // 0x181721277: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9486;

    // 0x1817212b6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9550;

    // 0x1817212f5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9614;

    // 0x181721334: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9678;

    // 0x181721368: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v8969;

    // 0x1817213a3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa14b603e25e19c4d;

    // 0x1817213aa: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9813;

    // 0x1817213be: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xa14b603e25e19c4e;

    // 0x1817213c5: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9843;

    // 0x1817213d3: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t928;
    *(uint8_t*)0x7fff001fedde = t929;
    *(uint8_t*)0x7fff001feddd = t930;
    *(uint8_t*)0x7fff001feddc = t931;
    *(uint8_t*)0x7fff001feddb = t932;
    *(uint8_t*)0x7fff001fedda = t933;
    *(uint8_t*)0x7fff001fedd9 = t934;
    *(uint64_t*)0x7fff001fedd8 = v9142;

    // 0x1817213e8: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t935;
    *(uint8_t*)0x7fff001fee1e = t936;
    *(uint8_t*)0x7fff001fee1d = t937;
    *(uint8_t*)0x7fff001fee1c = t938;
    *(uint8_t*)0x7fff001fee1b = t939;
    *(uint8_t*)0x7fff001fee1a = t940;
    *(uint8_t*)0x7fff001fee19 = t941;
    *(uint64_t*)0x7fff001fee18 = v9887;

    // 0x1817213ec: cmp r15, rdx
    *(bytes<0>*)<sym> = t942;

    // 0x1817213ef: adc r14d, 0
    *(bytes<0>*)<sym> = t943;

    // 0x181721423: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x44;
    *(uint8_t*)0x7fff001fedee = 0xe8;
    *(uint8_t*)0x7fff001feded = 0x5;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0xd0;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0xc3;
    *(uint64_t*)0x7fff001fede8 = v8971;

    // 0x181721427: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8373227c328a8084;

    // 0x18172142e: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10005;

    // 0x181721443: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10020;

    // 0x181721493: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10118;

    // 0x1817214cb: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10087;

    // 0x1817214d5: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817214db: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181721510: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v8798;

    // 0x181721610: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10636;

    // 0x18172161a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10649;

    // 0x181721636: cmp rax, rcx
    *(bytes<0>*)<sym> = t944;

    // 0x18172163d: adc ecx, 0
    *(bytes<0>*)<sym> = t945;

    // 0x181721698: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10814;

    // 0x1817216ab: cmp rax, 0x19
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817217ed: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11196;

    // 0x181721803: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11220;

    // 0x18172184c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x725c4742278deece;

    // 0x1817218be: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11447;

    // 0x1817218cf: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11377;

    // 0x1817218e7: cmp rdi, rax
    *(bytes<0>*)<sym> = t946;

    // 0x18172192b: cmp rdi, rax
    *(bytes<0>*)<sym> = t947;

    // 0x181721932: mov byte ptr [rbp - 9], r9b
    *(uint8_t*)0x7fff001fee27 = t948;
    *(uint8_t*)0x7fff001fee27 = t948;

    // 0x181721972: cmp r11, rax
    *(bytes<0>*)<sym> = t949;

    // 0x181721979: mov byte ptr [rbp - 7], r8b
    *(uint8_t*)0x7fff001fee29 = t950;
    *(uint8_t*)0x7fff001fee29 = t950;

    // 0x1817219ac: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t951;
    *(uint8_t*)0x7fff001fed36 = t952;
    *(uint8_t*)0x7fff001fed35 = t953;
    *(uint8_t*)0x7fff001fed34 = t954;
    *(uint8_t*)0x7fff001fed33 = t955;
    *(uint8_t*)0x7fff001fed32 = t956;
    *(uint8_t*)0x7fff001fed31 = t957;
    *(uint64_t*)0x7fff001fed30 = v11714;

    // 0x181721a33: movzx ecx, r9b
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x181721a3a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11884;

    // 0x181721a52: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t960;
    *(uint8_t*)0x7fff001fed4e = t961;
    *(uint8_t*)0x7fff001fed4d = t962;
    *(uint8_t*)0x7fff001fed4c = t963;
    *(uint8_t*)0x7fff001fed4b = t964;
    *(uint8_t*)0x7fff001fed4a = t965;
    *(uint8_t*)0x7fff001fed49 = t966;
    *(uint64_t*)0x7fff001fed48 = v11915;

    // 0x181721a5d: mov byte ptr [rbp - 6], r8b
    *(uint8_t*)0x7fff001fee2a = t967;
    *(uint8_t*)0x7fff001fee2a = t967;

    // 0x181721a9d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t968;
    *(uint8_t*)0x7fff001fed56 = t969;
    *(uint8_t*)0x7fff001fed55 = t970;
    *(uint8_t*)0x7fff001fed54 = t971;
    *(uint8_t*)0x7fff001fed53 = t972;
    *(uint8_t*)0x7fff001fed52 = t973;
    *(uint8_t*)0x7fff001fed51 = t974;
    *(uint64_t*)0x7fff001fed50 = v11999;

    // 0x181721aa7: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t975;
    *(uint8_t*)0x7fff001fee2b = t975;

    // 0x181721ae5: cmp r15, rax
    *(bytes<0>*)<sym> = t976;

    // 0x181721af1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12105;

    // 0x181721afc: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t977;
    *(uint8_t*)0x7fff001fee2c = t977;

    // 0x181721b5e: movzx ecx, bl
    *(bytes<0>*)<sym> = t978;
    *(bytes<0>*)<sym> = t979;

    // 0x181721b67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12247;

    // 0x181721b8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12295;

    // 0x181721b9b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12313;

    // 0x181721bde: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12388;

    // 0x181721be9: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181721c33: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12495;

    // 0x181721c41: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x181721c70: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x80;
    *(uint8_t*)0x7fff001fed46 = 0x66;
    *(uint8_t*)0x7fff001fed45 = 0x9;
    *(uint8_t*)0x7fff001fed44 = 0xb7;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0xc5;
    *(uint8_t*)0x7fff001fed41 = 0x26;
    *(uint64_t*)0x7fff001fed40 = v12573;

    // 0x181721cef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12725;

    // 0x181721d1e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12780;

    // 0x181721d36: cmp rbx, rcx
    *(bytes<0>*)<sym> = t980;

    // 0x181721d39: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t981;
    *(uint8_t*)0x7fff001fee2e = t981;

    // 0x181721d76: cmp rbx, rcx
    *(bytes<0>*)<sym> = t982;

    // 0x181721d79: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t983;
    *(uint8_t*)0x7fff001fee2f = t983;

    // 0x181721db6: cmp rbx, rcx
    *(bytes<0>*)<sym> = t984;

    // 0x181721df0: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001fec57 = 0xce;
    *(uint8_t*)0x7fff001fec56 = 0x10;
    *(uint8_t*)0x7fff001fec55 = 0x47;
    *(uint8_t*)0x7fff001fec54 = 0x12;
    *(uint8_t*)0x7fff001fec53 = 0x38;
    *(uint8_t*)0x7fff001fec52 = 0x7d;
    *(uint8_t*)0x7fff001fec51 = 0xc3;
    *(uint64_t*)0x7fff001fec50 = v13004;

    // 0x181721e25: mov ecx, r14d
    *(bytes<0>*)<sym> = t985;

    // 0x181721e31: movzx r15d, cl
    *(bytes<0>*)<sym> = t986;
    *(bytes<0>*)<sym> = t987;

    // 0x181721e3f: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13118;

    // 0x181721e53: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x39;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0xd2;
    *(uint8_t*)0x7fff001fee04 = 0x8d;
    *(uint8_t*)0x7fff001fee03 = 0xb0;
    *(uint8_t*)0x7fff001fee02 = 0xc5;
    *(uint8_t*)0x7fff001fee01 = 0xe0;
    *(uint64_t*)0x7fff001fee00 = v13152;

    // 0x181721e8c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13228;

    // 0x181721ef4: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13183;

    // 0x181721f2e: movzx edx, bl
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t989;

    // 0x181721f4c: movzx eax, al
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t991;

    // 0x181721f99: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13587;

    // 0x181721fdc: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13665;

    // 0x181721fff: and edi, r9d
    *(bytes<0>*)<sym> = t992;

    // 0x18172206a: or edi, r8d
    *(bytes<0>*)<sym> = t993;

    // 0x18172207f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0xd2;
    *(uint8_t*)0x7fff001fee44 = 0x8d;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0xc5;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v13827;

    // 0x181722087: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13840;

    // 0x18172208c: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t994;
    *(uint8_t*)0x7fff001fee7e = t995;
    *(uint8_t*)0x7fff001fee7d = t996;
    *(uint8_t*)0x7fff001fee7c = t997;
    *(uint8_t*)0x7fff001fee7b = t998;
    *(uint8_t*)0x7fff001fee7a = t999;
    *(uint8_t*)0x7fff001fee79 = t1000;
    *(uint64_t*)0x7fff001fee78 = v13362;

    // 0x181722095: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v13864;

    // 0x18172209a: mov qword ptr [r12 + 0x60], r11
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13606;

    // 0x1817220a3: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v13888;

    // 0x1817220a8: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13684;

    // 0x1817220ad: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t1001;
    *(uint8_t*)0x7fff001feec6 = t1002;
    *(uint8_t*)0x7fff001feec5 = t1003;
    *(uint8_t*)0x7fff001feec4 = t1004;
    *(uint8_t*)0x7fff001feec3 = t1005;
    *(uint8_t*)0x7fff001feec2 = t1006;
    *(uint8_t*)0x7fff001feec1 = t1007;
    *(uint64_t*)0x7fff001feec0 = v13761;

    // 0x1817220b5: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13781;

    // 0x1817220c7: and eax, edi
    *(bytes<0>*)<sym> = t1008;

    // 0x1817220da: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t1009;
    *(uint8_t*)0x7fff001fef0e = t1010;
    *(uint8_t*)0x7fff001fef0d = t1011;
    *(uint8_t*)0x7fff001fef0c = t1012;
    *(uint8_t*)0x7fff001fef0b = t1013;
    *(uint8_t*)0x7fff001fef0a = t1014;
    *(uint8_t*)0x7fff001fef09 = t1015;
    *(uint64_t*)0x7fff001fef08 = v13966;

    // 0x1817220fa: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14001;

    // 0x18172211a: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14036;

    // 0x18172213a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v14071;

    // 0x181722196: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v14114;

    // 0x18172219e: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14163;

    // 0x1817221a6: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14171;

    // 0x1817221c7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0xbb;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v14224;

    // 0x1817221e7: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v14259;

    // 0x181722220: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t1016;
    *(uint8_t*)0x7fff001fefd6 = t1017;
    *(uint8_t*)0x7fff001fefd5 = t1018;
    *(uint8_t*)0x7fff001fefd4 = t1019;
    *(uint8_t*)0x7fff001fefd3 = t1020;
    *(uint8_t*)0x7fff001fefd2 = t1021;
    *(uint8_t*)0x7fff001fefd1 = t1022;
    *(uint64_t*)0x7fff001fefd0 = v14304;

    // 0x18172231a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14560;

    // 0x181722335: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14597;

    // 0x181722344: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v14616;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v14813;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1023;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff337 = v14569;
    *(uint8_t*)0x7fff001ff336 = v14570;
    *(uint8_t*)0x7fff001ff335 = v14571;
    *(uint8_t*)0x7fff001ff334 = v14572;
    *(uint8_t*)0x7fff001ff333 = v14573;
    *(uint8_t*)0x7fff001ff332 = v14574;
    *(uint8_t*)0x7fff001ff331 = v14575;
    *(uint8_t*)0x7fff001ff32f = v14313;
    *(uint8_t*)0x7fff001ff32e = v14314;
    *(uint8_t*)0x7fff001ff32d = v14315;
    *(uint8_t*)0x7fff001ff32c = v14316;
    *(uint8_t*)0x7fff001ff32b = v14317;
    *(uint8_t*)0x7fff001ff32a = v14318;
    *(uint8_t*)0x7fff001ff329 = v14319;
    *(uint128_t*)0x7fff001ff328 = v14839;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x94d049bb133111eb;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1024;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff267 = v13975;
    *(uint8_t*)0x7fff001ff266 = v13976;
    *(uint8_t*)0x7fff001ff265 = v13977;
    *(uint8_t*)0x7fff001ff264 = v13978;
    *(uint8_t*)0x7fff001ff263 = v13979;
    *(uint8_t*)0x7fff001ff262 = v13980;
    *(uint8_t*)0x7fff001ff261 = v13981;
    *(uint8_t*)0x7fff001ff260 = v13982;
    *(uint8_t*)0x7fff001ff25f = v8526;
    *(uint8_t*)0x7fff001ff25e = v8527;
    *(uint8_t*)0x7fff001ff25d = v8528;
    *(uint8_t*)0x7fff001ff25c = v8529;
    *(uint8_t*)0x7fff001ff25b = v8530;
    *(uint8_t*)0x7fff001ff25a = v8531;
    *(uint8_t*)0x7fff001ff259 = v8532;
    *(uint128_t*)0x7fff001ff258 = v15230;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1025;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v8490;
    *(uint8_t*)0x7fff001ff246 = v8491;
    *(uint8_t*)0x7fff001ff245 = v8492;
    *(uint8_t*)0x7fff001ff244 = v8493;
    *(uint8_t*)0x7fff001ff243 = v8494;
    *(uint8_t*)0x7fff001ff242 = v8495;
    *(uint8_t*)0x7fff001ff241 = v8496;
    *(uint8_t*)0x7fff001ff240 = v8497;
    *(uint8_t*)0x7fff001ff23f = v8471;
    *(uint8_t*)0x7fff001ff23e = v8472;
    *(uint8_t*)0x7fff001ff23d = v8473;
    *(uint8_t*)0x7fff001ff23c = v8474;
    *(uint8_t*)0x7fff001ff23b = v8475;
    *(uint8_t*)0x7fff001ff23a = v8476;
    *(uint8_t*)0x7fff001ff239 = v8477;
    *(uint128_t*)0x7fff001ff238 = v15291;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1026;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff227 = v8441;
    *(uint8_t*)0x7fff001ff226 = v8442;
    *(uint8_t*)0x7fff001ff225 = v8443;
    *(uint8_t*)0x7fff001ff224 = v8444;
    *(uint8_t*)0x7fff001ff223 = v8445;
    *(uint8_t*)0x7fff001ff222 = v8446;
    *(uint8_t*)0x7fff001ff221 = v8447;
    *(uint8_t*)0x7fff001ff220 = v8448;
    *(uint8_t*)0x7fff001ff21f = v13913;
    *(uint8_t*)0x7fff001ff21e = v13914;
    *(uint8_t*)0x7fff001ff21d = v13915;
    *(uint8_t*)0x7fff001ff21c = v13916;
    *(uint8_t*)0x7fff001ff21b = v13917;
    *(uint8_t*)0x7fff001ff21a = v13918;
    *(uint8_t*)0x7fff001ff219 = v13919;
    *(uint128_t*)0x7fff001ff218 = v15352;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1027;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v8419;
    *(uint8_t*)0x7fff001ff216 = v8420;
    *(uint8_t*)0x7fff001ff215 = v8421;
    *(uint8_t*)0x7fff001ff214 = v8422;
    *(uint8_t*)0x7fff001ff213 = v8423;
    *(uint8_t*)0x7fff001ff212 = v8424;
    *(uint8_t*)0x7fff001ff211 = v8425;
    *(uint8_t*)0x7fff001ff20f = v13902;
    *(uint8_t*)0x7fff001ff20e = v13903;
    *(uint8_t*)0x7fff001ff20d = v13904;
    *(uint8_t*)0x7fff001ff20c = v13905;
    *(uint8_t*)0x7fff001ff20b = v13906;
    *(uint8_t*)0x7fff001ff20a = v13907;
    *(uint8_t*)0x7fff001ff209 = v13908;
    *(uint128_t*)0x7fff001ff208 = v15383;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x1;
    *(uint8_t*)0x7fff001ff1eb = 0x7f;
    *(uint8_t*)0x7fff001ff1ea = 0xff;
    *(uint8_t*)0x7fff001ff1e9 = 0xb6;
    *(uint128_t*)0x7fff001ff1e8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1028;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v13854;
    *(uint8_t*)0x7fff001ff1d6 = v13855;
    *(uint8_t*)0x7fff001ff1d5 = v13856;
    *(uint8_t*)0x7fff001ff1d4 = v13857;
    *(uint8_t*)0x7fff001ff1d3 = v13858;
    *(uint8_t*)0x7fff001ff1d2 = v13859;
    *(uint8_t*)0x7fff001ff1d1 = v13860;
    *(uint8_t*)0x7fff001ff1d0 = v13861;
    *(uint8_t*)0x7fff001ff1cf = v8271;
    *(uint8_t*)0x7fff001ff1ce = v8272;
    *(uint8_t*)0x7fff001ff1cd = v8273;
    *(uint8_t*)0x7fff001ff1cc = v8274;
    *(uint8_t*)0x7fff001ff1cb = v8275;
    *(uint8_t*)0x7fff001ff1ca = v8276;
    *(uint8_t*)0x7fff001ff1c9 = v8277;
    *(uint128_t*)0x7fff001ff1c8 = v15504;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x6;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x397dd28db0c5e0b9;

    // 0x181519b49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff198 = v15649;

    // 0x181519b5a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff338 = v15670;

    // 0x1808df442: push rbp
    *(uint8_t*)0x7fff001ff187 = t1029;
    *(uint8_t*)0x7fff001ff186 = t1030;
    *(uint8_t*)0x7fff001ff185 = t1031;
    *(uint8_t*)0x7fff001ff184 = t1032;
    *(uint8_t*)0x7fff001ff183 = t1033;
    *(uint8_t*)0x7fff001ff182 = t1034;
    *(uint8_t*)0x7fff001ff181 = t1035;
    *(uint64_t*)0x7fff001ff180 = v14809;

    // 0x1808df451: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001ff04f = 0x48;
    *(uint8_t*)0x7fff001ff04e = 0xe4;
    *(uint8_t*)0x7fff001ff04d = 0x8a;
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0xc9;
    *(uint8_t*)0x7fff001ff04a = 0x2d;
    *(uint8_t*)0x7fff001ff049 = 0xce;
    *(uint64_t*)0x7fff001ff048 = v15731;

    // 0x1808df45d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001ff0e8 = v15744;

    // 0x1808df476: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf6a34be1a5adb73b;

    // 0x1808df479: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff17e = 0x1;

    // 0x1808df487: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa108405b9d28f4d1;

    // 0x1808df48a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff17f = 0x1;

    // 0x1808df498: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf6a34be1a5adb73c;

    // 0x1808df4ac: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x230d8b47f4092afc;

    // 0x1808df4c0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa108405b9d28f4d2;

    // 0x1808df4e2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001ff160 = v15837;

    // 0x1808df50c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x1;
    *(uint8_t*)0x7fff001ff0c3 = 0x7f;
    *(uint8_t*)0x7fff001ff0c2 = 0xff;
    *(uint8_t*)0x7fff001ff0c1 = 0xb6;
    *(uint64_t*)0x7fff001ff0c0 = v15899;

    // 0x1808df518: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001ff0a8 = v15912;

    // 0x1808df524: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001ff0b0 = v15925;

    // 0x1808df530: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001ff098 = v15938;

    // 0x1808df53c: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001ff0a0 = v15951;

    // 0x1808df548: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001ff097 = t1036;
    *(uint8_t*)0x7fff001ff096 = t1037;
    *(uint8_t*)0x7fff001ff095 = t1038;
    *(uint8_t*)0x7fff001ff094 = t1039;
    *(uint8_t*)0x7fff001ff093 = t1040;
    *(uint8_t*)0x7fff001ff092 = t1041;
    *(uint8_t*)0x7fff001ff091 = t1042;
    *(uint64_t*)0x7fff001ff090 = v15964;

    // 0x1808df557: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff11f = t1043;
    *(uint8_t*)0x7fff001ff11e = t1044;
    *(uint8_t*)0x7fff001ff11d = t1045;
    *(uint8_t*)0x7fff001ff11c = t1046;
    *(uint8_t*)0x7fff001ff11b = t1047;
    *(uint8_t*)0x7fff001ff11a = t1048;
    *(uint8_t*)0x7fff001ff119 = t1049;
    *(uint64_t*)0x7fff001ff118 = v15977;

    // 0x1808df563: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001ff0df = t1050;
    *(uint8_t*)0x7fff001ff0de = t1051;
    *(uint8_t*)0x7fff001ff0dd = t1052;
    *(uint8_t*)0x7fff001ff0dc = t1053;
    *(uint8_t*)0x7fff001ff0db = t1054;
    *(uint8_t*)0x7fff001ff0da = t1055;
    *(uint8_t*)0x7fff001ff0d9 = t1056;
    *(uint64_t*)0x7fff001ff0d8 = v15990;

    // 0x1808df572: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001ff130 = v16003;

    // 0x1808df57e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v16016;

    // 0x1808df58d: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001ff088 = v16029;

    // 0x1808df59c: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001ff080 = v16042;

    // 0x1808df5ab: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v16055;

    // 0x1808df5ba: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v16068;

    // 0x1808df5c9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001ff117 = 0x94;
    *(uint8_t*)0x7fff001ff116 = 0xd0;
    *(uint8_t*)0x7fff001ff115 = 0x49;
    *(uint8_t*)0x7fff001ff114 = 0xbb;
    *(uint8_t*)0x7fff001ff113 = 0x13;
    *(uint8_t*)0x7fff001ff112 = 0x31;
    *(uint8_t*)0x7fff001ff111 = 0x11;
    *(uint64_t*)0x7fff001ff110 = v16081;

    // 0x1808df5d5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v16094;

    // 0x1808df5e4: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v16107;

    // 0x1808df5ff: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001ff148 = v16131;

    // 0x1808df629: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v16120;

    // 0x1808df636: cmp r9d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df653: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df683: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v15841;

    // 0x1808df68a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001ff168 = v15839;

    // 0x1808df6cb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x48;

    // 0x1808df6e3: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df70e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001ff140 = v15818;

    // 0x1808df73d: cmp r9d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df757: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df77b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001ff158 = v16697;

    // 0x1808df7b9: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v16589;

    // 0x1808df7ca: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v16760;

    // 0x1808df7d7: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df7df: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df7ef: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf1;
    *(uint64_t*)0x7fff001feff0 = v15626;

    // 0x1808df81b: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df825: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df83c: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df8d9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df8e1: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x1;
    *(uint32_t*)0x7fff001ff074 = 0x1;

    // 0x1808df8f4: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001ff0e0 = v17150;

    // 0x1808df91d: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001ff027 = 0xcf;
    *(uint8_t*)0x7fff001ff026 = 0x5f;
    *(uint8_t*)0x7fff001ff025 = 0x76;
    *(uint8_t*)0x7fff001ff024 = 0x9f;
    *(uint8_t*)0x7fff001ff023 = 0x5c;
    *(uint8_t*)0x7fff001ff022 = 0x39;
    *(uint8_t*)0x7fff001ff021 = 0xbd;
    *(uint64_t*)0x7fff001ff020 = v17210;

    // 0x1808df930: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df939: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x1;
    *(uint32_t*)0x7fff001ff078 = 0x1;

    // 0x1808df97f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808df985: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x1;
    *(uint32_t*)0x7fff001ff07c = 0x1;

    // 0x1808df9ad: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v17486;

    // 0x1808dfa19: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001ff150 = v17470;

    // 0x1808dfa6c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v17681;

    // 0x1808dfa95: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint32_t*)0x7fff001ff128 = 0x0;

    // 0x1808dfaa8: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x9e;
    *(uint32_t*)0x7fff001ff12c = 0x9e;

    // 0x1808dfaae: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v17779;

    // 0x1808dfae2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint64_t*)0x7fff001ff108 = v17841;

    // 0x1808dfae8: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint32_t*)0x7fff001ff124 = 0x0;

    // 0x1808dfaf2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v17877;

    // 0x1808dfb04: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb0d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb45: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v17996;

    // 0x1808dfb56: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v18016;

    // 0x1808dfb67: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb78: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb85: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfb92: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfc07: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001ff0f0 = v18268;

    // 0x1808dfc0e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v17646;

    // 0x1808dfc5c: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfc64: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfca0: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcb0: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcbc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfcca: mov qword ptr [rcx + r9], rbx
    *(uint64_t*)0x7fff001ff060 = v18200;

    // 0x1808dfcd6: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfd09: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001ff0f8 = v18627;

    // 0x1808dfd9f: cmp eax, edx
    *(bytes<0>*)<sym> = 0x13c958;

    // 0x1808dfda8: cmp r13d, eax
    *(bytes<0>*)<sym> = 0xffec3601;

    // 0x1808dfdd4: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0xffec36a8;

    // 0x1808dfded: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dfe17: cmp edx, 0x3ffe4c
    *(bytes<0>*)<sym> = 0xffc001b4;

    // 0x1808dfe26: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfffffe4c;

    // 0x1808dfe3a: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe4c;

    // 0x1808dfef3: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dff03: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808dff1e: mov qword ptr [r9 + rdx], r10
    *(uint64_t*)0x7fff001ff060 = v19351;

    // 0x1808dff28: cmp eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0xa05b4;

    // 0x1808dff53: mov qword ptr [rbx + rdx], r13
    *(uint64_t*)0x7fff001ff060 = v19115;

    // 0x1808dff57: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0xa0;
    *(uint8_t*)0x7fff001ff061 = 0xb6;
    *(uint64_t*)0x7fff001ff060 = v19435;

    // 0x1808e00db: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v19871;

    // 0x1808e00e6: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001ff100 = v19886;

    // 0x1808e012c: cmp r9, rcx
    *(bytes<0>*)<sym> = t1057;

    // 0x1808e0137: and ecx, esi
    *(bytes<0>*)<sym> = t1058;

    // 0x1808e013c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff0f7 = t1059;
    *(uint8_t*)0x7fff001ff0f6 = t1060;
    *(uint8_t*)0x7fff001ff0f5 = t1061;
    *(uint8_t*)0x7fff001ff0f4 = t1062;
    *(uint8_t*)0x7fff001ff0f3 = t1063;
    *(uint8_t*)0x7fff001ff0f2 = t1064;
    *(uint8_t*)0x7fff001ff0f1 = t1065;
    *(uint64_t*)0x7fff001ff0f0 = v19990;

    // 0x1808e023b: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v20279;

    // 0x1808e0264: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001ff170 = v20322;

    // 0x1808e02b1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff15f = t1066;
    *(uint8_t*)0x7fff001ff15e = t1067;
    *(uint8_t*)0x7fff001ff15d = t1068;
    *(uint8_t*)0x7fff001ff15c = t1069;
    *(uint8_t*)0x7fff001ff15b = t1070;
    *(uint8_t*)0x7fff001ff15a = t1071;
    *(uint8_t*)0x7fff001ff159 = t1072;
    *(uint64_t*)0x7fff001ff158 = v20430;

    // 0x1808e02cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v20468;

    // 0x1808e02d3: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v20481;

    // 0x1808e02dd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001ff047 = t1073;
    *(uint8_t*)0x7fff001ff046 = t1074;
    *(uint8_t*)0x7fff001ff045 = t1075;
    *(uint8_t*)0x7fff001ff044 = t1076;
    *(uint8_t*)0x7fff001ff043 = t1077;
    *(uint8_t*)0x7fff001ff042 = t1078;
    *(uint8_t*)0x7fff001ff041 = t1079;
    *(uint64_t*)0x7fff001ff040 = v20496;

    // 0x1808e02e7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001ff03f = t1080;
    *(uint8_t*)0x7fff001ff03e = t1081;
    *(uint8_t*)0x7fff001ff03d = t1082;
    *(uint8_t*)0x7fff001ff03c = t1083;
    *(uint8_t*)0x7fff001ff03b = t1084;
    *(uint8_t*)0x7fff001ff03a = t1085;
    *(uint8_t*)0x7fff001ff039 = t1086;
    *(uint64_t*)0x7fff001ff038 = v20515;

    // 0x1808e032c: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0339: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0371: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e038a: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0398: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e03e5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e03fb: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e040a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0485: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001ff0ef = 0xf8;
    *(uint8_t*)0x7fff001ff0ee = 0x24;
    *(uint8_t*)0x7fff001ff0ed = 0x2f;
    *(uint8_t*)0x7fff001ff0ec = 0xd0;
    *(uint8_t*)0x7fff001ff0eb = 0x75;
    *(uint8_t*)0x7fff001ff0ea = 0x95;
    *(uint8_t*)0x7fff001ff0e9 = 0xa8;
    *(uint64_t*)0x7fff001ff0e8 = v21144;

    // 0x1808e057b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4fe40a65356608aa;

    // 0x1808e05e4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001ff0e7 = 0xff;
    *(uint8_t*)0x7fff001ff0e6 = 0xfe;
    *(uint8_t*)0x7fff001ff0e5 = 0xde;
    *(uint8_t*)0x7fff001ff0e4 = 0x71;
    *(uint8_t*)0x7fff001ff0e3 = 0xf6;
    *(uint8_t*)0x7fff001ff0e2 = 0xef;
    *(uint8_t*)0x7fff001ff0e1 = 0xf0;
    *(uint64_t*)0x7fff001ff0e0 = v21502;

    // 0x1808e0641: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff15f = t1087;
    *(uint8_t*)0x7fff001ff15e = t1088;
    *(uint8_t*)0x7fff001ff15d = t1089;
    *(uint8_t*)0x7fff001ff15c = t1090;
    *(uint8_t*)0x7fff001ff15b = t1091;
    *(uint8_t*)0x7fff001ff15a = t1092;
    *(uint8_t*)0x7fff001ff159 = t1093;
    *(uint64_t*)0x7fff001ff158 = v21624;

    // 0x1808e068b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v21703;

    // 0x1808e06a6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v21742;

    // 0x1808e06b0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v21761;

    // 0x1808e06e5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v21814;

    // 0x1808e06ef: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v21833;

    // 0x1808e0749: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0750: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x2f4ff046;

    // 0x1808e0787: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0795: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e07a0: cmp eax, esi
    *(bytes<0>*)<sym> = 0x23d07c3f;

    // 0x1808e07d7: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v21547;

    // 0x1808e07f8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001ff097 = t1094;
    *(uint8_t*)0x7fff001ff096 = t1095;
    *(uint8_t*)0x7fff001ff095 = t1096;
    *(uint8_t*)0x7fff001ff094 = t1097;
    *(uint8_t*)0x7fff001ff093 = t1098;
    *(uint8_t*)0x7fff001ff092 = t1099;
    *(uint8_t*)0x7fff001ff091 = t1100;
    *(uint64_t*)0x7fff001ff090 = v22234;

    // 0x1808e083e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v21622;

    // 0x1808e084f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001ff0df = t1101;
    *(uint8_t*)0x7fff001ff0de = t1102;
    *(uint8_t*)0x7fff001ff0dd = t1103;
    *(uint8_t*)0x7fff001ff0dc = t1104;
    *(uint8_t*)0x7fff001ff0db = t1105;
    *(uint8_t*)0x7fff001ff0da = t1106;
    *(uint8_t*)0x7fff001ff0d9 = t1107;
    *(uint64_t*)0x7fff001ff0d8 = v22354;

    // 0x1808e086d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v22214;

    // 0x1808e08d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001ff11f = t1108;
    *(uint8_t*)0x7fff001ff11e = t1109;
    *(uint8_t*)0x7fff001ff11d = t1110;
    *(uint8_t*)0x7fff001ff11c = t1111;
    *(uint8_t*)0x7fff001ff11b = t1112;
    *(uint8_t*)0x7fff001ff11a = t1113;
    *(uint8_t*)0x7fff001ff119 = t1114;
    *(uint64_t*)0x7fff001ff118 = v22537;

    // 0x1808e08e0: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v22289;

    // 0x1808e08fc: cmp ebx, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0917: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0975: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v22775;

    // 0x1808e0a03: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v22929;

    // 0x1808e0a61: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v23023;

    // 0x1808e0afd: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0b04: cmp r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x2c68f;

    // 0x1808e0b3a: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808e0b54: cmp ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = 0x66e64;

    // 0x1808e0b6d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff167 = t1115;
    *(uint8_t*)0x7fff001ff166 = t1116;
    *(uint8_t*)0x7fff001ff165 = t1117;
    *(uint8_t*)0x7fff001ff164 = t1118;
    *(uint8_t*)0x7fff001ff163 = t1119;
    *(uint8_t*)0x7fff001ff162 = t1120;
    *(uint8_t*)0x7fff001ff161 = t1121;
    *(uint64_t*)0x7fff001ff160 = v23345;

    // 0x1808e0b78: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001ff19f = t1115;
    *(uint8_t*)0x7fff001ff19e = t1116;
    *(uint8_t*)0x7fff001ff19d = t1117;
    *(uint8_t*)0x7fff001ff19c = t1118;
    *(uint8_t*)0x7fff001ff19b = t1119;
    *(uint8_t*)0x7fff001ff19a = t1120;
    *(uint8_t*)0x7fff001ff199 = t1121;
    *(uint64_t*)0x7fff001ff198 = v23345;

    // 0x1808e0b82: mov qword ptr [r11 + 0x58], rax
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint64_t*)0x7fff001ff1f0 = v23371;

    // 0x1808e0b8d: mov qword ptr [r11 + 0x60], rax
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v23384;

    // 0x1808e0b98: mov qword ptr [r11 + 0x68], rax
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint64_t*)0x7fff001ff200 = v23397;

    // 0x1808e0ba3: mov qword ptr [r11 + 0x70], rax
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint64_t*)0x7fff001ff208 = v23410;

    // 0x1808e0bae: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001ff217 = t1122;
    *(uint8_t*)0x7fff001ff216 = t1123;
    *(uint8_t*)0x7fff001ff215 = t1124;
    *(uint8_t*)0x7fff001ff214 = t1125;
    *(uint8_t*)0x7fff001ff213 = t1126;
    *(uint8_t*)0x7fff001ff212 = t1127;
    *(uint8_t*)0x7fff001ff211 = t1128;
    *(uint64_t*)0x7fff001ff210 = v23423;

    // 0x1808e0bb6: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001ff21f = t1129;
    *(uint8_t*)0x7fff001ff21e = t1130;
    *(uint8_t*)0x7fff001ff21d = t1131;
    *(uint8_t*)0x7fff001ff21c = t1132;
    *(uint8_t*)0x7fff001ff21b = t1133;
    *(uint8_t*)0x7fff001ff21a = t1134;
    *(uint8_t*)0x7fff001ff219 = t1135;
    *(uint64_t*)0x7fff001ff218 = v23436;

    // 0x1808e0bc4: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001ff23f = t1136;
    *(uint8_t*)0x7fff001ff23e = t1137;
    *(uint8_t*)0x7fff001ff23d = t1138;
    *(uint8_t*)0x7fff001ff23c = t1139;
    *(uint8_t*)0x7fff001ff23b = t1140;
    *(uint8_t*)0x7fff001ff23a = t1141;
    *(uint8_t*)0x7fff001ff239 = t1142;
    *(uint64_t*)0x7fff001ff238 = v23449;

    // 0x1808e0bcb: mov qword ptr [r11 + 0xb8], r10
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint64_t*)0x7fff001ff250 = v22443;

    // 0x1808e0bd2: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint64_t*)0x7fff001ff288 = v22753;

    // 0x1808e0be0: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint64_t*)0x7fff001ff2b8 = v23484;

    // 0x1808e0bee: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint64_t*)0x7fff001ff2d0 = v23497;

    // 0x1808e0bf5: mov qword ptr [r11 + 0x158], r14
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint64_t*)0x7fff001ff2f0 = v23044;

    // 0x1808e0c00: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint64_t*)0x7fff001ff2e8 = v23521;

    // 0x1808e0c07: mov qword ptr [r11 + 0x170], r13
    *(uint8_t*)0x7fff001ff30f = 0x94;
    *(uint8_t*)0x7fff001ff30e = 0xd0;
    *(uint8_t*)0x7fff001ff30d = 0x49;
    *(uint8_t*)0x7fff001ff30c = 0xbb;
    *(uint8_t*)0x7fff001ff30b = 0x13;
    *(uint8_t*)0x7fff001ff30a = 0x31;
    *(uint8_t*)0x7fff001ff309 = 0x11;
    *(uint64_t*)0x7fff001ff308 = v23068;

    // 0x1808e0c8b: mov qword ptr [r11 + 0x178], rcx
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint64_t*)0x7fff001ff310 = v23672;

    // 0x1808e0d0d: mov qword ptr [r13 + 0x198], r10
    *(uint8_t*)0x7fff001ff337 = 0x92;
    *(uint8_t*)0x7fff001ff336 = 0x94;
    *(uint8_t*)0x7fff001ff335 = 0xa5;
    *(uint8_t*)0x7fff001ff334 = 0x4f;
    *(uint8_t*)0x7fff001ff333 = 0x48;
    *(uint8_t*)0x7fff001ff332 = 0x2a;
    *(uint8_t*)0x7fff001ff331 = 0x7a;
    *(uint64_t*)0x7fff001ff330 = v23785;

    // 0x1808e0d4c: mov qword ptr [r13 + 0x1a0], r10
    *(uint8_t*)0x7fff001ff33f = 0x15;
    *(uint8_t*)0x7fff001ff33e = 0x60;
    *(uint8_t*)0x7fff001ff33d = 0x9d;
    *(uint8_t*)0x7fff001ff33c = 0x4b;
    *(uint8_t*)0x7fff001ff33b = 0x72;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x53;
    *(uint64_t*)0x7fff001ff338 = v23850;

    // 0x1803c8158: call 0x180390039
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x1;
    *(uint8_t*)0x7fff001ff193 = 0x80;
    *(uint8_t*)0x7fff001ff192 = 0x3c;
    *(uint8_t*)0x7fff001ff191 = 0x81;
    *(uint64_t*)0x7fff001ff190 = 0x1803c815d;
```
