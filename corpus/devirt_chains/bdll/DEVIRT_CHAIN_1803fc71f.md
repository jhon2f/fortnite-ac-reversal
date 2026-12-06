# Devirtualized pseudocode — chain bdll_1803fc71f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fc71f` |
| seed | `0xd648236843e40195` |
| insns_emulated | `4000` |
| expected_insns | `14233` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181766d58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3518 |
| raw mem_writes | 2624 |
| stmts after lifting | 6142 |
| constant-only writes before fold | 4578 |
| constant-only writes after fold  | 4578 |
| byte-stores coalesced | 332 |
| stmts killed by DCE | 3249 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfa46c4
   rdx = 0xc4
   r12 = 0x0
   r13 = 0x82dcda53
   rsp = 0x7fff001fea30
   rip = 0x181766d5a
```

## CSE common sub-expressions

```
    t1 = (v2833 * v2818)
    t2 = (v3026 * v2818)
    t3 = (v3028 + v2808)
    t4 = (v3032 + 0xfffffffffffffca0)
    t5 = (v3048 - v2826)
    t6 = (v3064 + v3056)
    t7 = (v3074 + v2826)
    t8 = (v3082 + v3101)
    t9 = (v3301 * v2818)
   t10 = (v3314 + v2808)
   t11 = (v3339 + 0xfffffffffffffca0)
   t12 = (v3335 + v3347)
   t13 = (v3355 - v3365)
   t14 = (v3393 + v3372)
   t15 = (v3464 * v2818)
   t16 = (v3471 + v3380)
   t17 = (v3522 + v3503)
   t18 = (v18940 ^ v18936)
   t19 = (v18942 * v18936)
   t20 = (v18953 >> 0x3c)
   t21 = (v18962 >> 0x20)
   t22 = (v18964 >> (zext<64>(extract<7:0>(v18955)) & 0x3f))
   t23 = (v18980 ^ v18978)
   t24 = (v18982 * v18978)
   t25 = (v18993 >> 0x3c)
   t26 = (v19002 >> 0x20)
   t27 = (v19004 >> (zext<64>(extract<7:0>(v18995)) & 0x3f))
   t28 = (v18971 ^ v18949)
   t29 = (v19084 * v18936)
   t30 = (v19011 ^ v18989)
   t31 = (v19095 * v18978)
   t32 = (v19091 ^ v19102)
   t33 = (v19125 ^ v19118)
   t34 = concat(extract<63:8>(v18989), ((v19132 == 1) ? 0x1 : 0x0))
   t35 = (v19147 ^ v19145)
   t36 = (v19155 * v19145)
   t37 = (v19166 >> 0x3c)
   t38 = (v19175 >> 0x20)
   t39 = (v19177 >> (zext<64>(extract<7:0>(v19168)) & 0x3f))
   t40 = (v19184 ^ v19162)
   t41 = (v19191 * v19145)
   t42 = (v19198 ^ v19102)
   t43 = (v19220 ^ v19202)
   t44 = concat(0x0, ((v19234 == 1) ? 0x1 : 0x0))
   t45 = (v19264 ^ v19262)
   t46 = (v19266 * v19262)
   t47 = (v19277 >> 0x3c)
   t48 = (v19286 >> 0x20)
   t49 = (v19288 >> (zext<64>(extract<7:0>(v19279)) & 0x3f))
   t50 = zext<?>(v19302)
   t51 = concat(extract<63:8>(v19303), (((v19234 == 1) ? 0x1 : 0x0) & ((v19132 == 1) ? 0x1 : 0x0)))
   t52 = zext<?>(v19313)
   t53 = (v19295 ^ v19273)
   t54 = (v19316 * v19262)
   t55 = (v19323 ^ v19102)
   t56 = (v19334 ^ v19327)
   t57 = concat(0x0, ((v19341 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v19365)
   t59 = (v19384 * v19366)
   t60 = (v19386 + v19110)
   t61 = (v19495 ^ v19491)
   t62 = (v19497 * v19491)
   t63 = (v19508 >> 0x3c)
   t64 = (v19517 >> 0x20)
   t65 = (v19519 >> (zext<64>(extract<7:0>(v19510)) & 0x3f))
   t66 = (v19535 ^ v19533)
   t67 = (v19537 * v19533)
   t68 = (v19548 >> 0x3c)
   t69 = (v19557 >> 0x20)
   t70 = (v19559 >> (zext<64>(extract<7:0>(v19550)) & 0x3f))
   t71 = (v19575 ^ v19573)
   t72 = (v19577 * v19573)
   t73 = (v19588 >> 0x3c)
   t74 = (v19597 >> 0x20)
   t75 = (v19599 >> (zext<64>(extract<7:0>(v19590)) & 0x3f))
   t76 = (v19615 ^ v19613)
   t77 = (v19617 * v19613)
   t78 = (v19628 >> 0x3c)
   t79 = (v19637 >> 0x20)
   t80 = (v19639 >> (zext<64>(extract<7:0>(v19630)) & 0x3f))
   t81 = (v19703 * v19366)
   t82 = (v19717 - v19711)
   t83 = (v19526 ^ v19504)
   t84 = (v19748 * v19755)
   t85 = (v19566 ^ v19544)
   t86 = (v19761 * v19768)
   t87 = (v19770 ^ v19757)
   t88 = (v19781 + v19774)
   t89 = (v19606 ^ v19584)
   t90 = (v19791 * v19798)
   t91 = (v19800 ^ v19757)
   t92 = (v19811 ^ v19804)
   t93 = (v19646 ^ v19624)
   t94 = (v19820 * v19613)
   t95 = (v19827 ^ v19757)
   t96 = (v19838 ^ v19831)
   t97 = (v19840 | v19813)
   t98 = concat(0x0, ((v19859 == 1) ? 0x1 : 0x0))
   t99 = (v19865 ^ v19863)
  t100 = (v19867 * v19863)
  t101 = (v19878 >> 0x3c)
  t102 = (v19887 >> 0x20)
  t103 = (v19889 >> (zext<64>(extract<7:0>(v19880)) & 0x3f))
  t104 = (v19896 ^ v19874)
  t105 = (v19903 * v19863)
  t106 = (v19910 ^ v19757)
  t107 = concat(0x0, ((v19936 == 1) ? 0x1 : 0x0))
  t108 = (v19942 ^ v19940)
  t109 = (v19944 * v19940)
  t110 = (v19955 >> 0x3c)
  t111 = (v19964 >> 0x20)
  t112 = (v19966 >> (zext<64>(extract<7:0>(v19957)) & 0x3f))
  t113 = (v19982 ^ v19980)
  t114 = (v19984 * v19980)
  t115 = (v19995 >> 0x3c)
  t116 = (v20004 >> 0x20)
  t117 = (v20006 >> (zext<64>(extract<7:0>(v19997)) & 0x3f))
  t118 = zext<?>(v20020)
  t119 = (v20021 * v19783)
  t120 = (v19973 ^ v19951)
  t121 = (v20043 * v19940)
  t122 = (v20013 ^ v19991)
  t123 = (v20054 * v19980)
  t124 = -(v20089)
  t125 = (v20112 - v20028)
  t126 = (v20114 + v20122)
  t127 = (v20061 ^ v20050)
  t128 = (v20156 ^ v20149)
  t129 = concat(extract<63:8>(v20149), ((v20163 == 1) ? 0x1 : 0x0))
  t130 = (v20178 ^ v20176)
  t131 = (v20186 * v20176)
  t132 = (v20197 >> 0x3c)
  t133 = (v20206 >> 0x20)
  t134 = (v20208 >> (zext<64>(extract<7:0>(v20199)) & 0x3f))
  t135 = (v20215 ^ v20193)
  t136 = (v20222 * v20176)
  t137 = (v20229 ^ v20050)
  t138 = (v20240 ^ v20233)
  t139 = concat(extract<63:8>(v19493), ((v20247 == 1) ? 0x1 : 0x0))
  t140 = (v20262 ^ v20260)
  t141 = (v20270 * v20260)
  t142 = (v20281 >> 0x3c)
  t143 = (v20290 >> 0x20)
  t144 = (v20292 >> (zext<64>(extract<7:0>(v20283)) & 0x3f))
  t145 = (v20299 ^ v20277)
  t146 = (v20306 * v20260)
  t147 = (v20313 ^ v20050)
  t148 = zext<?>(v20324)
  t149 = concat(extract<63:8>(v20325), (((v20247 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)))
  t150 = (v20334 ^ v20317)
  t151 = concat(extract<63:8>(v20336), ((v20341 == 1) ? 0x1 : 0x0))
  t152 = concat(extract<63:8>(v20325), ((((v20247 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)) & ((v20341 == 1) ? 0x1 : 0x0)))
  t153 = zext<?>(v20368)
  t154 = (v20373 ^ v20371)
  t155 = (v20375 * v20371)
  t156 = (v20386 >> 0x3c)
  t157 = (v20395 >> 0x20)
  t158 = (v20397 >> (zext<64>(extract<7:0>(v20388)) & 0x3f))
  t159 = (v19711 + v19701)
  t160 = (v20404 ^ v20382)
  t161 = (v20417 * v20371)
  t162 = (v20424 ^ v19102)
  t163 = zext<?>(v20446)
  t164 = (v20472 + v20428)
  t165 = (v20493 + v20491)
  t166 = (v20526 + v20518)
  t167 = (v20549 >> 0x23)
  t168 = -(v20569)
  t169 = (v20571 & v20579)
  t170 = -(v20547)
  t171 = zext<?>(v20661)
  t172 = zext<?>(v20670)
  t173 = (v20616 & v20579)
  t174 = zext<?>(v20694)
  t175 = (v20695 << 0x23)
  t176 = (v20705 | v20679)
  t177 = (v20721 ^ v20719)
  t178 = (v20723 * v20719)
  t179 = (v20734 >> 0x3c)
  t180 = (v20743 >> 0x20)
  t181 = (v20745 >> (zext<64>(extract<7:0>(v20736)) & 0x3f))
  t182 = (v20761 ^ v20759)
  t183 = (v20763 * v20759)
  t184 = (v20774 >> 0x3c)
  t185 = (v20783 >> 0x20)
  t186 = (v20785 >> (zext<64>(extract<7:0>(v20776)) & 0x3f))
  t187 = (v20801 ^ v20799)
  t188 = (v20803 * v20799)
  t189 = (v20814 >> 0x3c)
  t190 = (v20823 >> 0x20)
  t191 = (v20825 >> (zext<64>(extract<7:0>(v20816)) & 0x3f))
  t192 = (v20712 ^ v20839)
  t193 = (v20841 * v20839)
  t194 = (v20852 >> 0x3c)
  t195 = (v20861 >> 0x20)
  t196 = (v20863 >> (zext<64>(extract<7:0>(v20854)) & 0x3f))
  t197 = zext<?>(v20877)
  t198 = zext<?>(v20885)
  t199 = (v20893 >> 0x3f)
  t200 = concat(0x0, extract<7:0>(v20885))
  t201 = concat(0x0, (extract<7:0>(v20885) & extract<7:0>(v20920)))
  t202 = concat(0x0, ((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))
  t203 = (v20752 ^ v20730)
  t204 = (v20950 * v20957)
  t205 = (v20792 ^ v20770)
  t206 = (v20963 * v20970)
  t207 = (v20959 ^ v20972)
  t208 = (v20983 ^ v20976)
  t209 = (v20832 ^ v20810)
  t210 = (v20992 * v20799)
  t211 = (v20999 ^ v20972)
  t212 = (v21010 ^ v21003)
  t213 = (v21012 | v20985)
  t214 = (v20870 ^ v20848)
  t215 = (v21026 * v20839)
  t216 = (v21033 ^ v20972)
  t217 = (v21044 ^ v21037)
  t218 = (v21046 | v21019)
  t219 = concat(0x0, ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885))))
  t220 = concat(extract<63:8>(v21037), ((v21058 == 0) ? 0x1 : 0x0))
  t221 = concat(extract<63:8>(v21037), (((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))))
  t222 = concat(0x0, (((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))))
  t223 = concat(0x0, ((((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))) & extract<7:0>(v20920)))
  t224 = concat(0x0, (((((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))) & extract<7:0>(v20920)) ^ (((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885))))))
  t225 = zext<?>(v21232)
  t226 = (v21306 + v21287)
  t227 = (v21652 ^ v21648)
  t228 = (v21654 * v21648)
  t229 = (v21665 >> 0x3c)
  t230 = (v21674 >> 0x20)
  t231 = (v21676 >> (zext<64>(extract<7:0>(v21667)) & 0x3f))
  t232 = (v21692 ^ v21690)
  t233 = (v21694 * v21690)
  t234 = (v21705 >> 0x3c)
  t235 = (v21714 >> 0x20)
  t236 = (v21716 >> (zext<64>(extract<7:0>(v21707)) & 0x3f))
  t237 = (v21741 + v21748)
  t238 = (v21766 + v21758)
  t239 = (v21683 ^ v21661)
  t240 = (v21776 * v21648)
  t241 = (v21723 ^ v21701)
  t242 = (v21787 * v21690)
  t243 = (v21783 ^ v21794)
  t244 = concat(extract<63:8>(v21831), ((v21846 == 1) ? 0x1 : 0x0))
  t245 = (v21850 ^ v21848)
  t246 = (v21858 * v21848)
  t247 = (v21869 >> 0x3c)
  t248 = (v21878 >> 0x20)
  t249 = (v21880 >> (zext<64>(extract<7:0>(v21871)) & 0x3f))
  t250 = (v21887 ^ v21865)
  t251 = (v21894 * v21848)
  t252 = (v21901 ^ v21794)
  t253 = concat(extract<63:8>(v21650), ((v21920 == 1) ? 0x1 : 0x0))
  t254 = (v21924 ^ v21922)
  t255 = (v21934 * v21922)
  t256 = (v21945 >> 0x3c)
  t257 = (v21954 >> 0x20)
  t258 = (v21956 >> (zext<64>(extract<7:0>(v21947)) & 0x3f))
  t259 = (v21963 ^ v21941)
  t260 = (v21970 * v21922)
  t261 = (v21977 ^ v21794)
  t262 = concat(extract<63:8>(v21947), ((v21996 == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v22004)
  t264 = concat(extract<63:8>(v22005), (((v21920 == 1) ? 0x1 : 0x0) & ((v21846 == 1) ? 0x1 : 0x0)))
  t265 = concat(extract<63:8>(v22005), ((((v21920 == 1) ? 0x1 : 0x0) & ((v21846 == 1) ? 0x1 : 0x0)) & ((v21996 == 1) ? 0x1 : 0x0)))
  t266 = zext<?>(v22022)
  t267 = (v21926 ^ v22036)
  t268 = (v22038 * v22036)
  t269 = (v22049 >> 0x3c)
  t270 = (v22058 >> 0x20)
  t271 = (v22060 >> (zext<64>(extract<7:0>(v22051)) & 0x3f))
  t272 = (v22100 ^ v22096)
  t273 = (v22102 * v22096)
  t274 = (v22113 >> 0x3c)
  t275 = (v22122 >> 0x20)
  t276 = (v22124 >> (zext<64>(extract<7:0>(v22115)) & 0x3f))
  t277 = (v22151 ^ v22149)
  t278 = (v22153 * v22149)
  t279 = (v22164 >> 0x3c)
  t280 = (v22173 >> 0x20)
  t281 = (v22175 >> (zext<64>(extract<7:0>(v22166)) & 0x3f))
  t282 = (v22191 ^ v22189)
  t283 = (v22193 * v22189)
  t284 = (v22204 >> 0x3c)
  t285 = (v22213 >> 0x20)
  t286 = (v22215 >> (zext<64>(extract<7:0>(v22206)) & 0x3f))
  t287 = (v22231 ^ v22229)
  t288 = (v22233 * v22229)
  t289 = (v22244 >> 0x3c)
  t290 = (v22253 >> 0x20)
  t291 = (v22255 >> (zext<64>(extract<7:0>(v22246)) & 0x3f))
  t292 = (v22067 ^ v22045)
  t293 = (v22269 * v22036)
  t294 = (v22276 ^ v21794)
  t295 = (v21748 + v22280)
  t296 = (v22320 + v22312)
  t297 = (v22391 + v22383)
  t298 = (v22401 ^ v22109)
  t299 = (v22403 * v22410)
  t300 = (v22182 ^ v22160)
  t301 = (v22416 * v22423)
  t302 = (v22425 ^ v22412)
  t303 = (v22436 ^ v22429)
  t304 = (v22222 ^ v22200)
  t305 = (v22445 * v22452)
  t306 = (v22454 ^ v22412)
  t307 = (v22467 ^ v22458)
  t308 = (v22469 | v22438)
  t309 = (v22262 ^ v22240)
  t310 = (v22483 * v22490)
  t311 = (v22492 ^ v22412)
  t312 = (v22503 ^ v22496)
  t313 = (v22505 | v22476)
  t314 = concat(0x0, ((v22528 == 1) ? 0x1 : 0x0))
  t315 = (v22098 ^ v22543)
  t316 = (v22545 * v22543)
  t317 = (v22556 >> 0x3c)
  t318 = (v22565 >> 0x20)
  t319 = (v22569 >> (zext<64>(extract<7:0>(v22558)) & 0x3f))
  t320 = concat(extract<63:8>(v22558), ((v20341 == 1) ? 0x1 : 0x0))
  t321 = concat(extract<63:8>(v22558), (((v20341 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)))
  t322 = concat(extract<63:8>(v22558), ((((v20341 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)) & ((v20247 == 1) ? 0x1 : 0x0)))
  t323 = zext<?>(v22599)
  t324 = concat(extract<63:8>(v22600), (((v19341 == 1) ? 0x1 : 0x0) & ((v19132 == 1) ? 0x1 : 0x0)))
  t325 = zext<?>(v22610)
  t326 = (v22617 ^ v22613)
  t327 = (v22619 * v22613)
  t328 = (v22630 >> 0x3c)
  t329 = (v22639 >> 0x20)
  t330 = (v22641 >> (zext<64>(extract<7:0>(v22632)) & 0x3f))
  t331 = (v22615 ^ v22655)
  t332 = (v22657 * v22655)
  t333 = (v22668 >> 0x3c)
  t334 = (v22677 >> 0x20)
  t335 = (v22679 >> (zext<64>(extract<7:0>(v22670)) & 0x3f))
  t336 = (v22576 ^ v22567)
  t337 = (v22693 * v22700)
  t338 = (v22702 ^ v22465)
  t339 = (v22706 + v21287)
  t340 = (v22753 + v22745)
  t341 = (v22763 + v22765)
  t342 = (v22817 + v22849)
  t343 = zext<?>(v22879)
  t344 = zext<?>(v22884)
  t345 = zext<?>(v22903)
  t346 = zext<?>(v22911)
  t347 = zext<?>(v22916)
  t348 = zext<?>(v22924)
  t349 = zext<?>(v22929)
  t350 = zext<?>(v22948)
  t351 = concat(extract<63:8>(v22974), (extract<7:0>(v22929) ^ 0x5f))
  t352 = zext<?>(v22996)
  t353 = zext<?>(v23006)
  t354 = zext<?>(v23030)
  t355 = zext<?>(v23038)
  t356 = zext<?>(v23057)
  t357 = concat(extract<63:8>(v23065), (extract<7:0>(v23057) & 0x7f))
  t358 = concat(extract<63:8>(v23089), (extract<7:0>(v23006) & 0x7f))
  t359 = concat(0x0, extract<7:0>(v23006))
  t360 = zext<?>(v23112)
  t361 = concat(extract<63:8>(v23113), (extract<7:0>(v23006) & 0x7f))
  t362 = concat(extract<63:8>(v23113), (((~(v23124) & ~(v23128)) == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v23132)
  t364 = concat(0x0, extract<7:0>(v23132))
  t365 = zext<?>(v23151)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2049)
  t395 = extract<55:48>(v2049)
  t396 = extract<47:40>(v2049)
  t397 = extract<39:32>(v2049)
  t398 = extract<31:24>(v2049)
  t399 = extract<23:16>(v2049)
  t400 = extract<15:8>(v2049)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2054)
  t409 = extract<55:48>(v2054)
  t410 = extract<47:40>(v2054)
  t411 = extract<39:32>(v2054)
  t412 = extract<31:24>(v2054)
  t413 = extract<23:16>(v2054)
  t414 = extract<15:8>(v2054)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2247)
  t423 = extract<55:48>(v2247)
  t424 = extract<47:40>(v2247)
  t425 = extract<39:32>(v2247)
  t426 = extract<31:24>(v2247)
  t427 = extract<23:16>(v2247)
  t428 = extract<15:8>(v2247)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2053)
  t437 = extract<55:48>(v2053)
  t438 = extract<47:40>(v2053)
  t439 = extract<39:32>(v2053)
  t440 = extract<31:24>(v2053)
  t441 = extract<23:16>(v2053)
  t442 = extract<15:8>(v2053)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v3189)
  t451 = extract<55:48>(v3189)
  t452 = extract<47:40>(v3189)
  t453 = extract<39:32>(v3189)
  t454 = extract<31:24>(v3189)
  t455 = extract<23:16>(v3189)
  t456 = extract<15:8>(v3189)
  t457 = extract<63:56>(v3204)
  t458 = extract<55:48>(v3204)
  t459 = extract<47:40>(v3204)
  t460 = extract<39:32>(v3204)
  t461 = extract<31:24>(v3204)
  t462 = extract<23:16>(v3204)
  t463 = extract<15:8>(v3204)
  t464 = extract<63:56>(v3217)
  t465 = extract<55:48>(v3217)
  t466 = extract<47:40>(v3217)
  t467 = extract<39:32>(v3217)
  t468 = extract<31:24>(v3217)
  t469 = extract<23:16>(v3217)
  t470 = extract<15:8>(v3217)
  t471 = extract<63:56>(v2818)
  t472 = extract<55:48>(v2818)
  t473 = extract<47:40>(v2818)
  t474 = extract<39:32>(v2818)
  t475 = extract<31:24>(v2818)
  t476 = extract<23:16>(v2818)
  t477 = extract<15:8>(v2818)
  t478 = extract<63:56>(v3471)
  t479 = extract<55:48>(v3471)
  t480 = extract<47:40>(v3471)
  t481 = extract<39:32>(v3471)
  t482 = extract<31:24>(v3471)
  t483 = extract<23:16>(v3471)
  t484 = extract<15:8>(v3471)
  t485 = extract<63:56>(v3486)
  t486 = extract<55:48>(v3486)
  t487 = extract<47:40>(v3486)
  t488 = extract<39:32>(v3486)
  t489 = extract<31:24>(v3486)
  t490 = extract<23:16>(v3486)
  t491 = extract<15:8>(v3486)
  t492 = extract<63:56>(v3524)
  t493 = extract<55:48>(v3524)
  t494 = extract<47:40>(v3524)
  t495 = extract<39:32>(v3524)
  t496 = extract<31:24>(v3524)
  t497 = extract<23:16>(v3524)
  t498 = extract<15:8>(v3524)
  t499 = extract<63:56>(v19127)
  t500 = extract<55:48>(v19127)
  t501 = extract<47:40>(v19127)
  t502 = extract<39:32>(v19127)
  t503 = extract<31:24>(v19127)
  t504 = extract<23:16>(v19127)
  t505 = extract<15:8>(v19127)
  t506 = ((v19132 == 1) ? 0x1 : 0x0)
  t507 = extract<63:56>(v19102)
  t508 = extract<55:48>(v19102)
  t509 = extract<47:40>(v19102)
  t510 = extract<39:32>(v19102)
  t511 = extract<31:24>(v19102)
  t512 = extract<23:16>(v19102)
  t513 = extract<15:8>(v19102)
  t514 = extract<63:56>(v19229)
  t515 = extract<55:48>(v19229)
  t516 = extract<47:40>(v19229)
  t517 = extract<39:32>(v19229)
  t518 = extract<31:24>(v19229)
  t519 = extract<23:16>(v19229)
  t520 = extract<15:8>(v19229)
  t521 = extract<31:0>(v19249)
  t522 = (((v19234 == 1) ? 0x1 : 0x0) & ((v19132 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v19312)
  t524 = extract<63:56>(v19336)
  t525 = extract<55:48>(v19336)
  t526 = extract<47:40>(v19336)
  t527 = extract<39:32>(v19336)
  t528 = extract<31:24>(v19336)
  t529 = extract<23:16>(v19336)
  t530 = extract<15:8>(v19336)
  t531 = extract<31:0>(v19356)
  t532 = (v19313 & extract<31:0>(v19356))
  t533 = extract<63:56>(v19366)
  t534 = extract<55:48>(v19366)
  t535 = extract<47:40>(v19366)
  t536 = extract<39:32>(v19366)
  t537 = extract<31:24>(v19365)
  t538 = extract<23:16>(v19365)
  t539 = extract<15:8>(v19365)
  t540 = extract<63:56>(v19733)
  t541 = extract<55:48>(v19733)
  t542 = extract<47:40>(v19733)
  t543 = extract<39:32>(v19733)
  t544 = extract<31:24>(v19733)
  t545 = extract<23:16>(v19733)
  t546 = extract<15:8>(v19733)
  t547 = (v19914 - v19921)
  t548 = (extract<31:0>(v19938) & extract<31:0>(v19861))
  t549 = extract<63:56>(v20028)
  t550 = extract<55:48>(v20028)
  t551 = extract<47:40>(v20028)
  t552 = extract<39:32>(v20028)
  t553 = extract<31:24>(v20028)
  t554 = extract<23:16>(v20028)
  t555 = extract<15:8>(v20028)
  t556 = extract<63:56>(v20091)
  t557 = extract<55:48>(v20091)
  t558 = extract<47:40>(v20091)
  t559 = extract<39:32>(v20091)
  t560 = extract<31:24>(v20091)
  t561 = extract<23:16>(v20091)
  t562 = extract<15:8>(v20091)
  t563 = extract<63:56>(v20158)
  t564 = extract<55:48>(v20158)
  t565 = extract<47:40>(v20158)
  t566 = extract<39:32>(v20158)
  t567 = extract<31:24>(v20158)
  t568 = extract<23:16>(v20158)
  t569 = extract<15:8>(v20158)
  t570 = extract<63:56>(v20242)
  t571 = extract<55:48>(v20242)
  t572 = extract<47:40>(v20242)
  t573 = extract<39:32>(v20242)
  t574 = extract<31:24>(v20242)
  t575 = extract<23:16>(v20242)
  t576 = extract<15:8>(v20242)
  t577 = extract<31:0>(v20264)
  t578 = extract<63:56>(v20336)
  t579 = extract<55:48>(v20336)
  t580 = extract<47:40>(v20336)
  t581 = extract<39:32>(v20336)
  t582 = extract<31:24>(v20336)
  t583 = extract<23:16>(v20336)
  t584 = extract<15:8>(v20336)
  t585 = ((((v20247 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)) & ((v20341 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v20367)
  t587 = extract<63:56>(v20428)
  t588 = extract<55:48>(v20428)
  t589 = extract<47:40>(v20428)
  t590 = extract<39:32>(v20428)
  t591 = extract<31:24>(v20428)
  t592 = extract<23:16>(v20428)
  t593 = extract<15:8>(v20428)
  t594 = (v20368 | v19365)
  t595 = extract<63:56>(v20472)
  t596 = extract<55:48>(v20472)
  t597 = extract<47:40>(v20472)
  t598 = extract<39:32>(v20472)
  t599 = extract<31:24>(v20472)
  t600 = extract<23:16>(v20472)
  t601 = extract<15:8>(v20472)
  t602 = extract<63:56>(v20528)
  t603 = extract<55:48>(v20528)
  t604 = extract<47:40>(v20528)
  t605 = extract<39:32>(v20528)
  t606 = extract<31:24>(v20528)
  t607 = extract<23:16>(v20528)
  t608 = extract<15:8>(v20528)
  t609 = (v20581 - 0x1)
  t610 = (0xffffffff + zext<?>(v20655))
  t611 = (v20661 - extract<31:0>(v20551))
  t612 = (v20679 - v20581)
  t613 = (v20670 + zext<?>(v20688))
  t614 = (v20694 >> 0x1c)
  t615 = (v20877 & 0x1)
  t616 = (((((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))) & extract<7:0>(v20920)) ^ (((v21058 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v20885) & extract<7:0>(v20920)) ^ extract<7:0>(v20885)))))
  t617 = zext<?>(v21231)
  t618 = extract<31:24>(v21232)
  t619 = extract<23:16>(v21232)
  t620 = extract<15:8>(v21232)
  t621 = extract<63:56>(v21287)
  t622 = extract<55:48>(v21287)
  t623 = extract<47:40>(v21287)
  t624 = extract<39:32>(v21287)
  t625 = extract<31:24>(v21287)
  t626 = extract<23:16>(v21287)
  t627 = extract<15:8>(v21287)
  t628 = (v21831 - v21838)
  t629 = ((v21846 == 1) ? 0x1 : 0x0)
  t630 = (v21905 - v21912)
  t631 = ((v21920 == 1) ? 0x1 : 0x0)
  t632 = (v21981 - v21988)
  t633 = ((v21996 == 1) ? 0x1 : 0x0)
  t634 = extract<31:0>(v21928)
  t635 = ((((v21920 == 1) ? 0x1 : 0x0) & ((v21846 == 1) ? 0x1 : 0x0)) & ((v21996 == 1) ? 0x1 : 0x0))
  t636 = zext<?>(v22021)
  t637 = extract<63:56>(v22023)
  t638 = extract<55:48>(v22023)
  t639 = extract<47:40>(v22023)
  t640 = extract<39:32>(v22023)
  t641 = extract<31:24>(v22022)
  t642 = extract<23:16>(v22022)
  t643 = extract<15:8>(v22022)
  t644 = extract<63:56>(v22131)
  t645 = extract<55:48>(v22131)
  t646 = extract<47:40>(v22131)
  t647 = extract<39:32>(v22131)
  t648 = extract<31:24>(v22131)
  t649 = extract<23:16>(v22131)
  t650 = extract<15:8>(v22131)
  t651 = extract<63:56>(v22280)
  t652 = extract<55:48>(v22280)
  t653 = extract<47:40>(v22280)
  t654 = extract<39:32>(v22280)
  t655 = extract<31:24>(v22280)
  t656 = extract<23:16>(v22280)
  t657 = extract<15:8>(v22280)
  t658 = ((((v20341 == 1) ? 0x1 : 0x0) & ((v20163 == 1) ? 0x1 : 0x0)) & ((v20247 == 1) ? 0x1 : 0x0))
  t659 = zext<?>(v22609)
  t660 = extract<63:56>(v22859)
  t661 = extract<55:48>(v22859)
  t662 = extract<47:40>(v22859)
  t663 = extract<39:32>(v22859)
  t664 = extract<31:24>(v22859)
  t665 = extract<23:16>(v22859)
  t666 = extract<15:8>(v22859)
  t667 = (((v19341 == 1) ? 0x1 : 0x0) & ((v19132 == 1) ? 0x1 : 0x0))
  t668 = zext<?>(v22878)
  t669 = (extract<31:0>(v22882) & v22879)
  t670 = extract<63:56>(v22885)
  t671 = extract<55:48>(v22885)
  t672 = extract<47:40>(v22885)
  t673 = extract<39:32>(v22885)
  t674 = extract<31:24>(v22884)
  t675 = extract<23:16>(v22884)
  t676 = extract<15:8>(v22884)
  t677 = (extract<31:0>(v22626) ^ extract<31:0>(v22648))
  t678 = (0x5b71aa4f * v22903)
  t679 = (extract<31:0>(v22664) ^ extract<31:0>(v22686))
  t680 = (0x6b8ec68d * v22916)
  t681 = (v22924 ^ v22911)
  t682 = extract<63:56>(v22930)
  t683 = extract<55:48>(v22930)
  t684 = extract<47:40>(v22930)
  t685 = extract<39:32>(v22930)
  t686 = extract<31:24>(v22929)
  t687 = extract<23:16>(v22929)
  t688 = extract<15:8>(v22929)
  t689 = (v22610 | v22884)
  t690 = extract<63:56>(v22974)
  t691 = extract<55:48>(v22974)
  t692 = extract<47:40>(v22974)
  t693 = extract<39:32>(v22974)
  t694 = (v22929 ^ 0x6ac)
  t695 = (0x3cbf - v22996)
  t696 = extract<63:56>(v23007)
  t697 = extract<55:48>(v23007)
  t698 = extract<47:40>(v23007)
  t699 = extract<39:32>(v23007)
  t700 = extract<31:24>(v23006)
  t701 = extract<23:16>(v23006)
  t702 = extract<15:8>(v23006)
  t703 = (v23006 & 0xffff)
  t704 = (v23030 >> 0xe)
  t705 = extract<31:24>(v23038)
  t706 = extract<23:16>(v23038)
  t707 = extract<15:8>(v23038)
  t708 = (v23006 >> 0x7)
  t709 = extract<63:56>(v23058)
  t710 = extract<55:48>(v23058)
  t711 = extract<47:40>(v23058)
  t712 = extract<39:32>(v23058)
  t713 = extract<31:24>(v23057)
  t714 = extract<23:16>(v23057)
  t715 = extract<15:8>(v23057)
  t716 = (extract<7:0>(v23057) & 0x7f)
  t717 = extract<31:0>(v23104)
  t718 = -((extract<7:0>(v23006) & 0x7f))
  t719 = (v23057 + extract<31:0>(v23130))
  t720 = extract<31:0>(v23143)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181503797: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18176328d: mov rbp, rsp
    rbp = v2796;

    // 0x181763290: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x181763297: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x18176329f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1817632a7: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2757;

    // 0x1817632c6: imul rax, r10
    rax = t1;

    // 0x1817632db: mov r11, rsi
    r11 = v2848;

    // 0x1817632e5: mov rsi, rdx
    rsi = v2820;

    // 0x18176334f: mov r9, rdi
    r9 = v2822;

    // 0x181763385: imul rdx, r10
    rdx = t2;

    // 0x181763389: add rdx, rbp
    rdx = t3;

    // 0x18176338c: add rdx, -0x360
    rdx = t4;

    // 0x181763393: add rdx, rdi
    rdx = v3040;

    // 0x181763396: sub rdx, rcx
    rdx = t5;

    // 0x1817633a3: add rsi, rdx
    rsi = t6;

    // 0x1817633a6: add rax, r11
    rax = v2835;

    // 0x1817633a9: add rax, rcx
    rax = t7;

    // 0x1817633b4: imul rsi, rcx
    rsi = v3066;

    // 0x1817633b8: mov r8, rcx
    r8 = v3099;

    // 0x1817633c2: add rax, rsi
    rax = t8;

    // 0x1817633d8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1817633ef: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1817633fb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181763404: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18176340c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18176341b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18176345c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18176349a: imul rax, r10
    rax = t9;

    // 0x1817634a8: mov rcx, rdx
    rcx = v3202;

    // 0x1817634ab: mov rsi, rdx
    rsi = v3202;

    // 0x1817634b9: add rax, rbp
    rax = t10;

    // 0x1817634bc: add rax, -0x360
    rax = t11;

    // 0x1817634c2: add rcx, rax
    rcx = t12;

    // 0x1817634d2: sub rcx, rax
    rcx = t13;

    // 0x1817634d5: mov r9, rax
    r9 = v3365;

    // 0x1817634e9: add rax, rcx
    rax = t14;

    // 0x1817634ec: mov rdi, rax
    rdi = v3395;

    // 0x1817634f7: mov rax, rbx
    rax = v3269;

    // 0x181763505: mov r13, rbx
    r13 = v3422;

    // 0x18176350c: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x181763533: imul rsi, r10
    rsi = t15;

    // 0x18176353e: imul rdi, r8
    rdi = v3403;

    // 0x18176355d: lea rdx, [rsi + r9]
    rdx = t16;

    // 0x181763561: add rdx, rdi
    rdx = t17;

    // 0x1817635c7: mov rsi, r10
    rsi = v3639;

    // 0x1817635e0: mov r13, rsi
    r13 = v3714;

    // 0x181763650: mov r8, r13
    r8 = v3918;

    // 0x18176365a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3405;

    // 0x18176367f: mov r14, qword ptr [rbp - 0x128]
    r14 = v2822;

    // 0x181763702: mov rax, qword ptr [rbp - 0x20]
    rax = v3422;

    // 0x1817637a7: mov rsi, rdx
    rsi = v4445;

    // 0x1817637aa: xor rsi, r8
    rsi = v4452;

    // 0x1817637b1: mov rcx, rsi
    rcx = v4463;

    // 0x1817637b8: mov rdi, rsi
    rdi = v4463;

    // 0x1817637cf: mov r10, rdx
    r10 = v4445;

    // 0x1817637d2: xor r10, r9
    r10 = v4499;

    // 0x1817637d9: mov rcx, r10
    rcx = v4510;

    // 0x1817637e0: mov rsi, r10
    rsi = v4510;

    // 0x181763802: mov r9, rdx
    r9 = v4445;

    // 0x181763805: xor r9, r8
    r9 = v4561;

    // 0x18176380c: mov rcx, r9
    rcx = v4572;

    // 0x181763813: mov r10, r9
    r10 = v4572;

    // 0x18176384e: xor rdx, r8
    rdx = v4644;

    // 0x181763855: mov rcx, rdx
    rcx = v4653;

    // 0x18176385c: mov r9, rdx
    r9 = v4653;

    // 0x181763881: mov r8, qword ptr [rbp - 0x50]
    r8 = v3409;

    // 0x1817638a2: mov rdi, r8
    rdi = v4723;

    // 0x1817638ac: mov r11, r15
    r11 = v3938;

    // 0x1817638f8: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3918;

    // 0x181763924: mov r14, qword ptr [rbp - 0x40]
    r14 = v3579;

    // 0x18176393e: mov r12, rdi
    r12 = v4777;

    // 0x181763954: mov r15, r11
    r15 = v4788;

    // 0x18176398d: mov r10, rdi
    r10 = v5158;

    // 0x181763a2a: mov rax, r14
    rax = v4998;

    // 0x181763a38: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3405;

    // 0x181763a3c: mov rsi, rcx
    rsi = v5445;

    // 0x181763a43: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3409;

    // 0x181763a47: mov rdi, rdx
    rdi = v5456;

    // 0x181763a62: mov r14, rcx
    r14 = v5445;

    // 0x181763a68: mov r10, rax
    r10 = v5500;

    // 0x181763a8d: mov r15, rax
    r15 = v5522;

    // 0x181763b6a: mov rsi, rdx
    rsi = v5912;

    // 0x181763b6d: xor rsi, r8
    rsi = v5919;

    // 0x181763b74: mov rcx, rsi
    rcx = v5930;

    // 0x181763b7b: mov rax, rsi
    rax = v5930;

    // 0x181763b92: mov rbx, rdx
    rbx = v5912;

    // 0x181763b95: xor rbx, rsi
    rbx = v5966;

    // 0x181763b9c: mov rcx, rbx
    rcx = v5977;

    // 0x181763ba3: mov r9, rbx
    r9 = v5977;

    // 0x181763bc5: mov r8, rdx
    r8 = v5912;

    // 0x181763bc8: xor r8, rsi
    r8 = v6028;

    // 0x181763bcf: mov rcx, r8
    rcx = v6039;

    // 0x181763bd6: mov rbx, r8
    rbx = v6039;

    // 0x181763c11: xor rdx, rsi
    rdx = v6111;

    // 0x181763c18: mov rcx, rdx
    rcx = v6120;

    // 0x181763c1f: mov r9, rdx
    r9 = v6120;

    // 0x181763c4a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3409;

    // 0x181763c78: mov r8, rsi
    r8 = v6217;

    // 0x181763c8f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4897;

    // 0x181763ccd: mov r10, rax
    r10 = v6392;

    // 0x181763cd0: xor r10, r8
    r10 = v6399;

    // 0x181763cd7: mov rcx, r10
    rcx = v6410;

    // 0x181763cde: mov r9, r10
    r9 = v6410;

    // 0x181763cf9: mov r10, rax
    r10 = v6392;

    // 0x181763cfc: xor r10, r8
    r10 = v6450;

    // 0x181763d03: mov rcx, r10
    rcx = v6461;

    // 0x181763d0a: mov rbx, r10
    rbx = v6461;

    // 0x181763d28: mov r15, rax
    r15 = v6392;

    // 0x181763d2b: xor r15, r10
    r15 = v6508;

    // 0x181763d32: mov rcx, r15
    rcx = v6519;

    // 0x181763d39: mov r8, r15
    r8 = v6519;

    // 0x181763d64: xor rax, r10
    rax = v6575;

    // 0x181763d6b: mov rcx, rax
    rcx = v6584;

    // 0x181763d72: mov rbx, rax
    rbx = v6584;

    // 0x181763da9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5232;

    // 0x181763de1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3918;

    // 0x181763e11: mov r8, qword ptr [rbp - 0x128]
    r8 = v2822;

    // 0x181763e51: mov r14, qword ptr [rbp - 0x258]
    r14 = v5158;

    // 0x181763ea7: mov rax, qword ptr [rbp - 0xf0]
    rax = v5522;

    // 0x181763ec6: mov r8, rax
    r8 = v6998;

    // 0x181763f2b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3409;

    // 0x181763f2f: mov rdx, r15
    rdx = v7237;

    // 0x181763f36: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3579;

    // 0x181763f3a: mov rax, rdi
    rax = v7248;

    // 0x181763f48: mov rax, qword ptr [rbp - 0x10]
    rax = v3405;

    // 0x181763f4c: mov rcx, rax
    rcx = v7270;

    // 0x181763f7b: mov rsi, r15
    rsi = v7237;

    // 0x181763f82: mov rdx, rdi
    rdx = v7248;

    // 0x181763f8d: mov rdx, rax
    rdx = v7270;

    // 0x181763fb2: mov r9, r10
    r9 = v7387;

    // 0x181763fc9: mov r14, r9
    r14 = v7443;

    // 0x181763fcf: mov r13, r12
    r13 = v7455;

    // 0x181763fdd: mov r9, r15
    r9 = v7237;

    // 0x181763fe4: mov r15, qword ptr [rbp - 0x40]
    r15 = v3579;

    // 0x181763fe8: mov r11, r15
    r11 = v7491;

    // 0x181763ff3: mov r12, rax
    r12 = v7270;

    // 0x181764082: mov rsi, r15
    rsi = v7491;

    // 0x181764090: mov rsi, rax
    rsi = v7270;

    // 0x181764097: mov r9, qword ptr [rbp - 0x50]
    r9 = v3409;

    // 0x18176409b: mov rdi, r9
    rdi = v7793;

    // 0x1817640ab: mov r8, r15
    r8 = v7491;

    // 0x1817640b9: mov r8, rax
    r8 = v7270;

    // 0x1817641cc: mov r9, rdi
    r9 = v8225;

    // 0x1817641cf: xor r9, r8
    r9 = v8232;

    // 0x1817641d6: mov rcx, r9
    rcx = v8243;

    // 0x1817641dd: mov rsi, r9
    rsi = v8243;

    // 0x1817641f1: mov r11, rdi
    r11 = v8225;

    // 0x1817641f4: xor r11, r10
    r11 = v8272;

    // 0x1817641fb: mov rcx, r11
    rcx = v8283;

    // 0x181764202: mov rbx, r11
    rbx = v8283;

    // 0x181764234: mov r10, rdi
    r10 = v8225;

    // 0x181764237: xor r10, r8
    r10 = v8350;

    // 0x18176423e: mov rcx, r10
    rcx = v8361;

    // 0x181764245: mov r11, r10
    r11 = v8361;

    // 0x18176424c: shr r11, cl
    r11 = v8376;

    // 0x181764273: xor rdi, r9
    rdi = v8424;

    // 0x18176427a: mov rcx, rdi
    rcx = v8433;

    // 0x181764281: mov r10, rdi
    r10 = v8433;

    // 0x1817642a8: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6199;

    // 0x1817642e8: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v7724;

    // 0x1817642f4: mov rdi, rax
    rdi = v8617;

    // 0x181764301: mov r8, rdx
    r8 = v8629;

    // 0x181764340: mov r12, qword ptr [rbp - 0x50]
    r12 = v3409;

    // 0x181764344: mov rsi, r12
    rsi = v8758;

    // 0x18176434b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3405;

    // 0x18176434f: mov rdx, rcx
    rdx = v8769;

    // 0x181764366: mov r11, rax
    r11 = v8798;

    // 0x18176437e: mov rax, qword ptr [rbp - 0x40]
    rax = v3579;

    // 0x181764382: mov rdx, rax
    rdx = v8841;

    // 0x181764397: mov rdx, r12
    rdx = v8758;

    // 0x1817643a3: mov rdi, rax
    rdi = v8841;

    // 0x1817643b1: mov rdi, rcx
    rdi = v8769;

    // 0x1817643f6: mov r11, rax
    r11 = v8841;

    // 0x181764405: mov r11, r12
    r11 = v8758;

    // 0x18176446b: mov rax, rcx
    rax = v9233;

    // 0x181764475: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3405;

    // 0x181764479: mov rdx, rcx
    rdx = v9253;

    // 0x181764480: mov r10, qword ptr [rbp - 0x40]
    r10 = v3579;

    // 0x181764488: mov rdi, r12
    rdi = v8758;

    // 0x18176448f: mov r15, qword ptr [rbp - 0x78]
    r15 = v3256;

    // 0x1817644a9: mov rdx, r10
    rdx = v9264;

    // 0x1817644c1: mov rdx, r10
    rdx = v9264;

    // 0x1817644cf: mov rax, rcx
    rax = v9253;

    // 0x1817644d6: mov rcx, rax
    rcx = v9370;

    // 0x18176452d: mov rax, qword ptr [rbp - 0xf8]
    rax = v8798;

    // 0x1817645e0: mov rbx, r11
    rbx = v9738;

    // 0x1817645e3: xor rbx, rax
    rbx = v9745;

    // 0x1817645ea: mov rcx, rbx
    rcx = v9756;

    // 0x1817645f1: mov rsi, rbx
    rsi = v9756;

    // 0x181764605: mov r9, r11
    r9 = v9738;

    // 0x181764608: xor r9, rax
    r9 = v9785;

    // 0x18176460f: mov rcx, r9
    rcx = v9796;

    // 0x181764616: mov rdx, r9
    rdx = v9796;

    // 0x18176462a: mov r8, r11
    r8 = v9738;

    // 0x18176462d: xor r8, r13
    r8 = v9825;

    // 0x181764634: mov rcx, r8
    rcx = v9836;

    // 0x18176463b: mov rdi, r8
    rdi = v9836;

    // 0x18176464f: xor r11, r12
    r11 = v9865;

    // 0x181764656: mov rcx, r11
    rcx = v9874;

    // 0x18176465d: mov r10, r11
    r10 = v9874;

    // 0x181764667: mov rax, qword ptr [rbp - 0x50]
    rax = v3409;

    // 0x181764670: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3405;

    // 0x181764674: mov r15, qword ptr [rbp - 0x40]
    r15 = v3579;

    // 0x18176468d: mov r15, rax
    r15 = v9923;

    // 0x181764729: mov r8, qword ptr [rbp - 0x168]
    r8 = v9233;

    // 0x18176475f: mov rdx, r8
    rdx = v10214;

    // 0x181764762: xor rdx, rax
    rdx = v10221;

    // 0x181764769: mov rcx, rdx
    rcx = v10232;

    // 0x181764770: mov r10, rdx
    r10 = v10232;

    // 0x181764784: mov rbx, r8
    rbx = v10214;

    // 0x181764787: xor rbx, r11
    rbx = v10261;

    // 0x18176478e: mov rcx, rbx
    rcx = v10272;

    // 0x181764795: mov r9, rbx
    r9 = v10272;

    // 0x1817647a9: mov r15, r8
    r15 = v10214;

    // 0x1817647ac: xor r15, r14
    r15 = v10301;

    // 0x1817647b3: mov rcx, r15
    rcx = v10312;

    // 0x1817647ba: mov r13, r15
    r13 = v10312;

    // 0x1817647ce: xor r8, r12
    r8 = v10341;

    // 0x1817647d5: mov rcx, r8
    rcx = v10350;

    // 0x1817647dc: mov rax, r8
    rax = v10350;

    // 0x181764870: mov rdx, qword ptr [rbp - 0x2b8]
    rdx = v9157;

    // 0x18176489a: mov r11, qword ptr [rbp - 0x310]
    r11 = v8990;

    // 0x1817648bf: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8512;

    // 0x1817648df: mov r14, qword ptr [rbp - 0x178]
    r14 = v8660;

    // 0x181764902: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9332;

    // 0x181764971: mov rsi, qword ptr [rbp - 0x200]
    rsi = v8679;

    // 0x181764987: mov rcx, r14
    rcx = v10696;

    // 0x18176498f: mov rax, rsi
    rax = v10976;

    // 0x1817649b3: mov rdx, qword ptr [rbp - 0x328]
    rdx = v7455;

    // 0x1817649f9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3579;

    // 0x1817649ff: mov rax, qword ptr [rbp - 0x78]
    rax = v3256;

    // 0x181764a13: mov r8, qword ptr [rbp - 0x260]
    r8 = v3243;

    // 0x181764a78: mov r14, qword ptr [rbp - 0x60]
    r14 = v3583;

    // 0x181764aad: mov r15, r11
    r15 = v11423;

    // 0x181764b22: mov rdi, qword ptr [rbp - 0x220]
    rdi = v4043;

    // 0x181764b4b: mov r11, qword ptr [rbp - 0x228]
    r11 = v4072;

    // 0x181764b59: mov rax, qword ptr [rbp - 0x40]
    rax = v3579;

    // 0x181764be6: mov r9, r11
    r9 = v11787;

    // 0x181764c44: mov rdi, r9
    rdi = v12040;

    // 0x181764c47: xor rdi, rax
    rdi = v12047;

    // 0x181764c4e: mov rcx, rdi
    rcx = v12058;

    // 0x181764c55: mov rsi, rdi
    rsi = v12058;

    // 0x181764c69: mov r10, r9
    r10 = v12040;

    // 0x181764c6c: xor r10, rax
    r10 = v12087;

    // 0x181764c73: mov rcx, r10
    rcx = v12098;

    // 0x181764c7a: mov r11, r10
    r11 = v12098;

    // 0x181764c8e: mov r14, r9
    r14 = v12040;

    // 0x181764c91: xor r14, rax
    r14 = v12127;

    // 0x181764c98: mov rcx, r14
    rcx = v12138;

    // 0x181764c9f: mov r15, r14
    r15 = v12138;

    // 0x181764cb3: xor r9, r12
    r9 = v12167;

    // 0x181764cba: mov rcx, r9
    rcx = v12176;

    // 0x181764cc1: mov r13, r9
    r13 = v12176;

    // 0x181764cd2: mov r8, qword ptr [rbp - 0x78]
    r8 = v3256;

    // 0x181764d90: mov rax, qword ptr [rbp - 0x30]
    rax = v4897;

    // 0x181764d94: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11606;

    // 0x181764dae: mov r15, qword ptr [rbp - 0x148]
    r15 = v5002;

    // 0x181764df4: mov r12, qword ptr [rbp - 0x108]
    r12 = v5049;

    // 0x181764e2e: mov r13, r11
    r13 = v12695;

    // 0x181764e3f: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5194;

    // 0x181764ebd: mov rsi, r8
    rsi = v12226;

    // 0x181764ec4: mov r14, qword ptr [rbp - 0x210]
    r14 = v5427;

    // 0x181764ed7: mov r11, rax
    r11 = v12958;

    // 0x181764ee1: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5478;

    // 0x181764eff: mov r15, rdx
    r15 = v12978;

    // 0x181764fd7: mov r11, r10
    r11 = v13344;

    // 0x181764fda: xor r11, rax
    r11 = v13351;

    // 0x181764fe1: mov rcx, r11
    rcx = v13362;

    // 0x181764fe8: mov rdi, r11
    rdi = v13362;

    // 0x181764ffc: mov r9, r10
    r9 = v13344;

    // 0x181764fff: xor r9, rax
    r9 = v13391;

    // 0x181765006: mov rcx, r9
    rcx = v13402;

    // 0x18176500d: mov r8, r9
    r8 = v13402;

    // 0x181765021: mov rsi, r10
    rsi = v13344;

    // 0x181765024: xor rsi, r12
    rsi = v13431;

    // 0x18176502b: mov rcx, rsi
    rcx = v13442;

    // 0x181765032: mov rdx, rsi
    rdx = v13442;

    // 0x181765046: xor r10, r15
    r10 = v13471;

    // 0x18176504d: mov rcx, r10
    rcx = v13480;

    // 0x181765054: mov r13, r10
    r13 = v13480;

    // 0x181765068: mov r14, qword ptr [rbp - 0x40]
    r14 = v3579;

    // 0x181765123: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v12904;

    // 0x18176515b: mov rdi, rsi
    rdi = v13840;

    // 0x18176515e: xor rdi, rax
    rdi = v13847;

    // 0x181765165: mov rcx, rdi
    rcx = v13858;

    // 0x18176516c: mov r8, rdi
    r8 = v13858;

    // 0x181765180: mov r15, rsi
    r15 = v13840;

    // 0x181765183: xor r15, r10
    r15 = v13887;

    // 0x18176518a: mov rcx, r15
    rcx = v13898;

    // 0x181765191: mov rbx, r15
    rbx = v13898;

    // 0x1817651a5: mov rdx, rsi
    rdx = v13840;

    // 0x1817651a8: xor rdx, r11
    rdx = v13927;

    // 0x1817651af: mov rcx, rdx
    rcx = v13938;

    // 0x1817651b6: mov r12, rdx
    r12 = v13938;

    // 0x1817651ca: xor rsi, r14
    rsi = v13967;

    // 0x1817651d1: mov rcx, rsi
    rcx = v13976;

    // 0x1817651d8: mov rax, rsi
    rax = v13976;

    // 0x181765241: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12728;

    // 0x181765278: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11606;

    // 0x1817652aa: mov r8, qword ptr [rbp - 0x120]
    r8 = v10765;

    // 0x1817652da: mov r10, qword ptr [rbp - 0x250]
    r10 = v12695;

    // 0x181765331: mov rax, qword ptr [rbp - 0x118]
    rax = v12958;

    // 0x181765343: mov rsi, rax
    rsi = v14455;

    // 0x18176538f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12478;

    // 0x1817653a3: mov rax, rcx
    rax = v14639;

    // 0x1817653ba: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3256;

    // 0x1817653be: mov rdx, rdi
    rdx = v14674;

    // 0x1817653c5: mov r8, qword ptr [rbp - 0x188]
    r8 = v7252;

    // 0x1817653ec: mov r10, rdi
    r10 = v14674;

    // 0x1817653ef: mov r9, rdi
    r9 = v14674;

    // 0x1817653fd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7351;

    // 0x181765454: mov rsi, r9
    rsi = v14744;

    // 0x18176545b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7766;

    // 0x181765485: mov r11, qword ptr [rbp - 0x240]
    r11 = v7822;

    // 0x181765492: mov rdi, r9
    rdi = v14744;

    // 0x18176552a: mov rdx, r11
    rdx = v15056;

    // 0x181765582: mov r11, r10
    r11 = v15315;

    // 0x181765585: xor r11, rax
    r11 = v15322;

    // 0x18176558c: mov rcx, r11
    rcx = v15333;

    // 0x181765593: mov rbx, r11
    rbx = v15333;

    // 0x1817655a7: mov r9, r10
    r9 = v15315;

    // 0x1817655aa: xor r9, r13
    r9 = v15362;

    // 0x1817655b1: mov rcx, r9
    rcx = v15373;

    // 0x1817655b8: mov r8, r9
    r8 = v15373;

    // 0x1817655cc: mov rdi, r10
    rdi = v15315;

    // 0x1817655cf: xor rdi, r15
    rdi = v15402;

    // 0x1817655d6: mov rcx, rdi
    rcx = v15413;

    // 0x1817655dd: mov rsi, rdi
    rsi = v15413;

    // 0x1817655f1: mov r14, qword ptr [rbp - 0x40]
    r14 = v13540;

    // 0x18176560f: xor r10, r12
    r10 = v15495;

    // 0x181765616: mov rcx, r10
    rcx = v15504;

    // 0x18176561d: mov rax, r10
    rax = v15504;

    // 0x1817656f6: mov r13, qword ptr [rbp - 0x78]
    r13 = v3256;

    // 0x1817656fa: mov rax, r13
    rax = v15804;

    // 0x181765701: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7495;

    // 0x18176570d: mov rsi, rax
    rsi = v15808;

    // 0x18176572f: mov rbx, qword ptr [rbp - 0x130]
    rbx = v14746;

    // 0x181765760: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14781;

    // 0x1817657ba: mov r15, r13
    r15 = v15804;

    // 0x1817657c1: mov rax, qword ptr [rbp - 0x208]
    rax = v8845;

    // 0x1817657f4: mov rax, r13
    rax = v15804;

    // 0x1817657fb: mov r14, qword ptr [rbp - 0x180]
    r14 = v8892;

    // 0x181765843: mov r8, r13
    r8 = v15804;

    // 0x18176584a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9024;

    // 0x1817658ba: mov rcx, r13
    rcx = v15804;

    // 0x1817658bd: mov r11, r13
    r11 = v15804;

    // 0x1817658c4: mov r10, qword ptr [rbp - 0x248]
    r10 = v9314;

    // 0x1817658e4: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9350;

    // 0x1817658ef: mov rsi, rcx
    rsi = v16522;

    // 0x18176595e: mov rsi, r10
    rsi = v16511;

    // 0x18176596a: mov r9, rsi
    r9 = v16770;

    // 0x181765996: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13540;

    // 0x1817659ea: mov rdi, rsi
    rdi = v16982;

    // 0x1817659ed: xor rdi, rax
    rdi = v16989;

    // 0x1817659f4: mov rcx, rdi
    rcx = v17000;

    // 0x1817659fb: mov rbx, rdi
    rbx = v17000;

    // 0x181765a0f: mov rdx, rsi
    rdx = v16982;

    // 0x181765a12: xor rdx, r13
    rdx = v17029;

    // 0x181765a19: mov rcx, rdx
    rcx = v17040;

    // 0x181765a20: mov r12, rdx
    r12 = v17040;

    // 0x181765a34: mov rax, rsi
    rax = v16982;

    // 0x181765a37: xor rax, r10
    rax = v17069;

    // 0x181765a3e: mov rcx, rax
    rcx = v17080;

    // 0x181765a45: mov r11, rax
    r11 = v17080;

    // 0x181765a59: xor rsi, r9
    rsi = v17109;

    // 0x181765a60: mov rcx, rsi
    rcx = v17118;

    // 0x181765a67: mov r15, rsi
    r15 = v17118;

    // 0x181765ad6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16871;

    // 0x181765ae3: mov rdx, rcx
    rdx = v17266;

    // 0x181765b20: mov rsi, rax
    rsi = v17359;

    // 0x181765b23: xor rsi, rdx
    rsi = v17366;

    // 0x181765b2a: mov rcx, rsi
    rcx = v17377;

    // 0x181765b31: mov rdi, rsi
    rdi = v17377;

    // 0x181765b45: mov r8, rax
    r8 = v17359;

    // 0x181765b48: xor r8, r14
    r8 = v17406;

    // 0x181765b4f: mov rcx, r8
    rcx = v17417;

    // 0x181765b56: mov rbx, r8
    rbx = v17417;

    // 0x181765b6a: mov r11, rax
    r11 = v17359;

    // 0x181765b6d: xor r11, r9
    r11 = v17446;

    // 0x181765b74: mov rcx, r11
    rcx = v17457;

    // 0x181765b7b: mov r10, r11
    r10 = v17457;

    // 0x181765b8f: xor rax, r12
    rax = v17486;

    // 0x181765b96: mov rcx, rax
    rcx = v17495;

    // 0x181765b9d: mov r13, rax
    r13 = v17495;

    // 0x181765c04: mov r9, qword ptr [rbp - 0x120]
    r9 = v10765;

    // 0x181765c34: mov rdi, qword ptr [rbp - 0x180]
    rdi = v16303;

    // 0x181765c5b: mov r10, qword ptr [rbp - 0x40]
    r10 = v16871;

    // 0x181765c64: mov r8, qword ptr [rbp - 0x240]
    r8 = v16258;

    // 0x181765c90: mov r8, qword ptr [rbp - 0x188]
    r8 = v16024;

    // 0x181765cef: mov rax, qword ptr [rbp - 0x78]
    rax = v16522;

    // 0x181765cff: mov rsi, rax
    rsi = v17963;

    // 0x181765d45: mov rdx, qword ptr [rbp - 0x290]
    rdx = v15785;

    // 0x181765d5d: mov rax, rdx
    rax = v18143;

    // 0x181765d6c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v14706;

    // 0x181765da1: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v7647;

    // 0x181765e02: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v15713;

    // 0x181765e3d: mov rax, qword ptr [rbp - 0x260]
    rax = v3243;

    // 0x181765e7a: mov rax, qword ptr [rbp - 0x60]
    rax = v15819;

    // 0x181765e7e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v15974;

    // 0x181765f1a: mov r10, qword ptr [rbp - 0x260]
    r10 = v3243;

    // 0x181765f21: mov rcx, r10
    rcx = v18757;

    // 0x181765f97: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3471;

    // 0x181765f9e: mov rsi, r9
    rsi = v18938;

    // 0x181765fa1: xor rsi, rax
    rsi = t18;

    // 0x181765fa4: imul rsi, rax
    rsi = t19;

    // 0x181765fa8: mov rcx, rsi
    rcx = v18949;

    // 0x181765fab: shr rcx, 0x3c
    rcx = t20;

    // 0x181765faf: mov rdi, rsi
    rdi = v18949;

    // 0x181765fb2: shr rdi, 0x20
    rdi = t21;

    // 0x181765fb6: shr rdi, cl
    rdi = t22;

    // 0x181765fc3: mov r11, r9
    r11 = v18938;

    // 0x181765fc6: xor r11, rdx
    r11 = t23;

    // 0x181765fc9: imul r11, rdx
    r11 = t24;

    // 0x181765fcd: mov rcx, r11
    rcx = v18989;

    // 0x181765fd0: shr rcx, 0x3c
    rcx = t25;

    // 0x181765fd4: mov rbx, r11
    rbx = v18989;

    // 0x181765fd7: shr rbx, 0x20
    rbx = t26;

    // 0x181765fdb: shr rbx, cl
    rbx = t27;

    // 0x181766000: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3503;

    // 0x181766011: xor rdi, rsi
    rdi = t28;

    // 0x181766014: imul rdi, rax
    rdi = t29;

    // 0x181766018: xor rbx, r11
    rbx = t30;

    // 0x18176601b: imul rbx, rdx
    rbx = t31;

    // 0x181766026: mov rax, rcx
    rax = v19064;

    // 0x18176602c: xor rdi, rbx
    rdi = t32;

    // 0x181766039: xor rcx, rdi
    rcx = t33;

    // 0x18176604d: mov rsi, r9
    rsi = v18938;

    // 0x181766050: sete r11b
    r11 = t34;

    // 0x181766058: xor rsi, rdx
    rsi = t35;

    // 0x18176605b: imul rsi, rdx
    rsi = t36;

    // 0x18176605f: mov rcx, rsi
    rcx = v19162;

    // 0x181766062: shr rcx, 0x3c
    rcx = t37;

    // 0x181766066: mov rdi, rsi
    rdi = v19162;

    // 0x181766069: shr rdi, 0x20
    rdi = t38;

    // 0x18176606d: shr rdi, cl
    rdi = t39;

    // 0x181766070: xor rdi, rsi
    rdi = t40;

    // 0x181766073: imul rdi, rdx
    rdi = t41;

    // 0x181766077: xor rdi, rbx
    rdi = t42;

    // 0x18176608a: xor rcx, rdi
    rcx = t43;

    // 0x181766094: sete dl
    rdx = t44;

    // 0x181766097: mov r10, rdx
    r10 = v19247;

    // 0x1817660ab: mov rsi, r9
    rsi = v18938;

    // 0x1817660ae: xor rsi, rdx
    rsi = t45;

    // 0x1817660b1: imul rsi, rdx
    rsi = t46;

    // 0x1817660b5: mov rcx, rsi
    rcx = v19273;

    // 0x1817660b8: shr rcx, 0x3c
    rcx = t47;

    // 0x1817660bc: mov rdi, rsi
    rdi = v19273;

    // 0x1817660bf: shr rdi, 0x20
    rdi = t48;

    // 0x1817660c3: shr rdi, cl
    rdi = t49;

    // 0x1817660c6: mov ecx, r10d
    rcx = t50;

    // 0x1817660c9: and cl, r11b
    rcx = t51;

    // 0x1817660cc: movzx r9d, cl
    r9 = t52;

    // 0x1817660d0: xor rdi, rsi
    rdi = t53;

    // 0x1817660d3: imul rdi, rdx
    rdi = t54;

    // 0x1817660d7: xor rdi, rbx
    rdi = t55;

    // 0x1817660e4: xor rcx, rdi
    rcx = t56;

    // 0x1817660f3: sete cl
    rcx = t57;

    // 0x1817660f9: and r9d, ecx
    r9 = t58;

    // 0x181766100: mov rsi, r8
    rsi = v19076;

    // 0x181766103: imul rsi, r9
    rsi = t59;

    // 0x181766107: add rsi, rax
    rsi = t60;

    // 0x181766114: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2822;

    // 0x18176611e: mov rcx, qword ptr [rbp - 0x348]
    rcx = v3176;

    // 0x181766133: sub rcx, rsi
    rcx = v19419;

    // 0x18176614b: add r11, rsi
    r11 = v19427;

    // 0x181766171: mov r9, qword ptr [rbp - 0x308]
    r9 = v3204;

    // 0x181766178: mov rsi, r9
    rsi = v19493;

    // 0x18176617b: xor rsi, rcx
    rsi = t61;

    // 0x18176617e: imul rsi, rcx
    rsi = t62;

    // 0x181766182: mov rcx, rsi
    rcx = v19504;

    // 0x181766185: shr rcx, 0x3c
    rcx = t63;

    // 0x181766189: mov r10, rsi
    r10 = v19504;

    // 0x18176618c: shr r10, 0x20
    r10 = t64;

    // 0x181766190: shr r10, cl
    r10 = t65;

    // 0x18176619d: mov r14, r9
    r14 = v19493;

    // 0x1817661a0: xor r14, rcx
    r14 = t66;

    // 0x1817661a3: imul r14, rcx
    r14 = t67;

    // 0x1817661a7: mov rcx, r14
    rcx = v19544;

    // 0x1817661aa: shr rcx, 0x3c
    rcx = t68;

    // 0x1817661ae: mov r15, r14
    r15 = v19544;

    // 0x1817661b1: shr r15, 0x20
    r15 = t69;

    // 0x1817661b5: shr r15, cl
    r15 = t70;

    // 0x1817661c2: mov rdx, r9
    rdx = v19493;

    // 0x1817661c5: xor rdx, rax
    rdx = t71;

    // 0x1817661c8: imul rdx, rax
    rdx = t72;

    // 0x1817661cc: mov rcx, rdx
    rcx = v19584;

    // 0x1817661cf: shr rcx, 0x3c
    rcx = t73;

    // 0x1817661d3: mov r13, rdx
    r13 = v19584;

    // 0x1817661d6: shr r13, 0x20
    r13 = t74;

    // 0x1817661da: shr r13, cl
    r13 = t75;

    // 0x1817661e7: mov rax, r9
    rax = v19493;

    // 0x1817661ea: xor rax, r8
    rax = t76;

    // 0x1817661ed: imul rax, r8
    rax = t77;

    // 0x1817661f1: mov rcx, rax
    rcx = v19624;

    // 0x1817661f4: shr rcx, 0x3c
    rcx = t78;

    // 0x1817661f8: mov rdi, rax
    rdi = v19624;

    // 0x1817661fb: shr rdi, 0x20
    rdi = t79;

    // 0x1817661ff: shr rdi, cl
    rdi = t80;

    // 0x181766202: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3486;

    // 0x181766209: mov r12, qword ptr [rbp - 0x1f8]
    r12 = v3524;

    // 0x181766217: lea rcx, [r11 + rbp]
    rcx = v2808;

    // 0x181766242: imul r11, qword ptr [rbp - 0x70]
    r11 = t81;

    // 0x181766251: sub r12, r11
    r12 = t82;

    // 0x181766254: imul r12, qword ptr [rbp - 0x190]
    r12 = v19725;

    // 0x181766260: xor r10, rsi
    r10 = t83;

    // 0x18176626d: imul r10, rcx
    r10 = t84;

    // 0x181766271: xor r15, r14
    r15 = t85;

    // 0x18176627e: imul r15, rcx
    r15 = t86;

    // 0x181766282: xor r15, r10
    r15 = t87;

    // 0x18176628f: add rsi, r15
    rsi = t88;

    // 0x181766292: xor r13, rdx
    r13 = t89;

    // 0x18176629f: imul r13, rcx
    r13 = t90;

    // 0x1817662a3: xor r13, r10
    r13 = t91;

    // 0x1817662b0: xor rcx, r13
    rcx = t92;

    // 0x1817662b3: xor rdi, rax
    rdi = t93;

    // 0x1817662b6: imul rdi, r8
    rdi = t94;

    // 0x1817662ba: xor rdi, r10
    rdi = t95;

    // 0x1817662c7: xor rax, rdi
    rax = t96;

    // 0x1817662cc: or rax, rcx
    rax = t97;

    // 0x1817662cf: sete dil
    rdi = t98;

    // 0x1817662dd: mov rdx, r9
    rdx = v19493;

    // 0x1817662e0: xor rdx, rax
    rdx = t99;

    // 0x1817662e3: imul rdx, rax
    rdx = t100;

    // 0x1817662e7: mov rcx, rdx
    rcx = v19874;

    // 0x1817662ea: shr rcx, 0x3c
    rcx = t101;

    // 0x1817662ee: mov r8, rdx
    r8 = v19874;

    // 0x1817662f1: shr r8, 0x20
    r8 = t102;

    // 0x1817662f5: shr r8, cl
    r8 = t103;

    // 0x1817662f8: xor r8, rdx
    r8 = t104;

    // 0x1817662fb: imul r8, rax
    r8 = t105;

    // 0x1817662ff: xor r8, r10
    r8 = t106;

    // 0x181766312: sete r12b
    r12 = t107;

    // 0x181766320: mov r8, r9
    r8 = v19493;

    // 0x181766323: xor r8, rdx
    r8 = t108;

    // 0x181766326: imul r8, rdx
    r8 = t109;

    // 0x18176632a: mov rcx, r8
    rcx = v19951;

    // 0x18176632d: shr rcx, 0x3c
    rcx = t110;

    // 0x181766331: mov rax, r8
    rax = v19951;

    // 0x181766334: shr rax, 0x20
    rax = t111;

    // 0x181766338: shr rax, cl
    rax = t112;

    // 0x181766345: mov r14, r9
    r14 = v19493;

    // 0x181766348: xor r14, r10
    r14 = t113;

    // 0x18176634b: imul r14, r10
    r14 = t114;

    // 0x18176634f: mov rcx, r14
    rcx = v19991;

    // 0x181766352: shr rcx, 0x3c
    rcx = t115;

    // 0x181766356: mov r15, r14
    r15 = v19991;

    // 0x181766359: shr r15, 0x20
    r15 = t116;

    // 0x18176635d: shr r15, cl
    r15 = t117;

    // 0x181766360: and r12d, edi
    r12 = t118;

    // 0x181766363: imul r12, rsi
    r12 = t119;

    // 0x18176636e: xor rax, r8
    rax = t120;

    // 0x181766371: imul rax, rdx
    rax = t121;

    // 0x181766375: xor r15, r14
    r15 = t122;

    // 0x181766378: imul r15, r10
    r15 = t123;

    // 0x18176637c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2822;

    // 0x181766385: mov r8, qword ptr [rbp - 0x230]
    r8 = v2955;

    // 0x181766396: mov rcx, r12
    rcx = v20028;

    // 0x181766399: neg rcx
    rcx = t124;

    // 0x18176639c: mov r10, rcx
    r10 = v20091;

    // 0x1817663b0: sub rsi, r12
    rsi = t125;

    // 0x1817663b8: add rsi, rcx
    rsi = t126;

    // 0x1817663bf: mov r14, rsi
    r14 = v20132;

    // 0x1817663c9: xor r15, rax
    r15 = t127;

    // 0x1817663d6: xor rcx, r15
    rcx = t128;

    // 0x1817663ea: mov rsi, r9
    rsi = v19493;

    // 0x1817663ed: sete r15b
    r15 = t129;

    // 0x1817663f8: xor rsi, rdx
    rsi = t130;

    // 0x1817663fb: imul rsi, rdx
    rsi = t131;

    // 0x1817663ff: mov rcx, rsi
    rcx = v20193;

    // 0x181766402: shr rcx, 0x3c
    rcx = t132;

    // 0x181766406: mov rdi, rsi
    rdi = v20193;

    // 0x181766409: shr rdi, 0x20
    rdi = t133;

    // 0x18176640d: shr rdi, cl
    rdi = t134;

    // 0x181766410: xor rdi, rsi
    rdi = t135;

    // 0x181766413: imul rdi, rdx
    rdi = t136;

    // 0x181766417: xor rdi, rax
    rdi = t137;

    // 0x181766424: xor rcx, rdi
    rcx = t138;

    // 0x181766438: mov rsi, r9
    rsi = v19493;

    // 0x18176643b: sete r9b
    r9 = t139;

    // 0x181766446: xor rsi, rdx
    rsi = t140;

    // 0x181766449: imul rsi, rdx
    rsi = t141;

    // 0x18176644d: mov rcx, rsi
    rcx = v20277;

    // 0x181766450: shr rcx, 0x3c
    rcx = t142;

    // 0x181766454: mov rdi, rsi
    rdi = v20277;

    // 0x181766457: shr rdi, 0x20
    rdi = t143;

    // 0x18176645b: shr rdi, cl
    rdi = t144;

    // 0x18176645e: xor rdi, rsi
    rdi = t145;

    // 0x181766461: imul rdi, rdx
    rdi = t146;

    // 0x181766465: xor rdi, rax
    rdi = t147;

    // 0x181766468: mov eax, r9d
    rax = t148;

    // 0x18176646b: and al, r15b
    rax = t149;

    // 0x181766478: xor rcx, rdi
    rcx = t150;

    // 0x181766482: sete cl
    rcx = t151;

    // 0x18176648b: and al, cl
    rax = t152;

    // 0x18176648d: movzx edi, al
    rdi = t153;

    // 0x18176649a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3471;

    // 0x1817664a1: xor rsi, rdx
    rsi = t154;

    // 0x1817664a4: imul rsi, rdx
    rsi = t155;

    // 0x1817664a8: mov rcx, rsi
    rcx = v20382;

    // 0x1817664ab: shr rcx, 0x3c
    rcx = t156;

    // 0x1817664af: mov r9, rsi
    r9 = v20382;

    // 0x1817664b2: shr r9, 0x20
    r9 = t157;

    // 0x1817664b6: shr r9, cl
    r9 = t158;

    // 0x1817664b9: lea rax, [r11 + rbx]
    rax = t159;

    // 0x1817664bd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19733;

    // 0x1817664c4: xor r9, rsi
    r9 = t160;

    // 0x1817664c7: imul r9, rdx
    r9 = t161;

    // 0x1817664cb: xor r9, qword ptr [rbp - 0x18]
    r9 = t162;

    // 0x1817664d6: or edi, dword ptr [rbp - 0x70]
    rdi = t163;

    // 0x1817664e3: sub r10, r14
    r10 = v20099;

    // 0x1817664ea: lea rcx, [r10 + r9]
    rcx = t164;

    // 0x1817664f8: add rdx, rcx
    rdx = t165;

    // 0x181766503: sub rcx, rdx
    rcx = v20491;

    // 0x181766510: add rdx, rcx
    rdx = t166;

    // 0x181766517: mov r9, qword ptr [rbp - 0x68]
    r9 = v3189;

    // 0x18176651b: mov rdx, r9
    rdx = v20547;

    // 0x18176651e: shr rdx, 0x23
    rdx = t167;

    // 0x181766522: mov rcx, qword ptr [rbp - 0x318]
    rcx = v2848;

    // 0x181766529: mov r8, rcx
    r8 = v20558;

    // 0x181766530: mov rsi, r9
    rsi = v20547;

    // 0x181766533: neg rsi
    rsi = t168;

    // 0x181766540: and rsi, rdi
    rsi = t169;

    // 0x181766543: add rcx, rax
    rcx = v20415;

    // 0x181766546: mov r10, rcx
    r10 = v20588;

    // 0x181766553: sub rcx, r9
    rcx = t170;

    // 0x181766559: mov r14, r8
    r14 = v20562;

    // 0x18176656b: adc r14d, -1
    r14 = t171;

    // 0x18176656f: sub r14d, edx
    r14 = t172;

    // 0x181766572: and rcx, rdi
    rcx = t173;

    // 0x181766578: adc r14d, 0
    r14 = t174;

    // 0x18176657c: mov r11d, r14d
    r11 = t174;

    // 0x18176657f: shl r14, 0x23
    r14 = t175;

    // 0x181766583: or r14, rcx
    r14 = t176;

    // 0x181766590: mov rdi, r14
    rdi = v20712;

    // 0x181766593: xor rdi, rax
    rdi = t177;

    // 0x181766596: imul rdi, rax
    rdi = t178;

    // 0x18176659a: mov rcx, rdi
    rcx = v20730;

    // 0x18176659d: shr rcx, 0x3c
    rcx = t179;

    // 0x1817665a1: mov r15, rdi
    r15 = v20730;

    // 0x1817665a4: shr r15, 0x20
    r15 = t180;

    // 0x1817665a8: shr r15, cl
    r15 = t181;

    // 0x1817665b5: mov r8, r14
    r8 = v20712;

    // 0x1817665b8: xor r8, rax
    r8 = t182;

    // 0x1817665bb: imul r8, rax
    r8 = t183;

    // 0x1817665bf: mov rcx, r8
    rcx = v20770;

    // 0x1817665c2: shr rcx, 0x3c
    rcx = t184;

    // 0x1817665c6: mov r12, r8
    r12 = v20770;

    // 0x1817665c9: shr r12, 0x20
    r12 = t185;

    // 0x1817665cd: shr r12, cl
    r12 = t186;

    // 0x1817665da: mov r10, r14
    r10 = v20712;

    // 0x1817665dd: xor r10, r9
    r10 = t187;

    // 0x1817665e0: imul r10, r9
    r10 = t188;

    // 0x1817665e4: mov rcx, r10
    rcx = v20810;

    // 0x1817665e7: shr rcx, 0x3c
    rcx = t189;

    // 0x1817665eb: mov rbx, r10
    rbx = v20810;

    // 0x1817665ee: shr rbx, 0x20
    rbx = t190;

    // 0x1817665f2: shr rbx, cl
    rbx = t191;

    // 0x1817665ff: xor r14, r13
    r14 = t192;

    // 0x181766602: imul r14, r13
    r14 = t193;

    // 0x181766606: mov rcx, r14
    rcx = v20848;

    // 0x181766609: shr rcx, 0x3c
    rcx = t194;

    // 0x18176660d: mov rax, r14
    rax = v20848;

    // 0x181766610: shr rax, 0x20
    rax = t195;

    // 0x181766614: shr rax, cl
    rax = t196;

    // 0x181766617: shr r11d, 0x1c
    r11 = t197;

    // 0x18176661b: and r11d, 1
    r11 = t198;

    // 0x18176661f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3189;

    // 0x181766623: shr rsi, 0x3f
    rsi = t199;

    // 0x181766627: mov rcx, qword ptr [rbp - 0x168]
    rcx = v20634;

    // 0x181766636: xor sil, dl
    rsi = v20895;

    // 0x18176663b: xor cl, r11b
    rcx = t200;

    // 0x18176663e: and cl, sil
    rcx = t201;

    // 0x181766641: xor cl, r11b
    rcx = t202;

    // 0x181766644: xor r15, rdi
    r15 = t203;

    // 0x181766651: imul r15, rdi
    r15 = t204;

    // 0x181766655: xor r12, r8
    r12 = t205;

    // 0x181766662: imul r12, rdi
    r12 = t206;

    // 0x181766666: xor r15, r12
    r15 = t207;

    // 0x181766673: xor rdi, r15
    rdi = t208;

    // 0x181766676: xor rbx, r10
    rbx = t209;

    // 0x181766679: imul rbx, r9
    rbx = t210;

    // 0x18176667d: xor rbx, r12
    rbx = t211;

    // 0x18176668a: xor r8, rbx
    r8 = t212;

    // 0x18176668d: or r8, rdi
    r8 = t213;

    // 0x181766690: xor rax, r14
    rax = t214;

    // 0x181766693: imul rax, r13
    rax = t215;

    // 0x181766697: xor rax, r12
    rax = t216;

    // 0x1817666a4: xor rdi, rax
    rdi = t217;

    // 0x1817666a7: or rdi, r8
    rdi = t218;

    // 0x1817666aa: not cl
    rcx = t219;

    // 0x1817666ac: setne al
    rax = t220;

    // 0x1817666af: and al, cl
    rax = t221;

    // 0x1817666b1: xor dl, al
    rdx = t222;

    // 0x1817666b3: and dl, sil
    rdx = t223;

    // 0x1817666b6: xor dl, al
    rdx = t224;

    // 0x1817666b8: mov rax, qword ptr [rbp - 0x128]
    rax = v2822;

    // 0x1817666bf: mov r10, qword ptr [rbp - 0x268]
    r10 = v2925;

    // 0x1817666de: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v19688;

    // 0x1817666e5: mov rsi, r9
    rsi = v21118;

    // 0x1817666e8: xor rsi, rax
    rsi = v21116;

    // 0x1817666ef: mov rcx, rsi
    rcx = v21129;

    // 0x1817666f6: mov r14, rsi
    r14 = v21129;

    // 0x18176670a: mov r8, r9
    r8 = v21118;

    // 0x18176670d: mov rbx, r9
    rbx = v21118;

    // 0x181766710: xor r8, rdi
    r8 = v21158;

    // 0x181766717: mov rcx, r8
    rcx = v21171;

    // 0x18176671e: mov r9, r8
    r9 = v21171;

    // 0x181766736: mov rax, qword ptr [rbp - 0x70]
    rax = v19366;

    // 0x181766740: movzx ecx, dl
    rcx = t225;

    // 0x18176674f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20528;

    // 0x18176675b: mov rax, qword ptr [rbp - 0x18]
    rax = v20472;

    // 0x18176675f: sub rax, qword ptr [rbp - 0x30]
    rax = v21277;

    // 0x181766763: sub rax, rcx
    rax = v21279;

    // 0x181766774: add rcx, rax
    rcx = t226;

    // 0x1817667a5: mov rdx, rbx
    rdx = v21162;

    // 0x1817667b0: xor rdx, rax
    rdx = v21368;

    // 0x1817667b7: mov rcx, rdx
    rcx = v21385;

    // 0x1817667be: mov rsi, rdx
    rsi = v21385;

    // 0x1817667f0: mov r8, rdx
    r8 = v21469;

    // 0x181766804: mov rdx, rbx
    rdx = v21162;

    // 0x181766807: xor rdx, rax
    rdx = v21484;

    // 0x18176680e: mov rcx, rdx
    rcx = v21495;

    // 0x181766815: mov rsi, rdx
    rsi = v21495;

    // 0x181766866: mov rdx, rbx
    rdx = v21162;

    // 0x181766869: xor rdx, rax
    rdx = v21608;

    // 0x181766870: mov rcx, rdx
    rcx = v21619;

    // 0x181766877: mov rsi, rdx
    rsi = v21619;

    // 0x18176688b: mov rbx, qword ptr [rbp - 0x320]
    rbx = v2818;

    // 0x181766892: mov r9, rbx
    r9 = v21650;

    // 0x181766895: xor r9, r8
    r9 = t227;

    // 0x181766898: imul r9, r8
    r9 = t228;

    // 0x18176689c: mov rcx, r9
    rcx = v21661;

    // 0x18176689f: shr rcx, 0x3c
    rcx = t229;

    // 0x1817668a3: mov rdi, r9
    rdi = v21661;

    // 0x1817668a6: shr rdi, 0x20
    rdi = t230;

    // 0x1817668aa: shr rdi, cl
    rdi = t231;

    // 0x1817668b7: mov r11, rbx
    r11 = v21650;

    // 0x1817668ba: xor r11, r10
    r11 = t232;

    // 0x1817668bd: imul r11, r10
    r11 = t233;

    // 0x1817668c1: mov rcx, r11
    rcx = v21701;

    // 0x1817668c4: shr rcx, 0x3c
    rcx = t234;

    // 0x1817668c8: mov r12, r11
    r12 = v21701;

    // 0x1817668cb: shr r12, 0x20
    r12 = t235;

    // 0x1817668cf: shr r12, cl
    r12 = t236;

    // 0x1817668dc: mov r14, qword ptr [rbp - 0x18]
    r14 = v21287;

    // 0x1817668e0: add rsi, r14
    rsi = t237;

    // 0x1817668e3: sub rsi, qword ptr [rbp - 0x20]
    rsi = v21750;

    // 0x1817668f1: add rax, rsi
    rax = t238;

    // 0x1817668f4: xor rdi, r9
    rdi = t239;

    // 0x1817668f7: imul rdi, r8
    rdi = t240;

    // 0x1817668fb: xor r12, r11
    r12 = t241;

    // 0x1817668fe: imul r12, r10
    r12 = t242;

    // 0x181766914: xor rdi, r12
    rdi = t243;

    // 0x18176692e: mov rdx, rbx
    rdx = v21650;

    // 0x181766931: sete dil
    rdi = t244;

    // 0x181766939: xor rdx, rax
    rdx = t245;

    // 0x18176693c: imul rdx, rax
    rdx = t246;

    // 0x181766940: mov rcx, rdx
    rcx = v21865;

    // 0x181766943: shr rcx, 0x3c
    rcx = t247;

    // 0x181766947: mov rsi, rdx
    rsi = v21865;

    // 0x18176694a: shr rsi, 0x20
    rsi = t248;

    // 0x18176694e: shr rsi, cl
    rsi = t249;

    // 0x181766951: xor rsi, rdx
    rsi = t250;

    // 0x181766954: imul rsi, rax
    rsi = t251;

    // 0x181766958: xor rsi, r12
    rsi = t252;

    // 0x181766972: mov rdx, rbx
    rdx = v21650;

    // 0x181766975: mov r13, rbx
    r13 = v21650;

    // 0x181766978: sete bl
    rbx = t253;

    // 0x18176697e: xor rdx, rax
    rdx = t254;

    // 0x181766981: imul rdx, rax
    rdx = t255;

    // 0x181766985: mov rcx, rdx
    rcx = v21941;

    // 0x181766988: shr rcx, 0x3c
    rcx = t256;

    // 0x18176698c: mov rsi, rdx
    rsi = v21941;

    // 0x18176698f: shr rsi, 0x20
    rsi = t257;

    // 0x181766993: shr rsi, cl
    rsi = t258;

    // 0x181766996: xor rsi, rdx
    rsi = t259;

    // 0x181766999: imul rsi, rax
    rsi = t260;

    // 0x18176699d: xor rsi, r12
    rsi = t261;

    // 0x1817669ad: sete cl
    rcx = t262;

    // 0x1817669b3: mov eax, ebx
    rax = t263;

    // 0x1817669b5: and al, dil
    rax = t264;

    // 0x1817669b8: and al, cl
    rax = t265;

    // 0x1817669ba: movzx eax, al
    rax = t266;

    // 0x1817669cb: xor r13, r8
    r13 = t267;

    // 0x1817669ce: imul r13, r8
    r13 = t268;

    // 0x1817669d2: mov rcx, r13
    rcx = v22045;

    // 0x1817669d5: shr rcx, 0x3c
    rcx = t269;

    // 0x1817669d9: mov r11, r13
    r11 = v22045;

    // 0x1817669dc: shr r11, 0x20
    r11 = t270;

    // 0x1817669e0: shr r11, cl
    r11 = t271;

    // 0x1817669e3: mov rax, qword ptr [rbp - 0xd8]
    rax = v19478;

    // 0x181766a04: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3189;

    // 0x181766a08: mov r15, rbx
    r15 = v22098;

    // 0x181766a0b: xor r15, rax
    r15 = t272;

    // 0x181766a0e: imul r15, rax
    r15 = t273;

    // 0x181766a12: mov rcx, r15
    rcx = v22109;

    // 0x181766a15: shr rcx, 0x3c
    rcx = t274;

    // 0x181766a19: mov rax, r15
    rax = v22109;

    // 0x181766a1c: shr rax, 0x20
    rax = t275;

    // 0x181766a20: shr rax, cl
    rax = t276;

    // 0x181766a34: mov r10, rbx
    r10 = v22098;

    // 0x181766a37: xor r10, rax
    r10 = t277;

    // 0x181766a3a: imul r10, rax
    r10 = t278;

    // 0x181766a3e: mov rcx, r10
    rcx = v22160;

    // 0x181766a41: shr rcx, 0x3c
    rcx = t279;

    // 0x181766a45: mov rdi, r10
    rdi = v22160;

    // 0x181766a48: shr rdi, 0x20
    rdi = t280;

    // 0x181766a4c: shr rdi, cl
    rdi = t281;

    // 0x181766a59: mov r9, rbx
    r9 = v22098;

    // 0x181766a5c: xor r9, rax
    r9 = t282;

    // 0x181766a5f: imul r9, rax
    r9 = t283;

    // 0x181766a63: mov rcx, r9
    rcx = v22200;

    // 0x181766a66: shr rcx, 0x3c
    rcx = t284;

    // 0x181766a6a: mov rdx, r9
    rdx = v22200;

    // 0x181766a6d: shr rdx, 0x20
    rdx = t285;

    // 0x181766a71: shr rdx, cl
    rdx = t286;

    // 0x181766a7e: mov rsi, rbx
    rsi = v22098;

    // 0x181766a81: xor rsi, rax
    rsi = t287;

    // 0x181766a84: imul rsi, rax
    rsi = t288;

    // 0x181766a88: mov rcx, rsi
    rcx = v22240;

    // 0x181766a8b: shr rcx, 0x3c
    rcx = t289;

    // 0x181766a8f: mov rax, rsi
    rax = v22240;

    // 0x181766a92: shr rax, 0x20
    rax = t290;

    // 0x181766a96: shr rax, cl
    rax = t291;

    // 0x181766a99: xor r11, r13
    r11 = t292;

    // 0x181766a9c: imul r11, r8
    r11 = t293;

    // 0x181766aa0: xor r11, r12
    r11 = t294;

    // 0x181766aaa: lea rcx, [r14 + r11]
    rcx = t295;

    // 0x181766aae: mov r11, qword ptr [rbp - 0x20]
    r11 = v21316;

    // 0x181766ab2: sub rcx, r11
    rcx = v22298;

    // 0x181766ab5: mov r8, qword ptr [rbp - 0x48]
    r8 = v21816;

    // 0x181766ab9: sub rcx, r8
    rcx = v22302;

    // 0x181766ac6: add r12, rcx
    r12 = t296;

    // 0x181766ac9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v22023;

    // 0x181766ad7: imul r12, rcx
    r12 = 0x0;

    // 0x181766adb: add r8, r11
    r8 = v22300;

    // 0x181766ae5: mov rcx, r14
    rcx = v21748;

    // 0x181766ae8: sub rcx, r8
    rcx = v22373;

    // 0x181766aeb: sub rcx, r12
    rcx = v22375;

    // 0x181766af8: add r14, rcx
    r14 = t297;

    // 0x181766afb: mov r8, qword ptr [rbp - 0xf8]
    r8 = v22131;

    // 0x181766b02: xor r8, r15
    r8 = t298;

    // 0x181766b0f: imul r8, rcx
    r8 = t299;

    // 0x181766b13: xor rdi, r10
    rdi = t300;

    // 0x181766b20: imul rdi, rcx
    rdi = t301;

    // 0x181766b24: xor rdi, r8
    rdi = t302;

    // 0x181766b31: xor rcx, rdi
    rcx = t303;

    // 0x181766b34: xor rdx, r9
    rdx = t304;

    // 0x181766b41: imul rdx, rdi
    rdx = t305;

    // 0x181766b45: xor rdx, r8
    rdx = t306;

    // 0x181766b48: mov r10, r8
    r10 = v22412;

    // 0x181766b55: xor rdi, rdx
    rdi = t307;

    // 0x181766b58: or rdi, rcx
    rdi = t308;

    // 0x181766b5b: xor rax, rsi
    rax = t309;

    // 0x181766b68: imul rax, rcx
    rax = t310;

    // 0x181766b6c: xor rax, r8
    rax = t311;

    // 0x181766b79: xor rcx, rax
    rcx = t312;

    // 0x181766b7c: imul r14, qword ptr [rbp - 0x1f0]
    r14 = 0x0;

    // 0x181766b86: or rcx, rdi
    rcx = t313;

    // 0x181766b89: sete al
    rax = t314;

    // 0x181766b9d: xor rbx, rax
    rbx = t315;

    // 0x181766ba0: imul rbx, rax
    rbx = t316;

    // 0x181766ba4: mov rcx, rbx
    rcx = v22552;

    // 0x181766ba7: shr rcx, 0x3c
    rcx = t317;

    // 0x181766bab: mov rax, rbx
    rax = v22552;

    // 0x181766bae: mov r9, rbx
    r9 = v22552;

    // 0x181766bb1: shr rax, 0x20
    rax = t318;

    // 0x181766bb5: shr rax, cl
    rax = t319;

    // 0x181766bb8: mov cl, byte ptr [rbp - 0x100]
    rcx = t320;

    // 0x181766bbe: and cl, byte ptr [rbp - 0xb0]
    rcx = t321;

    // 0x181766bc4: and cl, byte ptr [rbp - 0x98]
    rcx = t322;

    // 0x181766bca: mov r11d, dword ptr [rbp - 0x58]
    r11 = t323;

    // 0x181766bce: and r11b, byte ptr [rbp - 1]
    r11 = t324;

    // 0x181766bd2: movzx r13d, cl
    r13 = t325;

    // 0x181766be0: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3471;

    // 0x181766be7: mov rsi, rbx
    rsi = v22615;

    // 0x181766bea: xor rsi, rdx
    rsi = t326;

    // 0x181766bed: imul rsi, rdx
    rsi = t327;

    // 0x181766bf1: mov rcx, rsi
    rcx = v22626;

    // 0x181766bf4: shr rcx, 0x3c
    rcx = t328;

    // 0x181766bf8: mov rdi, rsi
    rdi = v22626;

    // 0x181766bfb: shr rdi, 0x20
    rdi = t329;

    // 0x181766bff: shr rdi, cl
    rdi = t330;

    // 0x181766c0c: xor rbx, r15
    rbx = t331;

    // 0x181766c0f: imul rbx, r15
    rbx = t332;

    // 0x181766c13: mov rcx, rbx
    rcx = v22664;

    // 0x181766c16: shr rcx, 0x3c
    rcx = t333;

    // 0x181766c1a: mov r8, rbx
    r8 = v22664;

    // 0x181766c1d: shr r8, 0x20
    r8 = t334;

    // 0x181766c21: shr r8, cl
    r8 = t335;

    // 0x181766c24: xor rax, r9
    rax = t336;

    // 0x181766c31: imul rax, rcx
    rax = t337;

    // 0x181766c35: xor rax, r10
    rax = t338;

    // 0x181766c38: add rax, qword ptr [rbp - 0x18]
    rax = t339;

    // 0x181766c3c: sub rax, qword ptr [rbp - 0x20]
    rax = v22713;

    // 0x181766c40: sub rax, qword ptr [rbp - 0x48]
    rax = v22721;

    // 0x181766c44: sub rax, r12
    rax = v22729;

    // 0x181766c47: sub rax, r14
    rax = v22737;

    // 0x181766c54: add rcx, rax
    rcx = t340;

    // 0x181766c57: mov rax, qword ptr [rbp - 0x350]
    rax = v3150;

    // 0x181766c5e: mov r9, qword ptr [rbp - 0x178]
    r9 = v20028;

    // 0x181766c65: add rax, r9
    rax = t341;

    // 0x181766c68: mov r9, qword ptr [rbp - 0x190]
    r9 = v20132;

    // 0x181766c6f: add r9, rax
    r9 = v22767;

    // 0x181766c72: add r9, qword ptr [rbp - 0x30]
    r9 = v22777;

    // 0x181766c76: add r9, qword ptr [rbp - 0x10]
    r9 = v22785;

    // 0x181766c7a: add r9, qword ptr [rbp - 0x270]
    r9 = v22793;

    // 0x181766c81: add r9, r12
    r9 = v22801;

    // 0x181766c84: add r9, r14
    r9 = v22809;

    // 0x181766c87: mov rax, qword ptr [rbp - 0xf8]
    rax = v22530;

    // 0x181766ca9: add r9, rax
    r9 = t342;

    // 0x181766cac: add r9, rcx
    r9 = v22851;

    // 0x181766cb6: movzx eax, r11b
    rax = t343;

    // 0x181766cba: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v19247;

    // 0x181766cc1: and ecx, eax
    rcx = t344;

    // 0x181766cca: xor esi, edi
    rsi = t345;

    // 0x181766ccc: imul edx, esi
    rdx = t346;

    // 0x181766ccf: xor ebx, r8d
    rbx = t347;

    // 0x181766cd2: imul r15d, ebx
    r15 = t348;

    // 0x181766cd6: xor r15d, edx
    r15 = t349;

    // 0x181766ce0: or r13d, ecx
    r13 = t350;

    // 0x181766cf1: mov eax, r15d
    rax = t349;

    // 0x181766cf4: xor al, 0x5f
    rax = t351;

    // 0x181766cfa: mov r13d, r15d
    r13 = t349;

    // 0x181766cfd: xor r13d, 0x6ac
    r13 = t352;

    // 0x181766d09: sub eax, r13d
    rax = t353;

    // 0x181766d10: mov ecx, eax
    rcx = t353;

    // 0x181766d12: mov edi, 0xffff
    rdi = 0xffff;

    // 0x181766d17: and ecx, edi
    rcx = t354;

    // 0x181766d19: shr ecx, 0xe
    rcx = t355;

    // 0x181766d1c: mov r8d, ecx
    r8 = t355;

    // 0x181766d22: mov ecx, eax
    rcx = t353;

    // 0x181766d24: shr ecx, 7
    rcx = t356;

    // 0x181766d27: mov edx, ecx
    rdx = t356;

    // 0x181766d2d: and dl, 0x7f
    rdx = t357;

    // 0x181766d33: mov edx, eax
    rdx = t353;

    // 0x181766d35: and dl, 0x7f
    rdx = t358;

    // 0x181766d41: add bl, al
    rbx = t359;

    // 0x181766d43: mov eax, ebx
    rax = t360;

    // 0x181766d45: and al, 0x7f
    rax = t361;

    // 0x181766d4a: seta al
    rax = t362;

    // 0x181766d4d: add ecx, eax
    rcx = t363;

    // 0x181766d55: add sil, cl
    rsi = t364;

    // 0x181766d58: mov edx, esi
    rdx = t365;

    // 0x1803fc727: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xc7;
    *(uint64_t*)0x7fff001fee38 = 0x1803fc72c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee7f = t373;
    *(uint8_t*)0x7fff001fee7e = t374;
    *(uint8_t*)0x7fff001fee7d = t375;
    *(uint8_t*)0x7fff001fee7c = t376;
    *(uint8_t*)0x7fff001fee7b = t377;
    *(uint8_t*)0x7fff001fee7a = t378;
    *(uint8_t*)0x7fff001fee79 = t379;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001feebf = t387;
    *(uint8_t*)0x7fff001feebe = t388;
    *(uint8_t*)0x7fff001feebd = t389;
    *(uint8_t*)0x7fff001feebc = t390;
    *(uint8_t*)0x7fff001feebb = t391;
    *(uint8_t*)0x7fff001feeba = t392;
    *(uint8_t*)0x7fff001feeb9 = t393;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t394;
    *(uint8_t*)0x7fff001feec6 = t395;
    *(uint8_t*)0x7fff001feec5 = t396;
    *(uint8_t*)0x7fff001feec4 = t397;
    *(uint8_t*)0x7fff001feec3 = t398;
    *(uint8_t*)0x7fff001feec2 = t399;
    *(uint8_t*)0x7fff001feec1 = t400;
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
    *(uint8_t*)0x7fff001feee7 = t401;
    *(uint8_t*)0x7fff001feee6 = t402;
    *(uint8_t*)0x7fff001feee5 = t403;
    *(uint8_t*)0x7fff001feee4 = t404;
    *(uint8_t*)0x7fff001feee3 = t405;
    *(uint8_t*)0x7fff001feee2 = t406;
    *(uint8_t*)0x7fff001feee1 = t407;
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
    *(uint8_t*)0x7fff001feeff = t408;
    *(uint8_t*)0x7fff001feefe = t409;
    *(uint8_t*)0x7fff001feefd = t410;
    *(uint8_t*)0x7fff001feefc = t411;
    *(uint8_t*)0x7fff001feefb = t412;
    *(uint8_t*)0x7fff001feefa = t413;
    *(uint8_t*)0x7fff001feef9 = t414;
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
    *(uint8_t*)0x7fff001fef0f = t415;
    *(uint8_t*)0x7fff001fef0e = t416;
    *(uint8_t*)0x7fff001fef0d = t417;
    *(uint8_t*)0x7fff001fef0c = t418;
    *(uint8_t*)0x7fff001fef0b = t419;
    *(uint8_t*)0x7fff001fef0a = t420;
    *(uint8_t*)0x7fff001fef09 = t421;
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
    *(uint8_t*)0x7fff001fef37 = t422;
    *(uint8_t*)0x7fff001fef36 = t423;
    *(uint8_t*)0x7fff001fef35 = t424;
    *(uint8_t*)0x7fff001fef34 = t425;
    *(uint8_t*)0x7fff001fef33 = t426;
    *(uint8_t*)0x7fff001fef32 = t427;
    *(uint8_t*)0x7fff001fef31 = t428;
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
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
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
    *(uint8_t*)0x7fff001fef7f = t436;
    *(uint8_t*)0x7fff001fef7e = t437;
    *(uint8_t*)0x7fff001fef7d = t438;
    *(uint8_t*)0x7fff001fef7c = t439;
    *(uint8_t*)0x7fff001fef7b = t440;
    *(uint8_t*)0x7fff001fef7a = t441;
    *(uint8_t*)0x7fff001fef79 = t442;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t443;
    *(uint8_t*)0x7fff001fefbe = t444;
    *(uint8_t*)0x7fff001fefbd = t445;
    *(uint8_t*)0x7fff001fefbc = t446;
    *(uint8_t*)0x7fff001fefbb = t447;
    *(uint8_t*)0x7fff001fefba = t448;
    *(uint8_t*)0x7fff001fefb9 = t449;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803fc736: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815037a8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf;
    *(uint8_t*)0x7fff001fee46 = 0x16;
    *(uint8_t*)0x7fff001fee45 = 0x3d;
    *(uint8_t*)0x7fff001fee44 = 0xa1;
    *(uint8_t*)0x7fff001fee43 = 0xd5;
    *(uint8_t*)0x7fff001fee42 = 0x67;
    *(uint8_t*)0x7fff001fee41 = 0xa8;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815037b6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb5;
    *(uint8_t*)0x7fff001fefde = 0xab;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0xb3;
    *(uint8_t*)0x7fff001fefda = 0x87;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815037c8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6;
    *(uint8_t*)0x7fff001fefe6 = 0xac;
    *(uint8_t*)0x7fff001fefe5 = 0x30;
    *(uint8_t*)0x7fff001fefe4 = 0xe4;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x13;
    *(uint8_t*)0x7fff001fefe1 = 0x20;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1815037dd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x55;
    *(uint8_t*)0x7fff001fefee = 0x72;
    *(uint8_t*)0x7fff001fefed = 0x31;
    *(uint8_t*)0x7fff001fefec = 0x3f;
    *(uint8_t*)0x7fff001fefeb = 0x7e;
    *(uint8_t*)0x7fff001fefea = 0xb;
    *(uint8_t*)0x7fff001fefe9 = 0x51;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x18176328c: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1817632de: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v2848;

    // 0x1817632e8: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v2820;

    // 0x1817632fc: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xbbd2baf6ad41f715;

    // 0x181763303: mov qword ptr [rbp - 0x3f0], r8
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v2895;

    // 0x181763317: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xbbd2baf6ad41f716;

    // 0x18176331e: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2925;

    // 0x181763332: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfc0da87f5aad4e90;

    // 0x181763339: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2955;

    // 0x18176334c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfc0da87f5aad4e8f;

    // 0x181763352: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x55;
    *(uint8_t*)0x7fff001fed0e = 0x72;
    *(uint8_t*)0x7fff001fed0d = 0x31;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0x7e;
    *(uint8_t*)0x7fff001fed0a = 0xb;
    *(uint8_t*)0x7fff001fed09 = 0x51;
    *(uint64_t*)0x7fff001fed08 = v2822;

    // 0x18176335c: mov dword ptr [rbp - 0x300], ebx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x1;
    *(uint32_t*)0x7fff001feb30 = 0x1;

    // 0x181763374: mov qword ptr [rbp - 0x3e0], rdi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3011;

    // 0x1817633bb: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3099;

    // 0x1817633c5: mov qword ptr [rbp - 0x340], r12
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x7f;
    *(uint8_t*)0x7fff001feaf4 = 0xff;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x1f;
    *(uint8_t*)0x7fff001feaf1 = 0xee;
    *(uint64_t*)0x7fff001feaf0 = v2673;

    // 0x1817633d1: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3137;

    // 0x1817633dc: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0xf;
    *(uint8_t*)0x7fff001feae6 = 0x16;
    *(uint8_t*)0x7fff001feae5 = 0x3d;
    *(uint8_t*)0x7fff001feae4 = 0xa1;
    *(uint8_t*)0x7fff001feae3 = 0xd5;
    *(uint8_t*)0x7fff001feae2 = 0x67;
    *(uint8_t*)0x7fff001feae1 = 0xa8;
    *(uint64_t*)0x7fff001feae0 = v3150;

    // 0x1817633e8: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v3163;

    // 0x1817633f4: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint8_t*)0x7fff001feaeb = 0x7f;
    *(uint8_t*)0x7fff001feaea = 0xff;
    *(uint8_t*)0x7fff001feae9 = 0xb6;
    *(uint64_t*)0x7fff001feae8 = v3176;

    // 0x181763400: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t450;
    *(uint8_t*)0x7fff001fedce = t451;
    *(uint8_t*)0x7fff001fedcd = t452;
    *(uint8_t*)0x7fff001fedcc = t453;
    *(uint8_t*)0x7fff001fedcb = t454;
    *(uint8_t*)0x7fff001fedca = t455;
    *(uint8_t*)0x7fff001fedc9 = t456;
    *(uint64_t*)0x7fff001fedc8 = v3189;

    // 0x181763414: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t457;
    *(uint8_t*)0x7fff001feb2e = t458;
    *(uint8_t*)0x7fff001feb2d = t459;
    *(uint8_t*)0x7fff001feb2c = t460;
    *(uint8_t*)0x7fff001feb2b = t461;
    *(uint8_t*)0x7fff001feb2a = t462;
    *(uint8_t*)0x7fff001feb29 = t463;
    *(uint64_t*)0x7fff001feb28 = v3204;

    // 0x181763423: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = t464;
    *(uint8_t*)0x7fff001fea7e = t465;
    *(uint8_t*)0x7fff001fea7d = t466;
    *(uint8_t*)0x7fff001fea7c = t467;
    *(uint8_t*)0x7fff001fea7b = t468;
    *(uint8_t*)0x7fff001fea7a = t469;
    *(uint8_t*)0x7fff001fea79 = t470;
    *(uint64_t*)0x7fff001fea78 = v3217;

    // 0x181763432: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3230;

    // 0x181763441: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3243;

    // 0x181763450: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3256;

    // 0x181763464: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0xb5;
    *(uint8_t*)0x7fff001fea5e = 0xab;
    *(uint8_t*)0x7fff001fea5d = 0x58;
    *(uint8_t*)0x7fff001fea5c = 0xba;
    *(uint8_t*)0x7fff001fea5b = 0xb3;
    *(uint8_t*)0x7fff001fea5a = 0x87;
    *(uint8_t*)0x7fff001fea59 = 0xc2;
    *(uint64_t*)0x7fff001fea58 = v3271;

    // 0x181763473: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x4e;
    *(uint8_t*)0x7fff001fea62 = 0x13;
    *(uint8_t*)0x7fff001fea61 = 0x20;
    *(uint64_t*)0x7fff001fea60 = v3284;

    // 0x181763493: mov qword ptr [rbp - 0x320], r10
    *(uint8_t*)0x7fff001feb17 = t471;
    *(uint8_t*)0x7fff001feb16 = t472;
    *(uint8_t*)0x7fff001feb15 = t473;
    *(uint8_t*)0x7fff001feb14 = t474;
    *(uint8_t*)0x7fff001feb13 = t475;
    *(uint8_t*)0x7fff001feb12 = t476;
    *(uint8_t*)0x7fff001feb11 = t477;
    *(uint64_t*)0x7fff001feb10 = v2818;

    // 0x1817634ae: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x7f;
    *(uint8_t*)0x7fff001fea74 = 0xff;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x1f;
    *(uint8_t*)0x7fff001fea71 = 0xf0;
    *(uint64_t*)0x7fff001fea70 = v3202;

    // 0x1817634d8: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v3365;

    // 0x181763508: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3422;

    // 0x18176351f: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0xe8;
    *(uint8_t*)0x7fff001fea6e = 0xdf;
    *(uint8_t*)0x7fff001fea6d = 0xb4;
    *(uint8_t*)0x7fff001fea6c = 0xc9;
    *(uint8_t*)0x7fff001fea6b = 0x80;
    *(uint8_t*)0x7fff001fea6a = 0x1b;
    *(uint8_t*)0x7fff001fea69 = 0xb0;
    *(uint64_t*)0x7fff001fea68 = v3447;

    // 0x181763537: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t478;
    *(uint8_t*)0x7fff001fed76 = t479;
    *(uint8_t*)0x7fff001fed75 = t480;
    *(uint8_t*)0x7fff001fed74 = t481;
    *(uint8_t*)0x7fff001fed73 = t482;
    *(uint8_t*)0x7fff001fed72 = t483;
    *(uint8_t*)0x7fff001fed71 = t484;
    *(uint64_t*)0x7fff001fed70 = v3471;

    // 0x181763542: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t485;
    *(uint8_t*)0x7fff001fec1e = t486;
    *(uint8_t*)0x7fff001fec1d = t487;
    *(uint8_t*)0x7fff001fec1c = t488;
    *(uint8_t*)0x7fff001fec1b = t489;
    *(uint8_t*)0x7fff001fec1a = t490;
    *(uint8_t*)0x7fff001fec19 = t491;
    *(uint64_t*)0x7fff001fec18 = v3486;

    // 0x181763556: mov qword ptr [rbp - 0x1e8], rdi
    *(uint64_t*)0x7fff001fec48 = v3503;

    // 0x181763564: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t492;
    *(uint8_t*)0x7fff001fec3e = t493;
    *(uint8_t*)0x7fff001fec3d = t494;
    *(uint8_t*)0x7fff001fec3c = t495;
    *(uint8_t*)0x7fff001fec3b = t496;
    *(uint8_t*)0x7fff001fec3a = t497;
    *(uint8_t*)0x7fff001fec39 = t498;
    *(uint64_t*)0x7fff001fec38 = v3524;

    // 0x181763575: mov dword ptr [rbp - 0x1e0], esi
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x181763592: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3583;

    // 0x181763599: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3405;

    // 0x1817635b3: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817635c1: cmp r11b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817635f0: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x181763609: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763613: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763621: cmp r15b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176362c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763653: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3918;

    // 0x181763664: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3409;

    // 0x181763698: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3579;

    // 0x1817636a1: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4043;

    // 0x1817636b4: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4072;

    // 0x1817636d0: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817636e5: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817636f0: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176370c: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763712: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18176372e: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18176373b: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763741: mov byte ptr [rbp - 0x21], r8b
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x18176374f: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763760: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181763766: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x18176376f: mov dword ptr [rbp - 0x2a0], edx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x181763784: mov dword ptr [rbp - 0x2a8], ecx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x1817638c9: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1817638e9: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1817638f1: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4897;

    // 0x181763917: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x18176392e: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v5002;

    // 0x18176394d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5049;

    // 0x181763968: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763971: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763990: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5158;

    // 0x1817639a5: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5194;

    // 0x1817639bf: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v5232;

    // 0x1817639c6: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817639cf: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817639dd: cmp r13b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817639e7: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817639f6: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5341;

    // 0x181763a00: mov dword ptr [rbp - 0x198], edi
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x181763a0e: mov byte ptr [rbp - 0xa8], cl
    *(uint8_t*)0x7fff001fed88 = 0x0;

    // 0x181763a31: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v5427;

    // 0x181763a59: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5478;

    // 0x181763a6b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5500;

    // 0x181763a86: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763a90: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5522;

    // 0x181763aa1: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763aac: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763acb: cmp r13b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763ade: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763ae9: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763afe: cmp r13b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x181763b08: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763b16: cmp cl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763b1c: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v5816;

    // 0x181763b2e: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x181763b45: mov dword ptr [rbp - 0x2fc], eax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x181763c51: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v6199;

    // 0x181763c7b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6217;

    // 0x181763c96: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x7e0b51d0;

    // 0x181763dbe: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6675;

    // 0x181763dd4: mov byte ptr [rbp - 0x86], r13b
    *(uint8_t*)0x7fff001fedaa = 0x0;

    // 0x181763e32: mov byte ptr [rbp - 0x150], al
    *(uint8_t*)0x7fff001fece0 = 0x0;

    // 0x181763e83: cmp dil, 1
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181763e8d: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x7f;

    // 0x181763e9c: cmp r8b, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763ec9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6998;

    // 0x181763ed4: mov byte ptr [rbp - 0x89], al
    *(uint8_t*)0x7fff001feda7 = 0x79;

    // 0x181763f41: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v7252;

    // 0x181763f5b: mov dword ptr [rbp - 0x234], esi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x181763f6a: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v7308;

    // 0x181763f89: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7351;

    // 0x181763fa1: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763fac: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181763fd2: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7455;

    // 0x181763fef: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7495;

    // 0x181764000: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176400a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176401c: mov qword ptr [rbp - 0x3a0], r14
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v7572;

    // 0x181764023: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176402e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764041: mov qword ptr [rbp - 0x1d0], r8
    *(uint64_t*)0x7fff001fec60 = v7647;

    // 0x18176404b: mov qword ptr [rbp - 0x1d8], r12
    *(uint64_t*)0x7fff001fec58 = v7666;

    // 0x181764058: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7687;

    // 0x18176406e: mov qword ptr [rbp - 0x2c0], rdi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v7724;

    // 0x181764089: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7766;

    // 0x1817640b2: mov qword ptr [rbp - 0x240], r8
    *(uint64_t*)0x7fff001febf0 = v7822;

    // 0x1817640d7: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817640ec: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817640f7: test r10b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764115: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176411b: mov byte ptr [rbp - 0x87], r9b
    *(uint8_t*)0x7fff001feda9 = 0x0;

    // 0x181764130: mov byte ptr [rbp - 0x88], r11b
    *(uint8_t*)0x7fff001feda8 = 0x0;

    // 0x181764137: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764144: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176415e: cmp r15b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x181764171: cmp bl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764177: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176417f: mov qword ptr [rbp - 0x330], r8
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v8122;

    // 0x18176418f: mov dword ptr [rbp - 0x2f0], ecx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1817641a9: mov dword ptr [rbp - 0x2f4], ecx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x1817642cf: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8512;

    // 0x181764308: mov byte ptr [rbp - 0x34], cl
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x18176430e: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v8660;

    // 0x181764318: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8679;

    // 0x181764359: mov dword ptr [rbp - 0x2b0], ebx
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x181764369: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8798;

    // 0x181764389: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v8845;

    // 0x1817643aa: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v8892;

    // 0x1817643bf: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817643ca: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817643e7: mov qword ptr [rbp - 0x310], r13
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v8990;

    // 0x1817643fd: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v9024;

    // 0x181764412: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176441b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764429: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764434: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764444: mov qword ptr [rbp - 0x2b8], r9
    *(uint64_t*)0x7fff001feb78 = v9157;

    // 0x181764451: mov qword ptr [rbp - 0x250], rcx
    *(uint64_t*)0x7fff001febe0 = v9184;

    // 0x18176445d: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18176446e: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v9233;

    // 0x1817644b0: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9314;

    // 0x1817644c8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9350;

    // 0x1817644d9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9370;

    // 0x1817644ef: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817644f2: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v9332;

    // 0x18176450a: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764515: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176453b: mov byte ptr [rbp - 0x85], r10b
    *(uint8_t*)0x7fff001fedab = 0x0;

    // 0x18176454a: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764559: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181764567: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176456a: mov byte ptr [rbp - 0x84], r9b
    *(uint8_t*)0x7fff001fedac = 0x0;

    // 0x18176457b: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176458c: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181764592: mov dword ptr [rbp - 0x2e8], edx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x18176459b: mov dword ptr [rbp - 0x2e4], esi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x1817645a5: mov dword ptr [rbp - 0x2ec], ecx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x181764709: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9960;

    // 0x181764723: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18176485a: mov byte ptr [rbp - 0x22], al
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x18176487d: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0xdc;
    *(uint8_t*)0x7fff001feb7e = 0x5d;
    *(uint8_t*)0x7fff001feb7d = 0xa6;
    *(uint8_t*)0x7fff001feb7c = 0x2c;
    *(uint8_t*)0x7fff001feb7b = 0x6e;
    *(uint8_t*)0x7fff001feb7a = 0xd5;
    *(uint8_t*)0x7fff001feb79 = 0x2e;
    *(uint64_t*)0x7fff001feb78 = v10542;

    // 0x1817648ee: cmp r9b, byte ptr [rbp - 6]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1817648fd: cmp dil, al
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181764917: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10765;

    // 0x18176491e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10756;

    // 0x18176492c: mov byte ptr [rbp - 0x83], al
    *(uint8_t*)0x7fff001fedad = 0x79;

    // 0x181764a2d: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11222;

    // 0x181764a42: mov dword ptr [rbp - 0xf8], esi
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181764a4a: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x181764a5b: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x181764a83: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764a91: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764acc: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764ad6: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764ae4: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764aef: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764b16: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11606;

    // 0x181764b65: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764b77: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764b82: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764b9f: cmp dl, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x181764ba6: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764bc1: cmp r10b, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764bc9: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764bd5: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764bdc: mov dword ptr [rbp - 0x2dc], r8d
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x181764bef: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764c04: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x181764c0e: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v11977;

    // 0x181764d64: mov dword ptr [rbp - 0x220], ebx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x181764da2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12478;

    // 0x181764dd8: mov dword ptr [rbp - 0x15c], ecx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x181764e08: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e12: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e31: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12695;

    // 0x181764e4d: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v12728;

    // 0x181764e5c: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e64: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e7c: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e88: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764e9b: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x181764eaa: mov qword ptr [rbp - 0x1b0], r13
    *(uint64_t*)0x7fff001fec80 = v12904;

    // 0x181764eda: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v12958;

    // 0x181764ef4: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f0c: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f16: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f35: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f46: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f4d: mov dword ptr [rbp - 0x2d8], r9d
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x181764f5d: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f74: cmp bl, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x181764f7d: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f8d: cmp dl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181764f99: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v13274;

    // 0x181764fb1: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x181765070: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v13540;

    // 0x1817650f8: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13558;

    // 0x181765142: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x181765256: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14125;

    // 0x18176530b: cmp dil, 1
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181765314: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x7f;

    // 0x181765321: cmp bl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765346: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14455;

    // 0x181765351: mov byte ptr [rbp - 0x15c], al
    *(uint8_t*)0x7fff001fecd4 = 0x79;

    // 0x1817653da: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v14706;

    // 0x1817653f6: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v14746;

    // 0x181765415: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v14781;

    // 0x181765419: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176542b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176544e: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18176549f: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817654b4: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817654bf: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817654d4: mov dword ptr [rbp - 0x2cc], r9d
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x1817654e0: mov byte ptr [rbp - 0x81], dl
    *(uint8_t*)0x7fff001fedaf = 0x0;

    // 0x1817654e6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817654f9: mov byte ptr [rbp - 0x82], cl
    *(uint8_t*)0x7fff001fedae = 0x0;

    // 0x1817654ff: cmp dl, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x18176550f: cmp dil, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765517: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765524: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765531: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765543: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x18176554d: mov dword ptr [rbp - 0x2d0], ecx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x181765693: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15465;

    // 0x1817656c0: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v15713;

    // 0x1817656ef: mov qword ptr [rbp - 0x290], rsi
    *(uint64_t*)0x7fff001feba0 = v15785;

    // 0x181765709: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v15819;

    // 0x181765710: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v15808;

    // 0x18176571e: cmp byte ptr [rbp - 0x138], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765739: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176574f: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x181765759: cmp byte ptr [rbp - 0x30], r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176576e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765778: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v15974;

    // 0x1817657a4: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16024;

    // 0x18176580f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176581a: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765834: mov qword ptr [rbp - 0x240], rbx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v16258;

    // 0x181765854: mov qword ptr [rbp - 0x180], r10
    *(uint64_t*)0x7fff001fecb0 = v16303;

    // 0x18176585b: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765864: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176586e: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176587a: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765888: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16404;

    // 0x181765895: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v16430;

    // 0x1817658e1: cmp r15b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817658f2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16522;

    // 0x181765903: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176590e: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765929: cmp dl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176593d: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765943: mov dword ptr [rbp - 0x2c8], edi
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x181765951: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176596d: cmp dl, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x181765977: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765985: cmp cl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x18176599e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16871;

    // 0x1817659b2: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v16912;

    // 0x1817659c7: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x181765c46: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17709;

    // 0x181765cd2: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x181765ce3: cmp sil, dil
    *(bytes<0>*)<sym> = 0x7e;

    // 0x181765d02: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17963;

    // 0x181765d95: cmp word ptr [rbp - 0x1e0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765e5e: cmp word ptr [rbp - 0x98], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765f2e: cmp word ptr [rbp - 0x178], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765f3c: test r15d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765f4c: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765f53: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181765ff5: mov dword ptr [rbp - 0x10], r14d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18176603c: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t499;
    *(uint8_t*)0x7fff001fec6e = t500;
    *(uint8_t*)0x7fff001fec6d = t501;
    *(uint8_t*)0x7fff001fec6c = t502;
    *(uint8_t*)0x7fff001fec6b = t503;
    *(uint8_t*)0x7fff001fec6a = t504;
    *(uint8_t*)0x7fff001fec69 = t505;
    *(uint64_t*)0x7fff001fec68 = v19127;

    // 0x181766054: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t506;
    *(uint8_t*)0x7fff001fee2f = t506;

    // 0x18176607a: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t507;
    *(uint8_t*)0x7fff001fee1e = t508;
    *(uint8_t*)0x7fff001fee1d = t509;
    *(uint8_t*)0x7fff001fee1c = t510;
    *(uint8_t*)0x7fff001fee1b = t511;
    *(uint8_t*)0x7fff001fee1a = t512;
    *(uint8_t*)0x7fff001fee19 = t513;
    *(uint64_t*)0x7fff001fee18 = v19102;

    // 0x18176608d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t514;
    *(uint8_t*)0x7fff001fec76 = t515;
    *(uint8_t*)0x7fff001fec75 = t516;
    *(uint8_t*)0x7fff001fec74 = t517;
    *(uint8_t*)0x7fff001fec73 = t518;
    *(uint8_t*)0x7fff001fec72 = t519;
    *(uint8_t*)0x7fff001fec71 = t520;
    *(uint64_t*)0x7fff001fec70 = v19229;

    // 0x18176609a: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v19247;

    // 0x1817660c6: mov ecx, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x1817660cc: movzx r9d, cl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1817660e7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t524;
    *(uint8_t*)0x7fff001fecfe = t525;
    *(uint8_t*)0x7fff001fecfd = t526;
    *(uint8_t*)0x7fff001fecfc = t527;
    *(uint8_t*)0x7fff001fecfb = t528;
    *(uint8_t*)0x7fff001fecfa = t529;
    *(uint8_t*)0x7fff001fecf9 = t530;
    *(uint64_t*)0x7fff001fecf8 = v19336;

    // 0x1817660f6: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t531;

    // 0x1817660f9: and r9d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x1817660fc: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t533;
    *(uint8_t*)0x7fff001fedc6 = t534;
    *(uint8_t*)0x7fff001fedc5 = t535;
    *(uint8_t*)0x7fff001fedc4 = t536;
    *(uint8_t*)0x7fff001fedc3 = t537;
    *(uint8_t*)0x7fff001fedc2 = t538;
    *(uint8_t*)0x7fff001fedc1 = t539;
    *(uint64_t*)0x7fff001fedc0 = v19366;

    // 0x18176615a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7f0b578bf2260c6a;

    // 0x181766160: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19478;

    // 0x181766213: mov dword ptr [rcx + r12], ebx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x181766231: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19688;

    // 0x18176625c: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t540;
    *(uint8_t*)0x7fff001fee26 = t541;
    *(uint8_t*)0x7fff001fee25 = t542;
    *(uint8_t*)0x7fff001fee24 = t543;
    *(uint8_t*)0x7fff001fee23 = t544;
    *(uint8_t*)0x7fff001fee22 = t545;
    *(uint8_t*)0x7fff001fee21 = t546;
    *(uint64_t*)0x7fff001fee20 = v19733;

    // 0x18176630f: cmp r8, rax
    *(bytes<0>*)<sym> = t547;

    // 0x181766360: and r12d, edi
    *(bytes<0>*)<sym> = t548;

    // 0x181766367: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = t549;
    *(uint8_t*)0x7fff001fecbe = t550;
    *(uint8_t*)0x7fff001fecbd = t551;
    *(uint8_t*)0x7fff001fecbc = t552;
    *(uint8_t*)0x7fff001fecbb = t553;
    *(uint8_t*)0x7fff001fecba = t554;
    *(uint8_t*)0x7fff001fecb9 = t555;
    *(uint64_t*)0x7fff001fecb8 = v20028;

    // 0x18176638f: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v20071;

    // 0x18176639f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t556;
    *(uint8_t*)0x7fff001fed06 = t557;
    *(uint8_t*)0x7fff001fed05 = t558;
    *(uint8_t*)0x7fff001fed04 = t559;
    *(uint8_t*)0x7fff001fed03 = t560;
    *(uint8_t*)0x7fff001fed02 = t561;
    *(uint8_t*)0x7fff001fed01 = t562;
    *(uint64_t*)0x7fff001fed00 = v20091;

    // 0x1817663c2: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v20132;

    // 0x1817663d9: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t563;
    *(uint8_t*)0x7fff001fec86 = t564;
    *(uint8_t*)0x7fff001fec85 = t565;
    *(uint8_t*)0x7fff001fec84 = t566;
    *(uint8_t*)0x7fff001fec83 = t567;
    *(uint8_t*)0x7fff001fec82 = t568;
    *(uint8_t*)0x7fff001fec81 = t569;
    *(uint64_t*)0x7fff001fec80 = v20158;

    // 0x181766427: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t570;
    *(uint8_t*)0x7fff001fec8e = t571;
    *(uint8_t*)0x7fff001fec8d = t572;
    *(uint8_t*)0x7fff001fec8c = t573;
    *(uint8_t*)0x7fff001fec8b = t574;
    *(uint8_t*)0x7fff001fec8a = t575;
    *(uint8_t*)0x7fff001fec89 = t576;
    *(uint64_t*)0x7fff001fec88 = v20242;

    // 0x181766468: mov eax, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x18176647b: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t578;
    *(uint8_t*)0x7fff001feb9e = t579;
    *(uint8_t*)0x7fff001feb9d = t580;
    *(uint8_t*)0x7fff001feb9c = t581;
    *(uint8_t*)0x7fff001feb9b = t582;
    *(uint8_t*)0x7fff001feb9a = t583;
    *(uint8_t*)0x7fff001feb99 = t584;
    *(uint64_t*)0x7fff001feb98 = v20336;

    // 0x18176648d: movzx edi, al
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x1817664cf: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t587;
    *(uint8_t*)0x7fff001fec7e = t588;
    *(uint8_t*)0x7fff001fec7d = t589;
    *(uint8_t*)0x7fff001fec7c = t590;
    *(uint8_t*)0x7fff001fec7b = t591;
    *(uint8_t*)0x7fff001fec7a = t592;
    *(uint8_t*)0x7fff001fec79 = t593;
    *(uint64_t*)0x7fff001fec78 = v20428;

    // 0x1817664d6: or edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t594;

    // 0x1817664dc: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v20454;

    // 0x1817664e6: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t595;
    *(uint8_t*)0x7fff001fee1e = t596;
    *(uint8_t*)0x7fff001fee1d = t597;
    *(uint8_t*)0x7fff001fee1c = t598;
    *(uint8_t*)0x7fff001fee1b = t599;
    *(uint8_t*)0x7fff001fee1a = t600;
    *(uint8_t*)0x7fff001fee19 = t601;
    *(uint64_t*)0x7fff001fee18 = v20472;

    // 0x1817664ff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v20503;

    // 0x181766513: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t606;
    *(uint8_t*)0x7fff001fee22 = t607;
    *(uint8_t*)0x7fff001fee21 = t608;
    *(uint64_t*)0x7fff001fee20 = v20528;

    // 0x18176654c: mov qword ptr [rbp - 0x370], r10
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v20598;

    // 0x181766556: cmp r10, rax
    *(bytes<0>*)<sym> = v20598;

    // 0x181766560: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20634;

    // 0x181766567: cmp rsi, 1
    *(bytes<0>*)<sym> = t609;

    // 0x18176656b: adc r14d, -1
    *(bytes<0>*)<sym> = t610;

    // 0x18176656f: sub r14d, edx
    *(bytes<0>*)<sym> = t611;

    // 0x181766575: cmp rcx, rsi
    *(bytes<0>*)<sym> = t612;

    // 0x181766578: adc r14d, 0
    *(bytes<0>*)<sym> = t613;

    // 0x181766617: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t614;

    // 0x18176661b: and r11d, 1
    *(bytes<0>*)<sym> = t615;

    // 0x1817666cd: mov qword ptr [rbp - 0x1f8], r11
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21103;

    // 0x181766740: movzx ecx, dl
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x181766743: mov dword ptr [rbp - 0x248], ecx
    *(uint8_t*)0x7fff001febeb = t618;
    *(uint8_t*)0x7fff001febea = t619;
    *(uint8_t*)0x7fff001febe9 = t620;
    *(uint32_t*)0x7fff001febe8 = v21232;

    // 0x18176674b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21242;

    // 0x181766757: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v21262;

    // 0x181766766: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t621;
    *(uint8_t*)0x7fff001fee1e = t622;
    *(uint8_t*)0x7fff001fee1d = t623;
    *(uint8_t*)0x7fff001fee1c = t624;
    *(uint8_t*)0x7fff001fee1b = t625;
    *(uint8_t*)0x7fff001fee1a = t626;
    *(uint8_t*)0x7fff001fee19 = t627;
    *(uint64_t*)0x7fff001fee18 = v21287;

    // 0x18176677b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21316;

    // 0x18176678e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181766794: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v21355;

    // 0x1817667ac: mov byte ptr [rbp - 0x80], dil
    *(uint8_t*)0x7fff001fedb0 = 0x1;

    // 0x1817667e0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817667e6: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v21456;

    // 0x1817667f3: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v21469;

    // 0x181766843: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181766849: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21584;

    // 0x181766856: mov dword ptr [rbp - 0x2c4], edx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint32_t*)0x7fff001feb6c = 0x1;

    // 0x181766905: mov qword ptr [rbp - 0x1e8], r15
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21798;

    // 0x181766910: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21816;

    // 0x181766921: cmp rdi, rax
    *(bytes<0>*)<sym> = t628;

    // 0x181766935: mov byte ptr [rbp - 0x7e], dil
    *(uint8_t*)0x7fff001fedb2 = t629;
    *(uint8_t*)0x7fff001fedb2 = t629;

    // 0x181766965: cmp rsi, rax
    *(bytes<0>*)<sym> = t630;

    // 0x18176697b: mov byte ptr [rbp - 0x7f], bl
    *(uint8_t*)0x7fff001fedb1 = t631;
    *(uint8_t*)0x7fff001fedb1 = t631;

    // 0x1817669aa: cmp rsi, rax
    *(bytes<0>*)<sym> = t632;

    // 0x1817669b0: mov byte ptr [rbp - 0x7d], cl
    *(uint8_t*)0x7fff001fedb3 = t633;
    *(uint8_t*)0x7fff001fedb3 = t633;

    // 0x1817669b3: mov eax, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x1817669ba: movzx eax, al
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x1817669bd: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t637;
    *(uint8_t*)0x7fff001fedd6 = t638;
    *(uint8_t*)0x7fff001fedd5 = t639;
    *(uint8_t*)0x7fff001fedd4 = t640;
    *(uint8_t*)0x7fff001fedd3 = t641;
    *(uint8_t*)0x7fff001fedd2 = t642;
    *(uint8_t*)0x7fff001fedd1 = t643;
    *(uint64_t*)0x7fff001fedd0 = v22023;

    // 0x1817669f3: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22083;

    // 0x181766a23: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t644;
    *(uint8_t*)0x7fff001fed3e = t645;
    *(uint8_t*)0x7fff001fed3d = t646;
    *(uint8_t*)0x7fff001fed3c = t647;
    *(uint8_t*)0x7fff001fed3b = t648;
    *(uint8_t*)0x7fff001fed3a = t649;
    *(uint8_t*)0x7fff001fed39 = t650;
    *(uint64_t*)0x7fff001fed38 = v22131;

    // 0x181766aa3: mov qword ptr [rbp - 0x278], r11
    *(uint8_t*)0x7fff001febbf = t651;
    *(uint8_t*)0x7fff001febbe = t652;
    *(uint8_t*)0x7fff001febbd = t653;
    *(uint8_t*)0x7fff001febbc = t654;
    *(uint8_t*)0x7fff001febbb = t655;
    *(uint8_t*)0x7fff001febba = t656;
    *(uint8_t*)0x7fff001febb9 = t657;
    *(uint64_t*)0x7fff001febb8 = v22280;

    // 0x181766ad3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22332;

    // 0x181766ade: mov qword ptr [rbp - 0x270], r8
    *(uint64_t*)0x7fff001febc0 = v22354;

    // 0x181766b8c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v22530;

    // 0x181766bca: mov r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t531;

    // 0x181766bd2: movzx r13d, cl
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;

    // 0x181766c94: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22827;

    // 0x181766caf: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t660;
    *(uint8_t*)0x7fff001feca6 = t661;
    *(uint8_t*)0x7fff001feca5 = t662;
    *(uint8_t*)0x7fff001feca4 = t663;
    *(uint8_t*)0x7fff001feca3 = t664;
    *(uint8_t*)0x7fff001feca2 = t665;
    *(uint8_t*)0x7fff001feca1 = t666;
    *(uint64_t*)0x7fff001feca0 = v22859;

    // 0x181766cb6: movzx eax, r11b
    *(bytes<0>*)<sym> = t667;
    *(bytes<0>*)<sym> = t668;

    // 0x181766cc1: and ecx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x181766cc3: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t670;
    *(uint8_t*)0x7fff001fec66 = t671;
    *(uint8_t*)0x7fff001fec65 = t672;
    *(uint8_t*)0x7fff001fec64 = t673;
    *(uint8_t*)0x7fff001fec63 = t674;
    *(uint8_t*)0x7fff001fec62 = t675;
    *(uint8_t*)0x7fff001fec61 = t676;
    *(uint64_t*)0x7fff001fec60 = v22885;

    // 0x181766cca: xor esi, edi
    *(bytes<0>*)<sym> = t677;

    // 0x181766ccc: imul edx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x181766ccf: xor ebx, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x181766cd2: imul r15d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x181766cd6: xor r15d, edx
    *(bytes<0>*)<sym> = t681;

    // 0x181766cd9: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t682;
    *(uint8_t*)0x7fff001fed9e = t683;
    *(uint8_t*)0x7fff001fed9d = t684;
    *(uint8_t*)0x7fff001fed9c = t685;
    *(uint8_t*)0x7fff001fed9b = t686;
    *(uint8_t*)0x7fff001fed9a = t687;
    *(uint8_t*)0x7fff001fed99 = t688;
    *(uint64_t*)0x7fff001fed98 = v22930;

    // 0x181766ce0: or r13d, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x181766cea: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v22956;

    // 0x181766cf6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t690;
    *(uint8_t*)0x7fff001fee06 = t691;
    *(uint8_t*)0x7fff001fee05 = t692;
    *(uint8_t*)0x7fff001fee04 = t693;
    *(uint8_t*)0x7fff001fee03 = t686;
    *(uint8_t*)0x7fff001fee02 = t687;
    *(uint8_t*)0x7fff001fee01 = t688;
    *(uint64_t*)0x7fff001fee00 = v22976;

    // 0x181766cfd: xor r13d, 0x6ac
    *(bytes<0>*)<sym> = t694;

    // 0x181766d09: sub eax, r13d
    *(bytes<0>*)<sym> = t695;

    // 0x181766d0c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t696;
    *(uint8_t*)0x7fff001fee1e = t697;
    *(uint8_t*)0x7fff001fee1d = t698;
    *(uint8_t*)0x7fff001fee1c = t699;
    *(uint8_t*)0x7fff001fee1b = t700;
    *(uint8_t*)0x7fff001fee1a = t701;
    *(uint8_t*)0x7fff001fee19 = t702;
    *(uint64_t*)0x7fff001fee18 = v23007;

    // 0x181766d17: and ecx, edi
    *(bytes<0>*)<sym> = t703;

    // 0x181766d19: shr ecx, 0xe
    *(bytes<0>*)<sym> = t704;

    // 0x181766d1f: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t705;
    *(uint8_t*)0x7fff001fedca = t706;
    *(uint8_t*)0x7fff001fedc9 = t707;
    *(uint32_t*)0x7fff001fedc8 = v23038;

    // 0x181766d24: shr ecx, 7
    *(bytes<0>*)<sym> = t708;

    // 0x181766d29: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t709;
    *(uint8_t*)0x7fff001fee26 = t710;
    *(uint8_t*)0x7fff001fee25 = t711;
    *(uint8_t*)0x7fff001fee24 = t712;
    *(uint8_t*)0x7fff001fee23 = t713;
    *(uint8_t*)0x7fff001fee22 = t714;
    *(uint8_t*)0x7fff001fee21 = t715;
    *(uint64_t*)0x7fff001fee20 = v23058;

    // 0x181766d30: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t716;
    *(uint8_t*)0x7fff001fee2f = t716;

    // 0x181766d43: mov eax, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x181766d47: cmp byte ptr [rbp - 2], al
    *(bytes<0>*)<sym> = t718;

    // 0x181766d4d: add ecx, eax
    *(bytes<0>*)<sym> = t719;

    // 0x181766d58: mov edx, esi
    *(bytes<0>*)<sym> = t720;
```
