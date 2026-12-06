# Devirtualized pseudocode — chain driver_140492803

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492803` |
| seed | `0x71105c078daee9bc` |
| insns_emulated | `1871` |
| expected_insns | `1740` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1658 |
| raw mem_writes | 1857 |
| stmts after lifting | 3515 |
| constant-only writes before fold | 2079 |
| constant-only writes after fold  | 2079 |
| byte-stores coalesced | 184 |
| stmts killed by DCE | 1377 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3617)
    t2 = zext<?>(v3622)
    t3 = (v3630 >> 0x15)
    t4 = concat(0x0, ((v3648 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3656)
    t6 = (v3665 << 0x15)
    t7 = (v3623 | v3667)
    t8 = (v3681 >> 0x2a)
    t9 = concat(0x0, ((v3713 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3717)
   t11 = zext<?>(v3725)
   t12 = zext<?>(v3734)
   t13 = (v3726 << 0x2a)
   t14 = (v3674 & v3414)
   t15 = (v3749 | v3742)
   t16 = (v3763 >> 0x3f)
   t17 = concat(0x0, ((v3777 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765)))
   t20 = zext<?>(v3796)
   t21 = (v3797 << 0x3f)
   t22 = ((extract<0:0>((v3756 >> 0x3f)) == 0) ? v3756 : (v3756 & (v3756 - 0x8000000000000000)))
   t23 = (v3807 - v3597)
   t24 = (v3811 + v3799)
   t25 = (v3850 - v3880)
   t26 = (v4002 - v3880)
   t27 = (v4026 + v3995)
   t28 = (v4034 - v3989)
   t29 = (v4050 + v4042)
   t30 = (v3989 + v3880)
   t31 = (v5730 ^ v5726)
   t32 = (v5732 * v5726)
   t33 = (v5743 >> 0x3c)
   t34 = (v5752 >> 0x20)
   t35 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
   t36 = (v5761 ^ v5739)
   t37 = (v5778 * v5726)
   t38 = (v5791 ^ v5789)
   t39 = (v5793 * v5789)
   t40 = (v5804 >> 0x3c)
   t41 = (v5813 >> 0x20)
   t42 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
   t43 = (v5822 ^ v5800)
   t44 = (v5829 * v5789)
   t45 = (v5785 ^ v5836)
   t46 = (v5849 ^ v5847)
   t47 = (v5851 * v5847)
   t48 = (v5862 >> 0x3c)
   t49 = (v5871 >> 0x20)
   t50 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
   t51 = (v5887 ^ v5840)
   t52 = (v5880 ^ v5858)
   t53 = (v5896 * v5847)
   t54 = (v5903 ^ v5836)
   t55 = (v5914 ^ v5907)
   t56 = (v5916 | v5889)
   t57 = (v5932 ^ v5930)
   t58 = (v5934 * v5930)
   t59 = (v5945 >> 0x3c)
   t60 = (v5954 >> 0x20)
   t61 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t62 = (v5963 ^ v5941)
   t63 = (v5970 * v5930)
   t64 = (v5977 ^ v5836)
   t65 = (v5988 ^ v5981)
   t66 = (v5990 | v5923)
   t67 = concat(0x0, ((v6043 == 1) ? 0x1 : 0x0))
   t68 = (v6058 ^ v6056)
   t69 = (v6060 * v6056)
   t70 = (v6071 >> 0x3c)
   t71 = (v6080 >> 0x20)
   t72 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t73 = (v6089 ^ v6067)
   t74 = (v6096 * v6056)
   t75 = (v6103 ^ v5836)
   t76 = (v6151 + v6185)
   t77 = (v6218 - v6220)
   t78 = (v6257 + v6220)
   t79 = (v6293 - v6295)
   t80 = (v6333 - v6340)
   t81 = (v6356 + v6348)
   t82 = -(v6340)
   t83 = zext<?>(v6603)
   t84 = zext<?>(v6611)
   t85 = zext<?>(v6635)
   t86 = (v6668 >> 0x15)
   t87 = zext<?>(v6677)
   t88 = zext<?>(v6680)
   t89 = concat(0x0, (((~(v6697) & ~(v6701)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((~(v6714) & ~(v6718)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6729)
   t92 = zext<?>(v6738)
   t93 = zext<?>(v6743)
   t94 = zext<?>(v6752)
   t95 = (v6753 << 0x15)
   t96 = zext<?>(v6779)
   t97 = zext<?>(v6787)
   t98 = (v6820 >> 0x2a)
   t99 = zext<?>(v6829)
  t100 = zext<?>(v6832)
  t101 = concat(0x0, (((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6864)
  t103 = concat(0x0, ((v6885 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6889)
  t105 = zext<?>(v6892)
  t106 = zext<?>(v6900)
  t107 = concat(0x0, (((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6942)
  t109 = zext<?>(v6945)
  t110 = zext<?>(v6954)
  t111 = concat(0x0, ((v6975 == 1) ? 0x1 : 0x0))
  t112 = (v6770 & v6979)
  t113 = zext<?>(v6988)
  t114 = zext<?>(v6991)
  t115 = zext<?>(v6999)
  t116 = zext<?>(v7007)
  t117 = zext<?>(v7020)
  t118 = zext<?>(v7028)
  t119 = zext<?>(v7037)
  t120 = zext<?>(v7046)
  t121 = (v7038 << 0x2a)
  t122 = (v6981 | v7061)
  t123 = (v6601 >> 0x3f)
  t124 = zext<?>(v7091)
  t125 = concat(extract<63:8>(v7092), extract<7:0>(v7084))
  t126 = concat(extract<63:8>(v7101), (extract<7:0>(v7101) ^ extract<7:0>(v7084)))
  t127 = concat(0x0, (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, (((v6885 == 1) ? 0x1 : 0x0) & v6861))
  t129 = concat(0x0, ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861)))
  t130 = zext<?>(v7139)
  t131 = concat(extract<63:8>(v7092), ((v7153 == 1) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v7092), (((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))))
  t133 = concat(extract<63:8>(v7092), ((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v7092), (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t135 = concat(extract<63:8>(v7238), (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((v6975 == 1) ? 0x1 : 0x0) & v6726))
  t137 = concat(0x0, ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726)))
  t138 = zext<?>(v7267)
  t139 = zext<?>(v7276)
  t140 = concat(extract<63:8>(v7277), ((v7290 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v7277), (((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))))
  t142 = concat(extract<63:8>(v7277), ((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v7277), (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084)))))
  t144 = zext<?>(v7316)
  t145 = (v7317 << 0x3f)
  t146 = ((extract<0:0>((v7068 >> 0x3f)) == 0) ? v7068 : (v7068 & (v7068 - 0x8000000000000000)))
  t147 = (v7327 | v7319)
  t148 = (v7336 - v7329)
  t149 = (v7346 + v7329)
  t150 = (v7530 - v7528)
  t151 = -(v7528)
  t152 = (v7528 + v7558)
  t153 = (v7564 - v7558)
  t154 = (v7532 - v7558)
  t155 = (v7655 + v7663)
  t156 = zext<?>(v7969)
  t157 = zext<?>(v7974)
  t158 = (v7982 >> 0x1b)
  t159 = concat(0x0, ((v8002 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v8010)
  t161 = (v8019 << 0x1b)
  t162 = (v7975 | v8021)
  t163 = (v8035 >> 0x36)
  t164 = concat(0x0, ((v8069 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8073)
  t166 = zext<?>(v8081)
  t167 = (v8082 << 0x36)
  t168 = (v8028 & v8097)
  t169 = (v8099 | v8090)
  t170 = (v8161 - v8106)
  t171 = (v9677 ^ v9673)
  t172 = (v9679 * v9673)
  t173 = (v9690 >> 0x3c)
  t174 = (v9699 >> 0x20)
  t175 = (v9701 >> (zext<64>(extract<7:0>(v9692)) & 0x3f))
  t176 = (v9708 ^ v9686)
  t177 = (v9724 ^ v9722)
  t178 = (v9726 * v9722)
  t179 = (v9737 >> 0x3c)
  t180 = (v9746 >> 0x20)
  t181 = (v9748 >> (zext<64>(extract<7:0>(v9739)) & 0x3f))
  t182 = (v9715 * v9673)
  t183 = (v9755 ^ v9733)
  t184 = (v9766 * v9722)
  t185 = (v9773 ^ v9762)
  t186 = (v9786 ^ v9784)
  t187 = (v9788 * v9784)
  t188 = (v9799 >> 0x3c)
  t189 = (v9808 >> 0x20)
  t190 = (v9810 >> (zext<64>(extract<7:0>(v9801)) & 0x3f))
  t191 = (v9824 ^ v9777)
  t192 = (v9817 ^ v9795)
  t193 = (v9833 * v9784)
  t194 = (v9840 ^ v9762)
  t195 = (v9851 ^ v9844)
  t196 = (v9853 | v9826)
  t197 = concat(0x97013409afea1c, ((v9892 == 1) ? 0x1 : 0x0))
  t198 = (v9917 ^ v9915)
  t199 = (v9919 * v9915)
  t200 = (v9930 >> 0x3c)
  t201 = (v9939 >> 0x20)
  t202 = (v9941 >> (zext<64>(extract<7:0>(v9932)) & 0x3f))
  t203 = (v9948 ^ v9926)
  t204 = (v9972 * v9915)
  t205 = (v9979 ^ v9762)
  t206 = concat(0x0, ((v10005 == 1) ? 0x1 : 0x0))
  t207 = (v10024 ^ v10022)
  t208 = (v10026 * v10022)
  t209 = (v10037 >> 0x3c)
  t210 = (v10046 >> 0x20)
  t211 = (v10048 >> (zext<64>(extract<7:0>(v10039)) & 0x3f))
  t212 = (v10055 ^ v10033)
  t213 = (v10062 * v10022)
  t214 = (v10069 ^ v9762)
  t215 = (v10096 + v10088)
  t216 = (v8294 + v9503)
  t217 = zext<?>(v10495)
  t218 = zext<?>(v10500)
  t219 = (v10508 >> 0x1c)
  t220 = concat(0x0, ((v10526 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v10534)
  t222 = (v10543 << 0x1c)
  t223 = (v10501 | v10545)
  t224 = (v10559 >> 0x38)
  t225 = concat(extract<63:8>(v10535), ((v10573 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v10526 == 1) ? 0x1 : 0x0) & ((v10573 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((v10526 == 1) ? 0x1 : 0x0) & ((v10573 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10561)))
  t228 = zext<?>(v10593)
  t229 = (v10594 << 0x38)
  t230 = (v10552 & v10603)
  t231 = (v10614 + v10596)
  t232 = zext<?>(v10687)
  t233 = zext<?>(v10695)
  t234 = (v10710 - v10493)
  t235 = (v10720 + v10493)
  t236 = zext<?>(v10754)
  t237 = (v10771 >> 0x1b)
  t238 = zext<?>(v10800)
  t239 = zext<?>(v10803)
  t240 = concat(0x0, (((~(v10820) & ~(v10824)) == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, (((~(v10837) & ~(v10841)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v10845)
  t243 = zext<?>(v10856)
  t244 = zext<?>(v10864)
  t245 = zext<?>(v10873)
  t246 = zext<?>(v10882)
  t247 = (v10874 << 0x1b)
  t248 = (v10904 >> 0x36)
  t249 = zext<?>(v10924)
  t250 = concat(0x0, (((~(v10941) & ~(v10945)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v10949)
  t252 = concat(0x0, ((v10970 == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v10974)
  t254 = zext<?>(v10982)
  t255 = concat(0x0, (((~(v10999) & ~(v11003)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v11007)
  t257 = zext<?>(v11016)
  t258 = concat(0x0, ((v11037 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v11041)
  t260 = zext<?>(v11049)
  t261 = zext<?>(v11057)
  t262 = zext<?>(v11066)
  t263 = zext<?>(v11075)
  t264 = zext<?>(v11084)
  t265 = (v10897 & v11093)
  t266 = (v11085 << 0x36)
  t267 = (v11095 | v11102)
  t268 = -(v11109)
  t269 = (v11483 - v11109)
  t270 = (v11614 - v11612)
  t271 = (v11616 - v8787)
  t272 = (v11634 + v11632)
  t273 = (v11646 + v8815)
  t274 = (v11678 - v11612)
  t275 = (v11680 - v11671)
  t276 = (v11698 + v11690)
  t277 = (v11718 + v11726)
  t278 = (v11749 + v8255)
  t279 = (v11801 - v11794)
  t280 = (v11811 + v11803)
  t281 = (v11827 + v11821)
  t282 = extract<127:64>(zext<?>(v12324))
  t283 = extract<63:0>(bvudiv(concat(v12437, v12436), 0x0))
  t284 = extract<63:0>(bvurem(concat(v12437, v12436), 0x0))
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<31:0>((v3530 + v3615))
  t370 = (v3617 & 0x1fffff)
  t371 = (v3622 - 0x598)
  t372 = (extract<31:0>(v3632) + extract<31:0>(v3654))
  t373 = extract<63:56>(v3530)
  t374 = extract<55:48>(v3530)
  t375 = extract<47:40>(v3530)
  t376 = extract<39:32>(v3530)
  t377 = extract<31:24>(v3530)
  t378 = extract<23:16>(v3530)
  t379 = extract<15:8>(v3530)
  t380 = (v3656 & 0x1fffff)
  t381 = (extract<31:0>(v3715) & extract<31:0>(v3654))
  t382 = (v3717 + extract<31:0>(v3694))
  t383 = (v3656 | v3725)
  t384 = (v3734 & 0x1fffff)
  t385 = ((((v3648 == 1) ? 0x1 : 0x0) & ((v3777 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3765))
  t386 = zext<?>(v3795)
  t387 = extract<63:56>(v3880)
  t388 = extract<55:48>(v3880)
  t389 = extract<47:40>(v3880)
  t390 = extract<39:32>(v3880)
  t391 = extract<31:24>(v3880)
  t392 = extract<23:16>(v3880)
  t393 = extract<15:8>(v3880)
  t394 = extract<63:56>(v4073)
  t395 = extract<55:48>(v4073)
  t396 = extract<47:40>(v4073)
  t397 = extract<39:32>(v4073)
  t398 = extract<31:24>(v4073)
  t399 = extract<23:16>(v4073)
  t400 = extract<15:8>(v4073)
  t401 = extract<63:56>(v4086)
  t402 = extract<55:48>(v4086)
  t403 = extract<47:40>(v4086)
  t404 = extract<39:32>(v4086)
  t405 = extract<31:24>(v4086)
  t406 = extract<23:16>(v4086)
  t407 = extract<15:8>(v4086)
  t408 = extract<63:56>(v4114)
  t409 = extract<55:48>(v4114)
  t410 = extract<47:40>(v4114)
  t411 = extract<39:32>(v4114)
  t412 = extract<31:24>(v4114)
  t413 = extract<23:16>(v4114)
  t414 = extract<15:8>(v4114)
  t415 = extract<63:56>(v4127)
  t416 = extract<55:48>(v4127)
  t417 = extract<47:40>(v4127)
  t418 = extract<39:32>(v4127)
  t419 = extract<31:24>(v4127)
  t420 = extract<23:16>(v4127)
  t421 = extract<15:8>(v4127)
  t422 = extract<63:56>(v4140)
  t423 = extract<55:48>(v4140)
  t424 = extract<47:40>(v4140)
  t425 = extract<39:32>(v4140)
  t426 = extract<31:24>(v4140)
  t427 = extract<23:16>(v4140)
  t428 = extract<15:8>(v4140)
  t429 = extract<63:56>(v4153)
  t430 = extract<55:48>(v4153)
  t431 = extract<47:40>(v4153)
  t432 = extract<39:32>(v4153)
  t433 = extract<31:24>(v4153)
  t434 = extract<23:16>(v4153)
  t435 = extract<15:8>(v4153)
  t436 = extract<63:56>(v6107)
  t437 = extract<55:48>(v6107)
  t438 = extract<47:40>(v6107)
  t439 = extract<39:32>(v6107)
  t440 = extract<31:24>(v6107)
  t441 = extract<23:16>(v6107)
  t442 = extract<15:8>(v6107)
  t443 = extract<63:56>(v6274)
  t444 = extract<55:48>(v6274)
  t445 = extract<47:40>(v6274)
  t446 = extract<39:32>(v6274)
  t447 = extract<31:24>(v6274)
  t448 = extract<23:16>(v6274)
  t449 = extract<15:8>(v6274)
  t450 = extract<63:56>(v6580)
  t451 = extract<55:48>(v6580)
  t452 = extract<47:40>(v6580)
  t453 = extract<39:32>(v6580)
  t454 = extract<31:24>(v6580)
  t455 = extract<23:16>(v6580)
  t456 = extract<15:8>(v6580)
  t457 = extract<31:0>(v6601)
  t458 = (v6611 & 0x1fffff)
  t459 = extract<31:0>(v6670)
  t460 = -(v6635)
  t461 = extract<31:0>(v6720)
  t462 = (v6677 + extract<31:0>(v6703))
  t463 = extract<31:0>(v6703)
  t464 = (v6729 - v6680)
  t465 = (v6743 - extract<31:0>(v6720))
  t466 = (v6729 & 0x1fffff)
  t467 = (v6752 & 0x1fffff)
  t468 = extract<31:0>(v6822)
  t469 = -(v6779)
  t470 = (extract<31:0>(v6670) + v6738)
  t471 = (v6864 & 0x1fffff)
  t472 = extract<31:0>(v6887)
  t473 = (v6889 & v6738)
  t474 = (v6892 | extract<31:0>(v6855))
  t475 = (v6787 - v6779)
  t476 = (v6680 + v6942)
  t477 = -(v6945)
  t478 = (v6954 & 0x1fffff)
  t479 = extract<31:0>(v6977)
  t480 = (v6988 & v6942)
  t481 = (v6991 | extract<31:0>(v6923))
  t482 = (v6829 + v6900)
  t483 = (v7007 & 0x1fffff)
  t484 = (v7007 - v6832)
  t485 = (v7028 - v6999)
  t486 = (0x1fffff & v7037)
  t487 = extract<31:24>(v7046)
  t488 = extract<23:16>(v7046)
  t489 = extract<15:8>(v7046)
  t490 = extract<31:0>(v7084)
  t491 = -(v7020)
  t492 = (v6900 + extract<31:0>(v6822))
  t493 = (v7139 & 0x1fffff)
  t494 = (v7046 - v7020)
  t495 = extract<63:56>(v6514)
  t496 = extract<55:48>(v6514)
  t497 = extract<47:40>(v6514)
  t498 = extract<39:32>(v6514)
  t499 = extract<31:24>(v6514)
  t500 = extract<23:16>(v6514)
  t501 = extract<15:8>(v6514)
  t502 = extract<63:56>(v7212)
  t503 = extract<55:48>(v7212)
  t504 = extract<47:40>(v7212)
  t505 = extract<39:32>(v7212)
  t506 = extract<31:24>(v7212)
  t507 = extract<23:16>(v7212)
  t508 = extract<15:8>(v7212)
  t509 = extract<63:56>(v7238)
  t510 = extract<55:48>(v7238)
  t511 = extract<47:40>(v7238)
  t512 = extract<39:32>(v7238)
  t513 = extract<31:24>(v7238)
  t514 = extract<23:16>(v7238)
  t515 = extract<15:8>(v7238)
  t516 = (v6999 + v6832)
  t517 = -(v7267)
  t518 = (v7276 & 0x1fffff)
  t519 = (((((v7290 == 1) ? 0x1 : 0x0) & ((((~(v6917) & ~(v6921)) == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6726))) | (((~(v7180) & ~(v7184)) == 1) ? 0x1 : 0x0)) ^ (((((v7153 == 1) ? 0x1 : 0x0) & ((((~(v6849) & ~(v6853)) == 1) ? 0x1 : 0x0) | (((v6885 == 1) ? 0x1 : 0x0) & v6861))) | (((~(v7117) & ~(v7121)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7101) ^ extract<7:0>(v7084))))
  t520 = zext<?>(v7315)
  t521 = extract<63:56>(v7350)
  t522 = extract<55:48>(v7350)
  t523 = extract<47:40>(v7350)
  t524 = extract<39:32>(v7350)
  t525 = extract<31:24>(v7350)
  t526 = extract<23:16>(v7350)
  t527 = extract<15:8>(v7350)
  t528 = extract<63:56>(v7620)
  t529 = extract<55:48>(v7620)
  t530 = extract<47:40>(v7620)
  t531 = extract<39:32>(v7620)
  t532 = extract<31:24>(v7620)
  t533 = extract<23:16>(v7620)
  t534 = extract<15:8>(v7620)
  t535 = extract<63:56>(v7910)
  t536 = extract<55:48>(v7910)
  t537 = extract<47:40>(v7910)
  t538 = extract<39:32>(v7910)
  t539 = extract<31:24>(v7910)
  t540 = extract<23:16>(v7910)
  t541 = extract<15:8>(v7910)
  t542 = extract<63:56>(v7950)
  t543 = extract<55:48>(v7950)
  t544 = extract<47:40>(v7950)
  t545 = extract<39:32>(v7950)
  t546 = extract<31:24>(v7950)
  t547 = extract<23:16>(v7950)
  t548 = extract<15:8>(v7950)
  t549 = extract<31:0>((v7963 + v7967))
  t550 = (v7969 & 0x7ffffff)
  t551 = (v7974 - 0x598)
  t552 = (extract<31:0>(v7986) + extract<31:0>(v8008))
  t553 = extract<63:56>(v7984)
  t554 = extract<55:48>(v7984)
  t555 = extract<47:40>(v7984)
  t556 = extract<39:32>(v7984)
  t557 = extract<31:24>(v7984)
  t558 = extract<23:16>(v7984)
  t559 = extract<15:8>(v7984)
  t560 = (v8010 & 0x7ffffff)
  t561 = (extract<31:0>(v8071) & extract<31:0>(v8008))
  t562 = (v8073 + extract<31:0>(v8050))
  t563 = extract<63:56>(v8175)
  t564 = extract<55:48>(v8175)
  t565 = extract<47:40>(v8175)
  t566 = extract<39:32>(v8175)
  t567 = extract<31:24>(v8175)
  t568 = extract<23:16>(v8175)
  t569 = extract<15:8>(v8175)
  t570 = extract<63:56>(v8203)
  t571 = extract<55:48>(v8203)
  t572 = extract<47:40>(v8203)
  t573 = extract<39:32>(v8203)
  t574 = extract<31:24>(v8203)
  t575 = extract<23:16>(v8203)
  t576 = extract<15:8>(v8203)
  t577 = extract<63:56>(v8229)
  t578 = extract<55:48>(v8229)
  t579 = extract<47:40>(v8229)
  t580 = extract<39:32>(v8229)
  t581 = extract<31:24>(v8229)
  t582 = extract<23:16>(v8229)
  t583 = extract<15:8>(v8229)
  t584 = extract<63:56>(v8242)
  t585 = extract<55:48>(v8242)
  t586 = extract<47:40>(v8242)
  t587 = extract<39:32>(v8242)
  t588 = extract<31:24>(v8242)
  t589 = extract<23:16>(v8242)
  t590 = extract<15:8>(v8242)
  t591 = extract<63:56>(v8255)
  t592 = extract<55:48>(v8255)
  t593 = extract<47:40>(v8255)
  t594 = extract<39:32>(v8255)
  t595 = extract<31:24>(v8255)
  t596 = extract<23:16>(v8255)
  t597 = extract<15:8>(v8255)
  t598 = extract<63:56>(v8268)
  t599 = extract<55:48>(v8268)
  t600 = extract<47:40>(v8268)
  t601 = extract<39:32>(v8268)
  t602 = extract<31:24>(v8268)
  t603 = extract<23:16>(v8268)
  t604 = extract<15:8>(v8268)
  t605 = extract<63:56>(v8281)
  t606 = extract<55:48>(v8281)
  t607 = extract<47:40>(v8281)
  t608 = extract<39:32>(v8281)
  t609 = extract<31:24>(v8281)
  t610 = extract<23:16>(v8281)
  t611 = extract<15:8>(v8281)
  t612 = extract<63:56>(v8294)
  t613 = extract<55:48>(v8294)
  t614 = extract<47:40>(v8294)
  t615 = extract<39:32>(v8294)
  t616 = extract<31:24>(v8294)
  t617 = extract<23:16>(v8294)
  t618 = extract<15:8>(v8294)
  t619 = extract<63:56>(v8037)
  t620 = extract<55:48>(v8037)
  t621 = extract<47:40>(v8037)
  t622 = extract<39:32>(v8037)
  t623 = extract<31:24>(v8037)
  t624 = extract<23:16>(v8037)
  t625 = extract<15:8>(v8037)
  t626 = extract<63:56>((v8294 + v9503))
  t627 = extract<55:48>((v8294 + v9503))
  t628 = extract<47:40>((v8294 + v9503))
  t629 = extract<39:32>((v8294 + v9503))
  t630 = extract<31:24>((v8294 + v9503))
  t631 = extract<23:16>((v8294 + v9503))
  t632 = extract<15:8>((v8294 + v9503))
  t633 = (v9990 - v9997)
  t634 = extract<31:0>((v10493 + v10491))
  t635 = (v10495 & 0xfffffff)
  t636 = (v10500 - 0x498)
  t637 = (extract<31:0>(v10510) + extract<31:0>(v10532))
  t638 = (v10534 & 0xfffffff)
  t639 = ((((v10526 == 1) ? 0x1 : 0x0) & ((v10573 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10561))
  t640 = zext<?>(v10592)
  t641 = extract<31:0>(v10685)
  t642 = extract<63:56>(v10724)
  t643 = extract<55:48>(v10724)
  t644 = extract<47:40>(v10724)
  t645 = extract<39:32>(v10724)
  t646 = extract<31:24>(v10724)
  t647 = extract<23:16>(v10724)
  t648 = extract<15:8>(v10724)
  t649 = (v10695 & 0x7ffffff)
  t650 = extract<31:0>(v10775)
  t651 = -(v10754)
  t652 = (v10800 + extract<31:0>(v10826))
  t653 = (v10845 & 0x7ffffff)
  t654 = (v10845 - v10803)
  t655 = (v10864 - extract<31:0>(v10843))
  t656 = (0x7ffffff & v10873)
  t657 = extract<31:0>(v10906)
  t658 = -(v10856)
  t659 = (extract<31:0>(v10775) + extract<31:0>(v10826))
  t660 = (v10949 & 0x7ffffff)
  t661 = (extract<31:0>(v10972) & extract<31:0>(v10826))
  t662 = (v10974 | extract<31:0>(v10947))
  t663 = (v10882 - v10856)
  t664 = (v10803 + extract<31:0>(v10843))
  t665 = -(v11007)
  t666 = (v11016 & 0x7ffffff)
  t667 = (extract<31:0>(v11039) & extract<31:0>(v10843))
  t668 = (v11041 | extract<31:0>(v11005))
  t669 = (v11049 + v10924)
  t670 = (v11066 + v10982)
  t671 = (v11075 - v11057)
  t672 = extract<63:56>(v11423)
  t673 = extract<55:48>(v11423)
  t674 = extract<47:40>(v11423)
  t675 = extract<39:32>(v11423)
  t676 = extract<31:24>(v11423)
  t677 = extract<23:16>(v11423)
  t678 = extract<15:8>(v11423)
  t679 = extract<63:56>(v11515)
  t680 = extract<55:48>(v11515)
  t681 = extract<47:40>(v11515)
  t682 = extract<39:32>(v11515)
  t683 = extract<31:24>(v11515)
  t684 = extract<23:16>(v11515)
  t685 = extract<15:8>(v11515)
  t686 = extract<63:56>(v11650)
  t687 = extract<55:48>(v11650)
  t688 = extract<47:40>(v11650)
  t689 = extract<39:32>(v11650)
  t690 = extract<31:24>(v11650)
  t691 = extract<23:16>(v11650)
  t692 = extract<15:8>(v11650)
  t693 = extract<63:56>(v11730)
  t694 = extract<55:48>(v11730)
  t695 = extract<47:40>(v11730)
  t696 = extract<39:32>(v11730)
  t697 = extract<31:24>(v11730)
  t698 = extract<23:16>(v11730)
  t699 = extract<15:8>(v11730)
  t700 = extract<63:56>(v11835)
  t701 = extract<55:48>(v11835)
  t702 = extract<47:40>(v11835)
  t703 = extract<39:32>(v11835)
  t704 = extract<31:24>(v11835)
  t705 = extract<23:16>(v11835)
  t706 = extract<15:8>(v11835)
  t707 = extract<63:56>(v12033)
  t708 = extract<55:48>(v12033)
  t709 = extract<47:40>(v12033)
  t710 = extract<39:32>(v12033)
  t711 = extract<31:24>(v12033)
  t712 = extract<23:16>(v12033)
  t713 = extract<15:8>(v12033)
  t714 = extract<63:56>(v12065)
  t715 = extract<55:48>(v12065)
  t716 = extract<47:40>(v12065)
  t717 = extract<39:32>(v12065)
  t718 = extract<31:24>(v12065)
  t719 = extract<23:16>(v12065)
  t720 = extract<15:8>(v12065)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141be3245: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408ca9dc: mov rbp, rsp
    rbp = v2770;

    // 0x1408ca9e6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1408ca9ee: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1408caa29: mov rcx, rsi
    rcx = v2792;

    // 0x1408caa3a: mov rbx, rsi
    rbx = v2792;

    // 0x1408caa4b: mov rdi, r11
    rdi = v2893;

    // 0x1408caa59: mov rdx, r8
    rdx = v2906;

    // 0x1408caa60: add rdx, r9
    rdx = v2862;

    // 0x1408caa6d: mov r9, rdx
    r9 = v2919;

    // 0x1408caa73: add rdx, rdi
    rdx = v2899;

    // 0x1408caab0: mov r10, rdx
    r10 = v2938;

    // 0x1408cab29: mov r11, rax
    r11 = v2946;

    // 0x1408cabb5: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2794;

    // 0x1408cabea: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x1408cabf1: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x1408cac12: btr r15, 0x3f
    r15 = v3423;

    // 0x1408cac28: mov rax, r15
    rax = v3579;

    // 0x1408cac2e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2838;

    // 0x1408cac3b: lea ecx, [r8 + rdi]
    rcx = t1;

    // 0x1408cac44: and ecx, esi
    rcx = t2;

    // 0x1408cac46: mov rsi, r8
    rsi = v3530;

    // 0x1408cac49: shr rsi, 0x15
    rsi = t3;

    // 0x1408cac51: setb dl
    rdx = t4;

    // 0x1408cac54: add esi, edx
    rsi = t5;

    // 0x1408cac56: mov rdi, rsi
    rdi = v3657;

    // 0x1408cac59: shl rdi, 0x15
    rdi = t6;

    // 0x1408cac5d: or rcx, rdi
    rcx = t7;

    // 0x1408cac60: mov rdi, r8
    rdi = v3530;

    // 0x1408cac67: shr rdi, 0x2a
    rdi = t8;

    // 0x1408cac74: sete r9b
    r9 = t9;

    // 0x1408cac78: and r9d, edx
    r9 = t10;

    // 0x1408cac7b: add r9d, edi
    r9 = t11;

    // 0x1408cac7e: or esi, r9d
    rsi = t12;

    // 0x1408cac81: shl r9, 0x2a
    r9 = t13;

    // 0x1408cac85: and rcx, r14
    rcx = t14;

    // 0x1408cac88: or rcx, r9
    rcx = t15;

    // 0x1408cac8b: mov rdi, r8
    rdi = v3530;

    // 0x1408cac8e: shr rdi, 0x3f
    rdi = t16;

    // 0x1408cac98: sete bl
    rbx = t17;

    // 0x1408cac9b: and dl, bl
    rdx = t18;

    // 0x1408cac9d: xor dl, dil
    rdx = t19;

    // 0x1408caca0: movzx edx, dl
    rdx = t20;

    // 0x1408caca3: shl rdx, 0x3f
    rdx = t21;

    // 0x1408caca7: btr rcx, 0x3f
    rcx = t22;

    // 0x1408cacac: mov r8, r11
    r8 = v3597;

    // 0x1408cacaf: sub rcx, r11
    rcx = t23;

    // 0x1408cacb2: add rcx, rdx
    rcx = t24;

    // 0x1408cacbf: mov r11, r12
    r11 = v3446;

    // 0x1408cacc5: mov r14, qword ptr [r13 + 0xc0]
    r14 = v2390;

    // 0x1408caccc: mov rsi, r14
    rsi = v3838;

    // 0x1408cacd2: mov rdi, r8
    rdi = v3809;

    // 0x1408cace5: mov r9, r10
    r9 = v3609;

    // 0x1408cacf0: mov r12, qword ptr [r13 + 0x50]
    r12 = v2054;

    // 0x1408cacf4: sub rdi, r12
    rdi = t25;

    // 0x1408cad1c: mov rsi, r8
    rsi = v3921;

    // 0x1408cad48: mov r8, r11
    r8 = v3829;

    // 0x1408cad55: imul r10, rdi
    r10 = v3882;

    // 0x1408cad66: mov r11, r14
    r11 = v3838;

    // 0x1408cad77: sub r11, r12
    r11 = t26;

    // 0x1408cad7a: add r11, rdi
    r11 = t27;

    // 0x1408cad7d: sub r11, r10
    r11 = t28;

    // 0x1408cad8a: add rbx, r11
    rbx = t29;

    // 0x1408cad8d: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1408cad98: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x1408cada0: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x1408cadb0: mov rdi, qword ptr [r13 + 0xa8]
    rdi = v2315;

    // 0x1408cadb7: mov r11, qword ptr [r13 + 0xe8]
    r11 = v2051;

    // 0x1408cadc5: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x1408cadd0: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x1408cadde: mov r11, qword ptr [r13 + 0x170]
    r11 = v2049;

    // 0x1408cae0b: add r10, r12
    r10 = t30;

    // 0x1408cae4a: sub rax, rcx
    rax = v4269;

    // 0x1408cae6a: add r11, rcx
    r11 = v4166;

    // 0x1408cae6d: sub rax, rcx
    rax = v4304;

    // 0x1408cae70: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3921;

    // 0x1408cae78: add r11, rdx
    r11 = v4312;

    // 0x1408cae7f: sub rax, rdx
    rax = v4320;

    // 0x1408cae8f: mov rsi, rcx
    rsi = v4363;

    // 0x1408caeac: sub r14, r10
    r14 = v3838;

    // 0x1408caec6: sub rdx, rcx
    rdx = v4417;

    // 0x1408caed6: add rcx, r10
    rcx = v4219;

    // 0x1408caed9: mov r15, r10
    r15 = v4219;

    // 0x1408caee0: add rax, rcx
    rax = v4447;

    // 0x1408caef4: mov r13, qword ptr [rbp - 0x10]
    r13 = v4099;

    // 0x1408caef8: mov rdx, r13
    rdx = v4482;

    // 0x1408caf02: mov rcx, rdx
    rcx = v4493;

    // 0x1408caf09: mov rdi, rdx
    rdi = v4493;

    // 0x1408caf20: mov r11, r13
    r11 = v4482;

    // 0x1408caf2a: mov rcx, r11
    rcx = v4540;

    // 0x1408caf31: mov rdx, r11
    rdx = v4540;

    // 0x1408caf53: mov r11, r13
    r11 = v4482;

    // 0x1408caf5d: mov rcx, r11
    rcx = v4602;

    // 0x1408caf64: mov rbx, r11
    rbx = v4602;

    // 0x1408caf9c: mov r11, r13
    r11 = v4482;

    // 0x1408cafa6: mov rcx, r11
    rcx = v4679;

    // 0x1408cafad: mov rbx, r11
    rbx = v4679;

    // 0x1408cafd2: mov r14, r9
    r14 = v3870;

    // 0x1408cafef: mov r11, r13
    r11 = v4482;

    // 0x1408caff9: mov rcx, r11
    rcx = v4779;

    // 0x1408cb000: mov rbx, r11
    rbx = v4779;

    // 0x1408cb03d: mov r10, r15
    r10 = v4455;

    // 0x1408cb040: xor r10, rdi
    r10 = v4858;

    // 0x1408cb047: mov rcx, r10
    rcx = v4869;

    // 0x1408cb04e: mov rdx, r10
    rdx = v4869;

    // 0x1408cb055: shr rdx, cl
    rdx = v4884;

    // 0x1408cb062: mov rbx, r15
    rbx = v4455;

    // 0x1408cb065: xor rbx, r11
    rbx = v4898;

    // 0x1408cb06c: mov rcx, rbx
    rcx = v4909;

    // 0x1408cb073: mov r12, rbx
    r12 = v4909;

    // 0x1408cb0a5: mov r11, r15
    r11 = v4455;

    // 0x1408cb0a8: xor r11, r10
    r11 = v4976;

    // 0x1408cb0af: mov rcx, r11
    rcx = v4987;

    // 0x1408cb0b6: mov rbx, r11
    rbx = v4987;

    // 0x1408cb0db: mov r9, r8
    r9 = v3976;

    // 0x1408cb0e1: mov r8, qword ptr [rbp - 0x28]
    r8 = v3953;

    // 0x1408cb0f6: sub r10, rax
    r10 = v5071;

    // 0x1408cb10d: mov r11, r15
    r11 = v4455;

    // 0x1408cb117: xor r11, rdi
    r11 = v5094;

    // 0x1408cb11e: mov rcx, r11
    rcx = v5116;

    // 0x1408cb125: mov r12, r11
    r12 = v5116;

    // 0x1408cb136: mov rdi, r8
    rdi = v5051;

    // 0x1408cb15b: mov r8, rsi
    r8 = v5188;

    // 0x1408cb16c: mov rdi, r15
    rdi = v4455;

    // 0x1408cb16f: xor rdi, rsi
    rdi = v5208;

    // 0x1408cb176: mov rcx, rdi
    rcx = v5219;

    // 0x1408cb17d: mov r11, rdi
    r11 = v5219;

    // 0x1408cb191: add r10, rax
    r10 = v5043;

    // 0x1408cb194: sub r11, r10
    r11 = v5259;

    // 0x1408cb1b2: mov rdi, r13
    rdi = v4482;

    // 0x1408cb1bc: mov rcx, rdi
    rcx = v5307;

    // 0x1408cb1c3: mov rsi, rdi
    rsi = v5307;

    // 0x1408cb1cd: add rdx, r10
    rdx = v5266;

    // 0x1408cb1e1: mov rdi, r13
    rdi = v4482;

    // 0x1408cb1eb: mov rcx, rdi
    rcx = v5366;

    // 0x1408cb1f2: mov r10, rdi
    r10 = v5366;

    // 0x1408cb21d: mov r11, r13
    r11 = v4482;

    // 0x1408cb227: mov rcx, r11
    rcx = v5433;

    // 0x1408cb22e: mov rdi, r11
    rdi = v5433;

    // 0x1408cb24c: mov r11, r13
    r11 = v4482;

    // 0x1408cb256: mov rcx, r11
    rcx = v5491;

    // 0x1408cb25d: mov rbx, r11
    rbx = v5491;

    // 0x1408cb291: mov r8, r9
    r8 = v5047;

    // 0x1408cb294: mov r15, qword ptr [rbp - 0x18]
    r15 = v3921;

    // 0x1408cb2a5: sub rax, rdx
    rax = v5576;

    // 0x1408cb2c8: mov r10, r13
    r10 = v4482;

    // 0x1408cb2d2: mov rcx, r10
    rcx = v5630;

    // 0x1408cb2d9: mov r11, r10
    r11 = v5630;

    // 0x1408cb2e6: mov r12, r9
    r12 = v5659;

    // 0x1408cb2fe: mov r9, r11
    r9 = v5690;

    // 0x1408cb301: sub r9, rdx
    r9 = v5708;

    // 0x1408cb304: sub r9, rax
    r9 = v5710;

    // 0x1408cb311: mov r15, qword ptr [rbp - 0x38]
    r15 = v3530;

    // 0x1408cb315: mov r11, r15
    r11 = v5728;

    // 0x1408cb318: xor r11, r10
    r11 = t31;

    // 0x1408cb31b: imul r11, r10
    r11 = t32;

    // 0x1408cb31f: mov rcx, r11
    rcx = v5739;

    // 0x1408cb322: shr rcx, 0x3c
    rcx = t33;

    // 0x1408cb326: mov rdi, r11
    rdi = v5739;

    // 0x1408cb329: shr rdi, 0x20
    rdi = t34;

    // 0x1408cb32d: shr rdi, cl
    rdi = t35;

    // 0x1408cb33d: xor rdi, r11
    rdi = t36;

    // 0x1408cb340: imul rdi, r10
    rdi = t37;

    // 0x1408cb34e: mov r11, r15
    r11 = v5728;

    // 0x1408cb351: xor r11, r10
    r11 = t38;

    // 0x1408cb354: imul r11, r10
    r11 = t39;

    // 0x1408cb358: mov rcx, r11
    rcx = v5800;

    // 0x1408cb35b: shr rcx, 0x3c
    rcx = t40;

    // 0x1408cb35f: mov r9, r11
    r9 = v5800;

    // 0x1408cb362: shr r9, 0x20
    r9 = t41;

    // 0x1408cb366: shr r9, cl
    r9 = t42;

    // 0x1408cb369: xor r9, r11
    r9 = t43;

    // 0x1408cb36c: imul r9, r10
    r9 = t44;

    // 0x1408cb370: xor rdi, r9
    rdi = t45;

    // 0x1408cb37d: mov r11, r15
    r11 = v5728;

    // 0x1408cb380: xor r11, r10
    r11 = t46;

    // 0x1408cb383: imul r11, r10
    r11 = t47;

    // 0x1408cb387: mov rcx, r11
    rcx = v5858;

    // 0x1408cb38a: shr rcx, 0x3c
    rcx = t48;

    // 0x1408cb38e: mov rbx, r11
    rbx = v5858;

    // 0x1408cb391: shr rbx, 0x20
    rbx = t49;

    // 0x1408cb395: shr rbx, cl
    rbx = t50;

    // 0x1408cb3a2: xor rcx, rdi
    rcx = t51;

    // 0x1408cb3a5: xor rbx, r11
    rbx = t52;

    // 0x1408cb3a8: imul rbx, r10
    rbx = t53;

    // 0x1408cb3ac: xor rbx, r9
    rbx = t54;

    // 0x1408cb3b9: xor r11, rbx
    r11 = t55;

    // 0x1408cb3bc: or r11, rcx
    r11 = t56;

    // 0x1408cb3c9: mov r10, r15
    r10 = v5728;

    // 0x1408cb3cc: xor r10, rdi
    r10 = t57;

    // 0x1408cb3cf: imul r10, rdi
    r10 = t58;

    // 0x1408cb3d3: mov rcx, r10
    rcx = v5941;

    // 0x1408cb3d6: shr rcx, 0x3c
    rcx = t59;

    // 0x1408cb3da: mov rbx, r10
    rbx = v5941;

    // 0x1408cb3dd: shr rbx, 0x20
    rbx = t60;

    // 0x1408cb3e1: shr rbx, cl
    rbx = t61;

    // 0x1408cb3e4: xor rbx, r10
    rbx = t62;

    // 0x1408cb3e7: imul rbx, rdi
    rbx = t63;

    // 0x1408cb3eb: xor rbx, r9
    rbx = t64;

    // 0x1408cb3f8: xor rcx, rbx
    rcx = t65;

    // 0x1408cb3ff: mov r12, r14
    r12 = v4739;

    // 0x1408cb40c: add rdi, rdx
    rdi = v5336;

    // 0x1408cb419: sub r10, rdi
    r10 = v6022;

    // 0x1408cb424: or rcx, r11
    rcx = t66;

    // 0x1408cb42d: sete r13b
    r13 = t67;

    // 0x1408cb43e: mov rbx, r15
    rbx = v5728;

    // 0x1408cb441: xor rbx, r11
    rbx = t68;

    // 0x1408cb444: imul rbx, r11
    rbx = t69;

    // 0x1408cb448: mov rcx, rbx
    rcx = v6067;

    // 0x1408cb44b: shr rcx, 0x3c
    rcx = t70;

    // 0x1408cb44f: mov r15, rbx
    r15 = v6067;

    // 0x1408cb452: shr r15, 0x20
    r15 = t71;

    // 0x1408cb456: shr r15, cl
    r15 = t72;

    // 0x1408cb459: xor r15, rbx
    r15 = t73;

    // 0x1408cb45c: imul r15, r11
    r15 = t74;

    // 0x1408cb460: xor r15, r9
    r15 = t75;

    // 0x1408cb467: mov rcx, r15
    rcx = v6107;

    // 0x1408cb46a: sub rcx, rdx
    rcx = v6125;

    // 0x1408cb46d: sub rcx, rax
    rcx = v6127;

    // 0x1408cb470: sub rcx, rsi
    rcx = v6135;

    // 0x1408cb473: sub rcx, r10
    rcx = v6143;

    // 0x1408cb476: add rdi, qword ptr [rbp - 0x98]
    rdi = v4060;

    // 0x1408cb47d: add rdi, r10
    rdi = v6159;

    // 0x1408cb497: add rcx, rdx
    rcx = t76;

    // 0x1408cb49e: add rax, rcx
    rax = v6177;

    // 0x1408cb4a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4086;

    // 0x1408cb4ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4127;

    // 0x1408cb4b0: sub rcx, rdx
    rcx = t77;

    // 0x1408cb4bf: or rsi, r13
    rsi = v6241;

    // 0x1408cb4c2: mov rax, rcx
    rax = v6222;

    // 0x1408cb4c5: imul rax, rsi
    rax = v6255;

    // 0x1408cb4c9: mov rdi, rsi
    rdi = v6248;

    // 0x1408cb4d3: add rax, rdx
    rax = t78;

    // 0x1408cb4da: mov rax, rdx
    rax = v6220;

    // 0x1408cb4dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4073;

    // 0x1408cb4e1: sub rax, rsi
    rax = t79;

    // 0x1408cb4e4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5188;

    // 0x1408cb4e8: or rcx, qword ptr [rbp - 0x80]
    rcx = v5053;

    // 0x1408cb4fe: mov rdx, r8
    rdx = v5565;

    // 0x1408cb504: add rsi, rax
    rsi = v6295;

    // 0x1408cb507: sub rcx, rsi
    rcx = t80;

    // 0x1408cb514: add r8, rcx
    r8 = t81;

    // 0x1408cb51c: add rax, r8
    rax = v6366;

    // 0x1408cb525: mov rcx, rdx
    rcx = v6385;

    // 0x1408cb528: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb52c: mov rdx, r12
    rdx = v6395;

    // 0x1408cb532: sub rdx, rsi
    rdx = t82;

    // 0x1408cb535: sub rdx, r8
    rdx = v6406;

    // 0x1408cb538: add r8, rsi
    r8 = v6340;

    // 0x1408cb53e: mov rcx, rax
    rcx = v6430;

    // 0x1408cb546: sub rdx, rcx
    rdx = v6414;

    // 0x1408cb549: sub rax, rcx
    rax = v6430;

    // 0x1408cb54c: add r8, rcx
    r8 = v6422;

    // 0x1408cb55a: sub rax, rdx
    rax = v6452;

    // 0x1408cb55d: add r8, rdx
    r8 = v6460;

    // 0x1408cb568: add r8, rax
    r8 = v6491;

    // 0x1408cb56b: mov rax, qword ptr [rbp - 0x50]
    rax = v4168;

    // 0x1408cb56f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4099;

    // 0x1408cb576: or r13, r14
    r13 = v6032;

    // 0x1408cb57d: add r13, rcx
    r13 = v6524;

    // 0x1408cb584: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3880;

    // 0x1408cb58b: mov rax, qword ptr [rbp - 0x58]
    rax = v4181;

    // 0x1408cb58f: sub rcx, rax
    rcx = v6564;

    // 0x1408cb592: imul rcx, rdi
    rcx = v6568;

    // 0x1408cb596: add rcx, rax
    rcx = v6576;

    // 0x1408cb5a0: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4140;

    // 0x1408cb5a7: or eax, r14d
    rax = t83;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    rsi = t84;

    // 0x1408cb5ae: mov ebx, esi
    rbx = t84;

    // 0x1408cb5bc: and ebx, edx
    rbx = t85;

    // 0x1408cb5c0: mov rcx, r12
    rcx = v6395;

    // 0x1408cb5cb: mov rdx, r14
    rdx = v6601;

    // 0x1408cb5ce: shr rdx, 0x15
    rdx = t86;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    r10 = t87;

    // 0x1408cb5d6: or ecx, edx
    rcx = t88;

    // 0x1408cb5dd: seta r9b
    r9 = t89;

    // 0x1408cb5e5: seta al
    rax = t90;

    // 0x1408cb5eb: add r10d, r9d
    r10 = t91;

    // 0x1408cb5ee: mov r13d, r9d
    r13 = t92;

    // 0x1408cb5f1: mov ebx, r10d
    rbx = t91;

    // 0x1408cb5f4: sub r10d, ecx
    r10 = t93;

    // 0x1408cb5f7: sub r10d, eax
    r10 = t94;

    // 0x1408cb5fa: mov r9d, r10d
    r9 = t94;

    // 0x1408cb5fd: shl r10, 0x15
    r10 = t95;

    // 0x1408cb601: or rsi, r10
    rsi = v6763;

    // 0x1408cb609: and ebx, eax
    rbx = t96;

    // 0x1408cb60b: and r9d, eax
    r9 = t97;

    // 0x1408cb60e: mov r10, r12
    r10 = v6395;

    // 0x1408cb61f: mov r15, r14
    r15 = v6601;

    // 0x1408cb622: shr r15, 0x2a
    r15 = t98;

    // 0x1408cb626: lea eax, [r10 + r15]
    rax = t99;

    // 0x1408cb62a: or r10d, r15d
    r10 = t100;

    // 0x1408cb632: seta r11b
    r11 = t101;

    // 0x1408cb63a: add edx, r13d
    rdx = t102;

    // 0x1408cb645: sete dil
    rdi = t103;

    // 0x1408cb649: mov edx, edi
    rdx = t104;

    // 0x1408cb64b: and edx, r13d
    rdx = t105;

    // 0x1408cb64e: or edx, r11d
    rdx = t106;

    // 0x1408cb657: seta r13b
    r13 = t107;

    // 0x1408cb65b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4334;

    // 0x1408cb65f: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4461;

    // 0x1408cb666: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4735;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    r9 = t108;

    // 0x1408cb675: add ecx, r9d
    rcx = t109;

    // 0x1408cb678: neg ecx
    rcx = t110;

    // 0x1408cb682: sete bl
    rbx = t111;

    // 0x1408cb68f: and rsi, rcx
    rsi = t112;

    // 0x1408cb692: mov ecx, ebx
    rcx = t113;

    // 0x1408cb694: and ecx, r9d
    rcx = t114;

    // 0x1408cb697: or ecx, r13d
    rcx = t115;

    // 0x1408cb69a: add eax, edx
    rax = t116;

    // 0x1408cb69c: mov r9d, eax
    r9 = t116;

    // 0x1408cb6a5: and r9d, r12d
    r9 = t117;

    // 0x1408cb6a8: sub eax, r10d
    rax = t118;

    // 0x1408cb6ab: sub eax, ecx
    rax = t119;

    // 0x1408cb6ad: and r12d, eax
    r12 = t120;

    // 0x1408cb6b4: shl rax, 0x2a
    rax = t121;

    // 0x1408cb6b8: or rsi, rax
    rsi = t122;

    // 0x1408cb6bb: mov r12, qword ptr [rbp - 0x78]
    r12 = v4194;

    // 0x1408cb6c3: shr r14, 0x3f
    r14 = t123;

    // 0x1408cb6c7: mov eax, r14d
    rax = t124;

    // 0x1408cb6ca: xor al, r12b
    rax = t125;

    // 0x1408cb6cd: or r14b, r12b
    r14 = v7084;

    // 0x1408cb6d0: xor r14b, al
    r14 = t126;

    // 0x1408cb6d7: seta r12b
    r12 = t127;

    // 0x1408cb6db: and dil, byte ptr [rbp - 0x40]
    rdi = t128;

    // 0x1408cb6df: or r11b, dil
    r11 = t129;

    // 0x1408cb6e2: add edx, r15d
    rdx = t130;

    // 0x1408cb6eb: sete al
    rax = t131;

    // 0x1408cb6ee: and al, r11b
    rax = t132;

    // 0x1408cb6f1: or al, r12b
    rax = t133;

    // 0x1408cb6f4: xor al, r14b
    rax = t134;

    // 0x1408cb6fb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1408cb702: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6199;

    // 0x1408cb712: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6274;

    // 0x1408cb71b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6545;

    // 0x1408cb724: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6580;

    // 0x1408cb72d: seta dl
    rdx = t135;

    // 0x1408cb730: and bl, byte ptr [rbp - 0x10]
    rbx = t136;

    // 0x1408cb733: or r13b, bl
    r13 = t137;

    // 0x1408cb736: add ecx, r10d
    rcx = t138;

    // 0x1408cb739: neg ecx
    rcx = t139;

    // 0x1408cb741: sete cl
    rcx = t140;

    // 0x1408cb744: and cl, r13b
    rcx = t141;

    // 0x1408cb747: or cl, dl
    rcx = t142;

    // 0x1408cb749: xor cl, al
    rcx = t143;

    // 0x1408cb74b: movzx eax, cl
    rax = t144;

    // 0x1408cb74e: shl rax, 0x3f
    rax = t145;

    // 0x1408cb752: btr rsi, 0x3f
    rsi = t146;

    // 0x1408cb757: or rsi, rax
    rsi = t147;

    // 0x1408cb75a: mov rax, qword ptr [rbp - 0xf0]
    rax = v4114;

    // 0x1408cb761: sub rax, rsi
    rax = t148;

    // 0x1408cb764: imul rax, qword ptr [rbp - 0xa8]
    rax = v7338;

    // 0x1408cb76c: add rax, rsi
    rax = t149;

    // 0x1408cb781: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4840;

    // 0x1408cb79a: mov r11, qword ptr [rbp - 0x28]
    r11 = v5586;

    // 0x1408cb79e: or rdx, r11
    rdx = v7383;

    // 0x1408cb7a1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5659;

    // 0x1408cb7a5: or rdx, rbx
    rdx = v7392;

    // 0x1408cb7a8: or rdx, qword ptr [rbp - 0x68]
    rdx = v6307;

    // 0x1408cb7b6: mov r10, qword ptr [rbp - 0x110]
    r10 = v2792;

    // 0x1408cb7bd: mov rdi, r10
    rdi = v7410;

    // 0x1408cb7da: add r9, rdi
    r9 = v7414;

    // 0x1408cb7e9: add rdi, r10
    rdi = v7438;

    // 0x1408cb7ec: mov r8, qword ptr [rbp - 0x108]
    r8 = v3579;

    // 0x1408cb7f3: lea rdx, [r8 + rdi]
    rdx = v7456;

    // 0x1408cb7fb: add r8, rdi
    r8 = v7460;

    // 0x1408cb7fe: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6032;

    // 0x1408cb809: add r9, rdx
    r9 = v7474;

    // 0x1408cb80c: sub r8, rdx
    r8 = v7464;

    // 0x1408cb80f: mov r15, qword ptr [rbp - 0x30]
    r15 = v6049;

    // 0x1408cb817: add r8, r9
    r8 = v7478;

    // 0x1408cb828: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3880;

    // 0x1408cb82f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4153;

    // 0x1408cb836: sub rdi, rsi
    rdi = t150;

    // 0x1408cb83f: mov r9, rbx
    r9 = v7392;

    // 0x1408cb842: or rdx, rbx
    rdx = v7542;

    // 0x1408cb845: imul rdx, rdi
    rdx = v7532;

    // 0x1408cb849: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4455;

    // 0x1408cb850: sub r8, rsi
    r8 = t151;

    // 0x1408cb853: add rsi, rdx
    rsi = t152;

    // 0x1408cb856: sub r8, rdx
    r8 = t153;

    // 0x1408cb859: sub rdi, rdx
    rdi = t154;

    // 0x1408cb860: add rsi, r8
    rsi = v7572;

    // 0x1408cb863: sub rdi, r8
    rdi = v7588;

    // 0x1408cb86a: add rdi, rsi
    rdi = v7600;

    // 0x1408cb88a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6107;

    // 0x1408cb88e: sub rdi, rdx
    rdi = v7653;

    // 0x1408cb89b: add rdi, rsi
    rdi = t155;

    // 0x1408cb89e: add rdx, qword ptr [rbp - 0x98]
    rdx = v4060;

    // 0x1408cb8b6: add rsi, rdi
    rsi = v7683;

    // 0x1408cb8cb: add rdx, rcx
    rdx = v7714;

    // 0x1408cb8d3: sub rcx, rdx
    rcx = v7379;

    // 0x1408cb8e0: add rsi, rcx
    rsi = v7736;

    // 0x1408cb8e8: sub rcx, rsi
    rcx = v7728;

    // 0x1408cb8f5: add rdi, rcx
    rdi = v7758;

    // 0x1408cb8fc: sub rcx, rdi
    rcx = v7750;

    // 0x1408cb909: add r8, rcx
    r8 = v7780;

    // 0x1408cb910: sub rcx, r8
    rcx = v7772;

    // 0x1408cb91d: add r9, rcx
    r9 = v7802;

    // 0x1408cb924: sub rcx, r9
    rcx = v7794;

    // 0x1408cb92b: add rax, qword ptr [rbp - 0xf8]
    rax = v3838;

    // 0x1408cb932: add rax, rdx
    rax = v7828;

    // 0x1408cb935: add rax, rsi
    rax = v7836;

    // 0x1408cb938: add rax, rdi
    rax = v7844;

    // 0x1408cb93b: add rax, r8
    rax = v7852;

    // 0x1408cb93e: add rax, r9
    rax = v7860;

    // 0x1408cb941: add rax, rcx
    rax = v7868;

    // 0x1408cb95b: pop rbp
    rbp = v2057;

    // 0x140a863d7: mov rbp, rsp
    rbp = v7915;

    // 0x140a863e1: mov rax, qword ptr [r12]
    rax = v7188;

    // 0x140a863ec: mov rax, qword ptr [r12 + 8]
    rax = v6514;

    // 0x140a863f5: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140a863fd: mov r10, qword ptr [r12 + 0x198]
    r10 = v7695;

    // 0x140a8640a: lea ecx, [rsi + rax]
    rcx = t156;

    // 0x140a86412: and ecx, edx
    rcx = t157;

    // 0x140a86414: mov rdx, rsi
    rdx = v7963;

    // 0x140a86417: mov rdi, rsi
    rdi = v7963;

    // 0x140a8641a: shr rdx, 0x1b
    rdx = t158;

    // 0x140a86422: setb sil
    rsi = t159;

    // 0x140a86426: add edx, esi
    rdx = t160;

    // 0x140a86428: mov rax, rdx
    rax = v8011;

    // 0x140a8642b: shl rax, 0x1b
    rax = t161;

    // 0x140a8642f: or rcx, rax
    rcx = t162;

    // 0x140a86432: mov rax, rdi
    rax = v7984;

    // 0x140a86435: mov r15, rdi
    r15 = v7984;

    // 0x140a8643c: shr rax, 0x36
    rax = t163;

    // 0x140a86448: sete dil
    rdi = t164;

    // 0x140a8644c: and edi, esi
    rdi = t165;

    // 0x140a8644e: add edi, eax
    rdi = t166;

    // 0x140a86450: shl rdi, 0x36
    rdi = t167;

    // 0x140a8645e: and rcx, rax
    rcx = t168;

    // 0x140a86461: or rcx, rdi
    rcx = t169;

    // 0x140a86488: mov rax, qword ptr [r12 + 0x48]
    rax = v7225;

    // 0x140a86498: mov rdx, rax
    rdx = v8159;

    // 0x140a8649b: sub rdx, rcx
    rdx = t170;

    // 0x140a864a2: mov r9, qword ptr [r12 + 0x50]
    r9 = v7238;

    // 0x140a864ab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140a864b3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140a864bf: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7350;

    // 0x140a864cb: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7500;

    // 0x140a864da: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140a864e9: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140a864f8: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140a86507: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140a86513: mov r14, qword ptr [r12 + 0x170]
    r14 = v7620;

    // 0x140a8651f: mov r14, qword ptr [r12 + 0x30]
    r14 = v7212;

    // 0x140a86540: mov rcx, rsi
    rcx = v8188;

    // 0x140a86543: mov r14, rsi
    r14 = v8188;

    // 0x140a865cc: mov r11, qword ptr [rbp - 8]
    r11 = v8146;

    // 0x140a86660: mov rsi, rdx
    rsi = v8647;

    // 0x140a8667d: mov rcx, rsi
    rcx = v8655;

    // 0x140a8669f: mov r9, qword ptr [rbp - 0x80]
    r9 = v8190;

    // 0x140a866a3: mov rdx, r9
    rdx = v8721;

    // 0x140a86790: add r8, rcx
    r8 = v8999;

    // 0x140a867c4: add rbx, rcx
    rbx = v9055;

    // 0x140a867f8: add rdx, rcx
    rdx = v9111;

    // 0x140a86819: mov r15, r10
    r15 = v7965;

    // 0x140a8683c: mov r9, rcx
    r9 = v9186;

    // 0x140a86849: mov r13, r11
    r13 = v8489;

    // 0x140a8684c: mov rsi, r11
    rsi = v8489;

    // 0x140a86856: mov rcx, rsi
    rcx = v9209;

    // 0x140a8685d: mov r10, rsi
    r10 = v9209;

    // 0x140a8686b: add r9, rdx
    r9 = v9194;

    // 0x140a86879: mov r14, r10
    r14 = v9268;

    // 0x140a86886: mov rsi, r11
    rsi = v8489;

    // 0x140a86890: mov rcx, rsi
    rcx = v9285;

    // 0x140a86897: mov rax, rsi
    rax = v9285;

    // 0x140a868b2: mov rcx, r11
    rcx = v9323;

    // 0x140a868c0: mov r12, r11
    r12 = v9323;

    // 0x140a868f2: mov r10, r13
    r10 = v9198;

    // 0x140a868fc: mov rcx, r10
    rcx = v9412;

    // 0x140a86903: mov r11, r10
    r11 = v9412;

    // 0x140a86938: mov r11, r15
    r11 = v9156;

    // 0x140a86989: mov rcx, r13
    rcx = v9592;

    // 0x140a86990: mov r12, r13
    r12 = v9592;

    // 0x140a869bc: mov r15, rax
    r15 = v9653;

    // 0x140a869d0: mov r9, qword ptr [rbp - 0x60]
    r9 = v8203;

    // 0x140a869d4: mov r10, r9
    r10 = v9675;

    // 0x140a869d7: xor r10, rdx
    r10 = t171;

    // 0x140a869da: imul r10, rdx
    r10 = t172;

    // 0x140a869de: mov rcx, r10
    rcx = v9686;

    // 0x140a869e1: shr rcx, 0x3c
    rcx = t173;

    // 0x140a869e5: mov rax, r10
    rax = v9686;

    // 0x140a869e8: shr rax, 0x20
    rax = t174;

    // 0x140a869ec: shr rax, cl
    rax = t175;

    // 0x140a869ef: xor rax, r10
    rax = t176;

    // 0x140a869fc: mov r13, r9
    r13 = v9675;

    // 0x140a869ff: xor r13, r12
    r13 = t177;

    // 0x140a86a02: imul r13, r12
    r13 = t178;

    // 0x140a86a06: mov rcx, r13
    rcx = v9733;

    // 0x140a86a09: shr rcx, 0x3c
    rcx = t179;

    // 0x140a86a0d: mov r10, r13
    r10 = v9733;

    // 0x140a86a10: shr r10, 0x20
    r10 = t180;

    // 0x140a86a14: shr r10, cl
    r10 = t181;

    // 0x140a86a17: imul rax, rdx
    rax = t182;

    // 0x140a86a1b: xor r10, r13
    r10 = t183;

    // 0x140a86a1e: imul r10, r12
    r10 = t184;

    // 0x140a86a22: xor r10, rax
    r10 = t185;

    // 0x140a86a2f: mov r12, r9
    r12 = v9675;

    // 0x140a86a32: xor r12, rdx
    r12 = t186;

    // 0x140a86a35: imul r12, rdx
    r12 = t187;

    // 0x140a86a39: mov rcx, r12
    rcx = v9795;

    // 0x140a86a3c: shr rcx, 0x3c
    rcx = t188;

    // 0x140a86a40: mov r13, r12
    r13 = v9795;

    // 0x140a86a43: shr r13, 0x20
    r13 = t189;

    // 0x140a86a47: shr r13, cl
    r13 = t190;

    // 0x140a86a54: xor rcx, r10
    rcx = t191;

    // 0x140a86a57: xor r13, r12
    r13 = t192;

    // 0x140a86a5a: imul r13, rdx
    r13 = t193;

    // 0x140a86a5e: xor r13, rax
    r13 = t194;

    // 0x140a86a6b: xor r10, r13
    r10 = t195;

    // 0x140a86a82: sub rdx, rsi
    rdx = v9873;

    // 0x140a86a89: or r10, rcx
    r10 = t196;

    // 0x140a86aaf: sete bl
    rbx = t197;

    // 0x140a86abc: mov r12, r9
    r12 = v9675;

    // 0x140a86abf: xor r12, r8
    r12 = t198;

    // 0x140a86ac2: imul r12, r8
    r12 = t199;

    // 0x140a86ac6: mov rcx, r12
    rcx = v9926;

    // 0x140a86ac9: shr rcx, 0x3c
    rcx = t200;

    // 0x140a86acd: mov r13, r12
    r13 = v9926;

    // 0x140a86ad0: shr r13, 0x20
    r13 = t201;

    // 0x140a86ad4: shr r13, cl
    r13 = t202;

    // 0x140a86ae1: mov r10, qword ptr [rbp - 0x20]
    r10 = v9119;

    // 0x140a86ae5: mov r11, qword ptr [rbp - 0x18]
    r11 = v9242;

    // 0x140a86aed: xor r13, r12
    r13 = t203;

    // 0x140a86af0: imul r13, r8
    r13 = t204;

    // 0x140a86af7: xor r13, rax
    r13 = t205;

    // 0x140a86b0d: sete r8b
    r8 = t206;

    // 0x140a86b18: mov r10, r8
    r10 = v10013;

    // 0x140a86b25: mov r8, r9
    r8 = v9675;

    // 0x140a86b28: xor r8, rdi
    r8 = t207;

    // 0x140a86b2b: imul r8, rdi
    r8 = t208;

    // 0x140a86b2f: mov rcx, r8
    rcx = v10033;

    // 0x140a86b32: shr rcx, 0x3c
    rcx = t209;

    // 0x140a86b36: mov r9, r8
    r9 = v10033;

    // 0x140a86b39: shr r9, 0x20
    r9 = t210;

    // 0x140a86b3d: shr r9, cl
    r9 = t211;

    // 0x140a86b40: xor r9, r8
    r9 = t212;

    // 0x140a86b43: imul r9, rdi
    r9 = t213;

    // 0x140a86b47: xor r9, rax
    r9 = t214;

    // 0x140a86b4a: sub r9, rsi
    r9 = v10073;

    // 0x140a86b4d: sub r9, rdx
    r9 = v10080;

    // 0x140a86b5a: add rax, r9
    rax = t215;

    // 0x140a86b5d: add rsi, qword ptr [rbp - 0x88]
    rsi = v7937;

    // 0x140a86b64: add rsi, rdx
    rsi = v10106;

    // 0x140a86b78: add rcx, rax
    rcx = v10124;

    // 0x140a86b7f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9156;

    // 0x140a86b8b: mov rax, r15
    rax = v9896;

    // 0x140a86b93: mov rsi, rdx
    rsi = v10155;

    // 0x140a86b9c: mov rdx, r15
    rdx = v9896;

    // 0x140a86ba2: sub rdx, rax
    rdx = v10204;

    // 0x140a86ba9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7950;

    // 0x140a86bad: sub rcx, rax
    rcx = v10223;

    // 0x140a86bb0: add rax, rdx
    rax = v10219;

    // 0x140a86bb3: sub rcx, rdx
    rcx = v10225;

    // 0x140a86bba: add rcx, rax
    rcx = v10233;

    // 0x140a86bce: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9470;

    // 0x140a86bf2: mov rax, qword ptr [rbp - 8]
    rax = v8146;

    // 0x140a86c18: or rax, r10
    rax = v10352;

    // 0x140a86c1b: imul rdi, rax
    rdi = v10331;

    // 0x140a86c1f: mov r9, rax
    r9 = v10359;

    // 0x140a86c3d: mov rax, qword ptr [rbp - 0x10]
    rax = t216;

    // 0x140a86c41: sub rax, rcx
    rax = v10428;

    // 0x140a86c4c: add rdx, rcx
    rdx = v10303;

    // 0x140a86c53: add rax, rdx
    rax = v10453;

    // 0x140a86c5f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8281;

    // 0x140a86c63: lea ecx, [rdi + rax]
    rcx = t217;

    // 0x140a86c6c: and ecx, r12d
    rcx = t218;

    // 0x140a86c6f: mov rdx, rdi
    rdx = v10493;

    // 0x140a86c72: shr rdx, 0x1c
    rdx = t219;

    // 0x140a86c7a: setb sil
    rsi = t220;

    // 0x140a86c7e: add edx, esi
    rdx = t221;

    // 0x140a86c80: mov rax, rdx
    rax = v10535;

    // 0x140a86c83: shl rax, 0x1c
    rax = t222;

    // 0x140a86c87: or rcx, rax
    rcx = t223;

    // 0x140a86c8a: mov rax, rdi
    rax = v10493;

    // 0x140a86c8d: shr rax, 0x38
    rax = t224;

    // 0x140a86c97: sete dl
    rdx = t225;

    // 0x140a86c9a: and sil, dl
    rsi = t226;

    // 0x140a86c9d: add sil, al
    rsi = t227;

    // 0x140a86ca0: movzx eax, sil
    rax = t228;

    // 0x140a86ca4: shl rax, 0x38
    rax = t229;

    // 0x140a86cb2: and rcx, rdx
    rcx = t230;

    // 0x140a86cb5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8307;

    // 0x140a86cbc: sub rcx, rsi
    rcx = v10605;

    // 0x140a86cbf: add rcx, rax
    rcx = t231;

    // 0x140a86cc6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8175;

    // 0x140a86cca: sub rdx, rsi
    rdx = v10634;

    // 0x140a86ccd: sub rdx, rcx
    rdx = v10636;

    // 0x140a86cd4: add rdx, rcx
    rdx = v10630;

    // 0x140a86cd7: add rdx, rsi
    rdx = v10612;

    // 0x140a86ce1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8268;

    // 0x140a86ce5: or eax, ecx
    rax = t232;

    // 0x140a86ce7: lea r8d, [r15 + rcx]
    r8 = t233;

    // 0x140a86ceb: mov rsi, rcx
    rsi = v10685;

    // 0x140a86cee: mov ecx, r8d
    rcx = t233;

    // 0x140a86cf4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7984;

    // 0x140a86cf8: sub rdx, rdi
    rdx = t234;

    // 0x140a86cfb: imul rdx, r9
    rdx = v10712;

    // 0x140a86cff: add rdx, rdi
    rdx = t235;

    // 0x140a86d10: and ecx, eax
    rcx = t236;

    // 0x140a86d1b: mov r13, rsi
    r13 = v10698;

    // 0x140a86d1e: mov rax, rsi
    rax = v10698;

    // 0x140a86d21: shr r13, 0x1b
    r13 = t237;

    // 0x140a86d25: mov rsi, r15
    rsi = v9896;

    // 0x140a86d32: lea edi, [rsi + r13]
    rdi = t238;

    // 0x140a86d36: or esi, r13d
    rsi = t239;

    // 0x140a86d3d: seta bl
    rbx = t240;

    // 0x140a86d46: seta r11b
    r11 = t241;

    // 0x140a86d4a: add edi, ebx
    rdi = t242;

    // 0x140a86d4c: mov ecx, edi
    rcx = t242;

    // 0x140a86d4e: and ecx, r10d
    rcx = t243;

    // 0x140a86d51: sub edi, esi
    rdi = t244;

    // 0x140a86d53: sub edi, r11d
    rdi = t245;

    // 0x140a86d56: and r10d, edi
    r10 = t246;

    // 0x140a86d59: shl rdi, 0x1b
    rdi = t247;

    // 0x140a86d5d: or r8, rdi
    r8 = v10890;

    // 0x140a86d60: mov rdx, rax
    rdx = v10773;

    // 0x140a86d63: shr rdx, 0x36
    rdx = t248;

    // 0x140a86d67: mov rdi, r15
    rdi = v9896;

    // 0x140a86d71: or r14d, edx
    r14 = t249;

    // 0x140a86d79: seta al
    rax = t250;

    // 0x140a86d7c: add r13d, ebx
    r13 = t251;

    // 0x140a86d89: sete r9b
    r9 = t252;

    // 0x140a86d8d: and r9d, ebx
    r9 = t253;

    // 0x140a86d90: or r9d, eax
    r9 = t254;

    // 0x140a86d98: seta al
    rax = t255;

    // 0x140a86d9b: add esi, r11d
    rsi = t256;

    // 0x140a86d9e: neg esi
    rsi = t257;

    // 0x140a86da8: sete cl
    rcx = t258;

    // 0x140a86dab: and ecx, r11d
    rcx = t259;

    // 0x140a86dae: or ecx, eax
    rcx = t260;

    // 0x140a86db0: add ecx, r14d
    rcx = t261;

    // 0x140a86db3: add edi, edx
    rdi = t262;

    // 0x140a86db5: add edi, r9d
    rdi = t263;

    // 0x140a86db8: sub edi, ecx
    rdi = t264;

    // 0x140a86dc4: and r8, rax
    r8 = t265;

    // 0x140a86dc7: shl rdi, 0x36
    rdi = t266;

    // 0x140a86dcb: or r8, rdi
    r8 = t267;

    // 0x140a86dd4: mov rax, r15
    rax = v9896;

    // 0x140a86e1d: or r15, r9
    r15 = v11230;

    // 0x140a86e33: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9156;

    // 0x140a86e5b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7186;

    // 0x140a86e62: mov r9, qword ptr [rbp - 0x20]
    r9 = v10136;

    // 0x140a86e6a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10253;

    // 0x140a86e73: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10472;

    // 0x140a86e7c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10383;

    // 0x140a86e85: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10664;

    // 0x140a86e8e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10724;

    // 0x140a86eb1: or r15, rax
    r15 = v11455;

    // 0x140a86eb4: sub r15, r8
    r15 = t268;

    // 0x140a86eb7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9866;

    // 0x140a86ec2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8203;

    // 0x140a86ec6: sub rcx, r8
    rcx = t269;

    // 0x140a86ec9: sub rcx, r15
    rcx = v11485;

    // 0x140a86ecc: mov r11, qword ptr [rbp - 0x18]
    r11 = v10020;

    // 0x140a86ed4: add rcx, r15
    rcx = v11479;

    // 0x140a86ed7: add rcx, r8
    rcx = v11109;

    // 0x140a86eec: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8216;

    // 0x140a86ef3: mov rcx, rsi
    rcx = v11536;

    // 0x140a86efa: add rcx, qword ptr [rbp - 0xd0]
    rcx = v8655;

    // 0x140a86f1a: add rdx, rcx
    rdx = v11569;

    // 0x140a86f1d: sub rax, rcx
    rax = v11565;

    // 0x140a86f24: add rax, rdx
    rax = v11573;

    // 0x140a86f2f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8331;

    // 0x140a86f33: mov rax, qword ptr [rbp - 0xf0]
    rax = v8229;

    // 0x140a86f3a: sub rax, rcx
    rax = t270;

    // 0x140a86f3d: sub rax, qword ptr [rbp - 0xd8]
    rax = t271;

    // 0x140a86f44: mov rdx, rax
    rdx = v11624;

    // 0x140a86f51: add rax, rdx
    rax = t272;

    // 0x140a86f54: mov r10, qword ptr [rbp - 0x28]
    r10 = v10359;

    // 0x140a86f58: imul rax, r10
    rax = v11636;

    // 0x140a86f5c: add rax, qword ptr [rbp - 0xe0]
    rax = t273;

    // 0x140a86f78: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8242;

    // 0x140a86f7f: sub rsi, rcx
    rsi = t274;

    // 0x140a86f82: mov rdx, rcx
    rdx = v11612;

    // 0x140a86f85: sub rsi, rax
    rsi = t275;

    // 0x140a86f92: add rcx, rsi
    rcx = t276;

    // 0x140a86fa5: imul rcx, r10
    rcx = v11700;

    // 0x140a86fa9: add rdx, rcx
    rdx = t277;

    // 0x140a86fb4: mov rax, qword ptr [rbp - 0xb8]
    rax = v9503;

    // 0x140a86fbb: add rax, qword ptr [rbp - 0xe8]
    rax = t278;

    // 0x140a86fc2: sub rax, qword ptr [rbp - 0x38]
    rax = v11751;

    // 0x140a86fc6: mov rsi, r11
    rsi = v11501;

    // 0x140a86fcd: add rax, qword ptr [rbp - 8]
    rax = v10453;

    // 0x140a86fe6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8268;

    // 0x140a86fea: sub rdx, rax
    rdx = t279;

    // 0x140a86ff7: add rcx, rdx
    rcx = t280;

    // 0x140a86ffa: imul rcx, r10
    rcx = v11813;

    // 0x140a8700b: add rdx, rcx
    rdx = t281;

    // 0x140a87016: mov rax, qword ptr [rbp - 0x70]
    rax = v8281;

    // 0x140a8701a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9900;

    // 0x140a87021: sub rax, rcx
    rax = v11854;

    // 0x140a87028: add rax, rcx
    rax = v11856;

    // 0x140a8705d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9653;

    // 0x140a87068: or rsi, rdi
    rsi = v11477;

    // 0x140a87083: add rdx, rcx
    rdx = v11939;

    // 0x140a8708a: add rax, qword ptr [rbp - 0x80]
    rax = v8190;

    // 0x140a8708e: add rax, rdx
    rax = v11953;

    // 0x140a870a8: pop rbp
    rbp = v7910;

    // 0x140419124: mov rsp, r12
    rsp = v11356;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11371;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11384;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11397;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11410;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11423;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11515;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11593;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11650;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11730;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11773;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11835;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11870;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12019;

    // 0x14014ff7b: mov rax, rcx
    rax = v12013;

    // 0x14014ff88: mov r10, rsi
    r10 = v12147;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12155;

    // 0x14014ff96: mov rcx, r10
    rcx = v12155;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12069;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v12043;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v12211;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v12274;

    // 0x140097d94: mov rax, rcx
    rax = v12251;

    // 0x140097da1: mov r10, rcx
    r10 = v12251;

    // 0x140097da8: mov rsi, r10
    rsi = v12332;

    // 0x140097daf: mov rcx, r10
    rcx = v12332;

    // 0x140097db6: shr rsi, cl
    rsi = v12338;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v12387;

    // 0x140097e1c: mov rax, r10
    rax = v12424;

    // 0x140097e1f: mul r9
    rax = v12324;
    rdx = t282;

    // 0x140097e22: div r8
    rax = t283;
    rdx = t284;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x14049281a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141be3256: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141be3267: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408ca9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408ca9f6: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1408caa07: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x651bd2e7651ffc13;

    // 0x1408caa1a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x651bd2e7651ffc14;

    // 0x1408caa20: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2838;

    // 0x1408caa36: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x1408caa8f: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1408caac9: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408caacf: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x165797;

    // 0x1408caaf2: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1408cab32: cmp qword ptr [rbp - 0x20], r9
    *(bytes<0>*)<sym> = v2862;

    // 0x1408cab39: cmp rax, r9
    *(bytes<0>*)<sym> = v2946;

    // 0x1408cab4d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xf68d3;

    // 0x1408cab69: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cab76: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cabcd: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfff49373;

    // 0x1408cabe3: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cabfe: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cac1a: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v3579;

    // 0x1408cac3b: lea ecx, [r8 + rdi]
    *(bytes<0>*)<sym> = t369;

    // 0x1408cac44: and ecx, esi
    *(bytes<0>*)<sym> = t370;

    // 0x1408cac4f: cmp ecx, edi
    *(bytes<0>*)<sym> = t371;

    // 0x1408cac54: add esi, edx
    *(bytes<0>*)<sym> = t372;

    // 0x1408cac63: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t373;
    *(uint8_t*)0x7fff001fedfe = t374;
    *(uint8_t*)0x7fff001fedfd = t375;
    *(uint8_t*)0x7fff001fedfc = t376;
    *(uint8_t*)0x7fff001fedfb = t377;
    *(uint8_t*)0x7fff001fedfa = t378;
    *(uint8_t*)0x7fff001fedf9 = t379;
    *(uint64_t*)0x7fff001fedf8 = v3530;

    // 0x1408cac6e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t380;

    // 0x1408cac78: and r9d, edx
    *(bytes<0>*)<sym> = t381;

    // 0x1408cac7b: add r9d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x1408cac7e: or esi, r9d
    *(bytes<0>*)<sym> = t383;

    // 0x1408cac92: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t384;

    // 0x1408caca0: movzx edx, dl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x1408cad01: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x73447692ad9c263b;

    // 0x1408cad15: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x73447692ad9c263c;

    // 0x1408cad1f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3921;

    // 0x1408cad30: cmp r11, r10
    *(bytes<0>*)<sym> = 0xc92196db08287d9a;

    // 0x1408cad37: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3953;

    // 0x1408cad45: cmp r11, r10
    *(bytes<0>*)<sym> = 0xc92196db08287d99;

    // 0x1408cad69: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3838;

    // 0x1408cad70: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = v3880;

    // 0x1408cad91: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4060;

    // 0x1408cad9c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v4073;

    // 0x1408cada4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v4086;

    // 0x1408cadac: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4099;

    // 0x1408cadbe: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t408;
    *(uint8_t*)0x7fff001fed46 = t409;
    *(uint8_t*)0x7fff001fed45 = t410;
    *(uint8_t*)0x7fff001fed44 = t411;
    *(uint8_t*)0x7fff001fed43 = t412;
    *(uint8_t*)0x7fff001fed42 = t413;
    *(uint8_t*)0x7fff001fed41 = t414;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x1408cadcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t415;
    *(uint8_t*)0x7fff001fedf6 = t416;
    *(uint8_t*)0x7fff001fedf5 = t417;
    *(uint8_t*)0x7fff001fedf4 = t418;
    *(uint8_t*)0x7fff001fedf3 = t419;
    *(uint8_t*)0x7fff001fedf2 = t420;
    *(uint8_t*)0x7fff001fedf1 = t421;
    *(uint64_t*)0x7fff001fedf0 = v4127;

    // 0x1408cadd7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t422;
    *(uint8_t*)0x7fff001fed56 = t423;
    *(uint8_t*)0x7fff001fed55 = t424;
    *(uint8_t*)0x7fff001fed54 = t425;
    *(uint8_t*)0x7fff001fed53 = t426;
    *(uint8_t*)0x7fff001fed52 = t427;
    *(uint8_t*)0x7fff001fed51 = t428;
    *(uint64_t*)0x7fff001fed50 = v4140;

    // 0x1408cade5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t429;
    *(uint8_t*)0x7fff001fed36 = t430;
    *(uint8_t*)0x7fff001fed35 = t431;
    *(uint8_t*)0x7fff001fed34 = t432;
    *(uint8_t*)0x7fff001fed33 = t433;
    *(uint8_t*)0x7fff001fed32 = t434;
    *(uint8_t*)0x7fff001fed31 = t435;
    *(uint64_t*)0x7fff001fed30 = v4153;

    // 0x1408cadf7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4168;

    // 0x1408cadff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4181;

    // 0x1408cae07: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4194;

    // 0x1408cae7b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4334;

    // 0x1408caee3: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4461;

    // 0x1408cafd5: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4735;

    // 0x1408cb01e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc5dc85bbafcc3507;

    // 0x1408cb02c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4840;

    // 0x1408cb0e8: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5053;

    // 0x1408cb110: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v4455;

    // 0x1408cb149: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1ccb222801dd9020;

    // 0x1408cb15e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5188;

    // 0x1408cb2ac: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5586;

    // 0x1408cb2e9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5659;

    // 0x1408cb2f7: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5690;

    // 0x1408cb463: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t436;
    *(uint8_t*)0x7fff001fedfe = t437;
    *(uint8_t*)0x7fff001fedfd = t438;
    *(uint8_t*)0x7fff001fedfc = t439;
    *(uint8_t*)0x7fff001fedfb = t440;
    *(uint8_t*)0x7fff001fedfa = t441;
    *(uint8_t*)0x7fff001fedf9 = t442;
    *(uint64_t*)0x7fff001fedf8 = v6107;

    // 0x1408cb4a1: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6199;

    // 0x1408cb4cc: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6248;

    // 0x1408cb4d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v6274;

    // 0x1408cb4ec: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6307;

    // 0x1408cb54f: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v6032;

    // 0x1408cb560: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6049;

    // 0x1408cb580: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v6545;

    // 0x1408cb599: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t450;
    *(uint8_t*)0x7fff001fedde = t451;
    *(uint8_t*)0x7fff001feddd = t452;
    *(uint8_t*)0x7fff001feddc = t453;
    *(uint8_t*)0x7fff001feddb = t454;
    *(uint8_t*)0x7fff001fedda = t455;
    *(uint8_t*)0x7fff001fedd9 = t456;
    *(uint64_t*)0x7fff001fedd8 = v6580;

    // 0x1408cb5a7: or eax, r14d
    *(bytes<0>*)<sym> = t457;

    // 0x1408cb5aa: lea esi, [r12 + r14]
    *(bytes<0>*)<sym> = t457;

    // 0x1408cb5bc: and ebx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1408cb5d2: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t459;

    // 0x1408cb5d6: or ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1408cb5db: cmp eax, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x1408cb5e3: cmp esi, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x1408cb5e8: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t461;

    // 0x1408cb5eb: add r10d, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x1408cb5ee: mov r13d, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x1408cb5f4: sub r10d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1408cb5f7: sub r10d, eax
    *(bytes<0>*)<sym> = t465;

    // 0x1408cb609: and ebx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x1408cb60b: and r9d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1408cb61b: mov dword ptr [rbp - 0x48], r11d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1408cb626: lea eax, [r10 + r15]
    *(bytes<0>*)<sym> = t468;

    // 0x1408cb62a: or r10d, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x1408cb630: cmp edi, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1408cb636: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = v6738;

    // 0x1408cb63a: add edx, r13d
    *(bytes<0>*)<sym> = t470;

    // 0x1408cb63f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t471;

    // 0x1408cb649: mov edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1408cb64b: and edx, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x1408cb64e: or edx, r11d
    *(bytes<0>*)<sym> = t474;

    // 0x1408cb654: cmp r9d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1408cb66d: mov qword ptr [r12 + r9], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6927;

    // 0x1408cb671: mov r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t461;

    // 0x1408cb675: add ecx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1408cb678: neg ecx
    *(bytes<0>*)<sym> = t477;

    // 0x1408cb67c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t478;

    // 0x1408cb692: mov ecx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1408cb694: and ecx, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x1408cb697: or ecx, r13d
    *(bytes<0>*)<sym> = t481;

    // 0x1408cb69a: add eax, edx
    *(bytes<0>*)<sym> = t482;

    // 0x1408cb6a5: and r9d, r12d
    *(bytes<0>*)<sym> = t483;

    // 0x1408cb6a8: sub eax, r10d
    *(bytes<0>*)<sym> = t484;

    // 0x1408cb6ab: sub eax, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x1408cb6ad: and r12d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1408cb6b0: mov dword ptr [rbp - 0x60], r12d
    *(uint8_t*)0x7fff001fedd3 = t487;
    *(uint8_t*)0x7fff001fedd2 = t488;
    *(uint8_t*)0x7fff001fedd1 = t489;
    *(uint32_t*)0x7fff001fedd0 = v7046;

    // 0x1408cb6c7: mov eax, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x1408cb6d3: cmp dword ptr [rbp - 0x48], r9d
    *(bytes<0>*)<sym> = t491;

    // 0x1408cb6e2: add edx, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x1408cb6e5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t493;

    // 0x1408cb6f7: cmp dword ptr [rbp - 0x60], r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1408cb709: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v7188;

    // 0x1408cb70d: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v6514;

    // 0x1408cb716: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v7212;

    // 0x1408cb71f: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v7225;

    // 0x1408cb728: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t509;
    *(uint8_t*)0x7fff001fee96 = t510;
    *(uint8_t*)0x7fff001fee95 = t511;
    *(uint8_t*)0x7fff001fee94 = t512;
    *(uint8_t*)0x7fff001fee93 = t513;
    *(uint8_t*)0x7fff001fee92 = t514;
    *(uint8_t*)0x7fff001fee91 = t515;
    *(uint64_t*)0x7fff001fee90 = v7238;

    // 0x1408cb736: add ecx, r10d
    *(bytes<0>*)<sym> = t516;

    // 0x1408cb739: neg ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1408cb73b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t518;

    // 0x1408cb74b: movzx eax, cl
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1408cb76f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t521;
    *(uint8_t*)0x7fff001fef2e = t522;
    *(uint8_t*)0x7fff001fef2d = t523;
    *(uint8_t*)0x7fff001fef2c = t524;
    *(uint8_t*)0x7fff001fef2b = t525;
    *(uint8_t*)0x7fff001fef2a = t526;
    *(uint8_t*)0x7fff001fef29 = t527;
    *(uint64_t*)0x7fff001fef28 = v7350;

    // 0x1408cb81a: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v7500;

    // 0x1408cb86d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t528;
    *(uint8_t*)0x7fff001fefb6 = t529;
    *(uint8_t*)0x7fff001fefb5 = t530;
    *(uint8_t*)0x7fff001fefb4 = t531;
    *(uint8_t*)0x7fff001fefb3 = t532;
    *(uint8_t*)0x7fff001fefb2 = t533;
    *(uint8_t*)0x7fff001fefb1 = t534;
    *(uint64_t*)0x7fff001fefb0 = v7620;

    // 0x1408cb8b9: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7695;

    // 0x140a863d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t535;
    *(uint8_t*)0x7fff001fee36 = t536;
    *(uint8_t*)0x7fff001fee35 = t537;
    *(uint8_t*)0x7fff001fee34 = t538;
    *(uint8_t*)0x7fff001fee33 = t539;
    *(uint8_t*)0x7fff001fee32 = t540;
    *(uint8_t*)0x7fff001fee31 = t541;
    *(uint64_t*)0x7fff001fee30 = v7910;

    // 0x140a863e5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0xec;
    *(uint8_t*)0x7fff001fedad = 0x28;
    *(uint8_t*)0x7fff001fedac = 0x5c;
    *(uint8_t*)0x7fff001fedab = 0x4f;
    *(uint8_t*)0x7fff001fedaa = 0x99;
    *(uint8_t*)0x7fff001feda9 = 0xd9;
    *(uint64_t*)0x7fff001feda8 = v7937;

    // 0x140a863f1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t542;
    *(uint8_t*)0x7fff001fede6 = t543;
    *(uint8_t*)0x7fff001fede5 = t544;
    *(uint8_t*)0x7fff001fede4 = t545;
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint64_t*)0x7fff001fede0 = v7950;

    // 0x140a8640a: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t549;

    // 0x140a86412: and ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x140a86420: cmp ecx, eax
    *(bytes<0>*)<sym> = t551;

    // 0x140a86426: add edx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x140a86438: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t553;
    *(uint8_t*)0x7fff001fedee = t554;
    *(uint8_t*)0x7fff001feded = t555;
    *(uint8_t*)0x7fff001fedec = t556;
    *(uint8_t*)0x7fff001fedeb = t557;
    *(uint8_t*)0x7fff001fedea = t558;
    *(uint8_t*)0x7fff001fede9 = t559;
    *(uint64_t*)0x7fff001fede8 = v7984;

    // 0x140a86442: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t560;

    // 0x140a8644c: and edi, esi
    *(bytes<0>*)<sym> = t561;

    // 0x140a8644e: add edi, eax
    *(bytes<0>*)<sym> = t562;

    // 0x140a8646e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf15ee932534880b7;

    // 0x140a86481: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf15ee932534880b8;

    // 0x140a8648d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8146;

    // 0x140a864a7: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t563;
    *(uint8_t*)0x7fff001fedf6 = t564;
    *(uint8_t*)0x7fff001fedf5 = t565;
    *(uint8_t*)0x7fff001fedf4 = t566;
    *(uint8_t*)0x7fff001fedf3 = t567;
    *(uint8_t*)0x7fff001fedf2 = t568;
    *(uint8_t*)0x7fff001fedf1 = t569;
    *(uint64_t*)0x7fff001fedf0 = v8175;

    // 0x140a864bb: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v8190;

    // 0x140a864c7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t570;
    *(uint8_t*)0x7fff001fedd6 = t571;
    *(uint8_t*)0x7fff001fedd5 = t572;
    *(uint8_t*)0x7fff001fedd4 = t573;
    *(uint8_t*)0x7fff001fedd3 = t574;
    *(uint8_t*)0x7fff001fedd2 = t575;
    *(uint8_t*)0x7fff001fedd1 = t576;
    *(uint64_t*)0x7fff001fedd0 = v8203;

    // 0x140a864d3: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8216;

    // 0x140a864e2: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t577;
    *(uint8_t*)0x7fff001fed46 = t578;
    *(uint8_t*)0x7fff001fed45 = t579;
    *(uint8_t*)0x7fff001fed44 = t580;
    *(uint8_t*)0x7fff001fed43 = t581;
    *(uint8_t*)0x7fff001fed42 = t582;
    *(uint8_t*)0x7fff001fed41 = t583;
    *(uint64_t*)0x7fff001fed40 = v8229;

    // 0x140a864f1: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t584;
    *(uint8_t*)0x7fff001fed36 = t585;
    *(uint8_t*)0x7fff001fed35 = t586;
    *(uint8_t*)0x7fff001fed34 = t587;
    *(uint8_t*)0x7fff001fed33 = t588;
    *(uint8_t*)0x7fff001fed32 = t589;
    *(uint8_t*)0x7fff001fed31 = t590;
    *(uint64_t*)0x7fff001fed30 = v8242;

    // 0x140a86500: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t591;
    *(uint8_t*)0x7fff001fed4e = t592;
    *(uint8_t*)0x7fff001fed4d = t593;
    *(uint8_t*)0x7fff001fed4c = t594;
    *(uint8_t*)0x7fff001fed4b = t595;
    *(uint8_t*)0x7fff001fed4a = t596;
    *(uint8_t*)0x7fff001fed49 = t597;
    *(uint64_t*)0x7fff001fed48 = v8255;

    // 0x140a8650f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t598;
    *(uint8_t*)0x7fff001fedce = t599;
    *(uint8_t*)0x7fff001fedcd = t600;
    *(uint8_t*)0x7fff001fedcc = t601;
    *(uint8_t*)0x7fff001fedcb = t602;
    *(uint8_t*)0x7fff001fedca = t603;
    *(uint8_t*)0x7fff001fedc9 = t604;
    *(uint64_t*)0x7fff001fedc8 = v8268;

    // 0x140a8651b: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t605;
    *(uint8_t*)0x7fff001fedc6 = t606;
    *(uint8_t*)0x7fff001fedc5 = t607;
    *(uint8_t*)0x7fff001fedc4 = t608;
    *(uint8_t*)0x7fff001fedc3 = t609;
    *(uint8_t*)0x7fff001fedc2 = t610;
    *(uint8_t*)0x7fff001fedc1 = t611;
    *(uint64_t*)0x7fff001fedc0 = v8281;

    // 0x140a86524: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t612;
    *(uint8_t*)0x7fff001fee26 = t613;
    *(uint8_t*)0x7fff001fee25 = t614;
    *(uint8_t*)0x7fff001fee24 = t615;
    *(uint8_t*)0x7fff001fee23 = t616;
    *(uint8_t*)0x7fff001fee22 = t617;
    *(uint8_t*)0x7fff001fee21 = t618;
    *(uint64_t*)0x7fff001fee20 = v8294;

    // 0x140a8652c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8307;

    // 0x140a8655d: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v8242;

    // 0x140a86582: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed2f = t577;
    *(uint8_t*)0x7fff001fed2e = t578;
    *(uint8_t*)0x7fff001fed2d = t579;
    *(uint8_t*)0x7fff001fed2c = t580;
    *(uint8_t*)0x7fff001fed2b = t581;
    *(uint8_t*)0x7fff001fed2a = t582;
    *(uint8_t*)0x7fff001fed29 = t583;
    *(uint64_t*)0x7fff001fed28 = v8229;

    // 0x140a865a7: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed2f = t563;
    *(uint8_t*)0x7fff001fed2e = t564;
    *(uint8_t*)0x7fff001fed2d = t565;
    *(uint8_t*)0x7fff001fed2c = t566;
    *(uint8_t*)0x7fff001fed2b = t567;
    *(uint8_t*)0x7fff001fed2a = t568;
    *(uint8_t*)0x7fff001fed29 = t569;
    *(uint64_t*)0x7fff001fed28 = v8175;

    // 0x140a865d0: mov qword ptr [rsi + rax], r11
    *(uint64_t*)0x7fff001fed28 = v8489;

    // 0x140a865f5: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fed2f = t619;
    *(uint8_t*)0x7fff001fed2e = t620;
    *(uint8_t*)0x7fff001fed2d = t621;
    *(uint8_t*)0x7fff001fed2c = t622;
    *(uint8_t*)0x7fff001fed2b = t623;
    *(uint8_t*)0x7fff001fed2a = t624;
    *(uint8_t*)0x7fff001fed29 = t625;
    *(uint64_t*)0x7fff001fed28 = v8037;

    // 0x140a8661a: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fed2f = t598;
    *(uint8_t*)0x7fff001fed2e = t599;
    *(uint8_t*)0x7fff001fed2d = t600;
    *(uint8_t*)0x7fff001fed2c = t601;
    *(uint8_t*)0x7fff001fed2b = t602;
    *(uint8_t*)0x7fff001fed2a = t603;
    *(uint8_t*)0x7fff001fed29 = t604;
    *(uint64_t*)0x7fff001fed28 = v8268;

    // 0x140a8663f: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed2f = t591;
    *(uint8_t*)0x7fff001fed2e = t592;
    *(uint8_t*)0x7fff001fed2d = t593;
    *(uint8_t*)0x7fff001fed2c = t594;
    *(uint8_t*)0x7fff001fed2b = t595;
    *(uint8_t*)0x7fff001fed2a = t596;
    *(uint8_t*)0x7fff001fed29 = t597;
    *(uint64_t*)0x7fff001fed28 = v8255;

    // 0x140a86680: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x18;
    *(uint8_t*)0x7fff001fed66 = 0xf0;
    *(uint8_t*)0x7fff001fed65 = 0x51;
    *(uint8_t*)0x7fff001fed64 = 0x14;
    *(uint8_t*)0x7fff001fed63 = 0x28;
    *(uint8_t*)0x7fff001fed62 = 0x9d;
    *(uint8_t*)0x7fff001fed61 = 0x2f;
    *(uint64_t*)0x7fff001fed60 = v8655;

    // 0x140a8668e: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed28 = v8668;

    // 0x140a866bd: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed28 = v8655;

    // 0x140a866e8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x8b;
    *(uint8_t*)0x7fff001fed5d = 0x99;
    *(uint8_t*)0x7fff001fed5c = 0x9e;
    *(uint8_t*)0x7fff001fed5b = 0x24;
    *(uint8_t*)0x7fff001fed5a = 0x3d;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v8787;

    // 0x140a866ff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xe6;
    *(uint8_t*)0x7fff001fed56 = 0xf0;
    *(uint8_t*)0x7fff001fed55 = 0x72;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0xd6;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0x33;
    *(uint64_t*)0x7fff001fed50 = v8815;

    // 0x140a8670d: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed28 = v8777;

    // 0x140a86738: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8878;

    // 0x140a86749: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v8331;

    // 0x140a86750: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8917;

    // 0x140a8675b: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed2f = 0x67;
    *(uint8_t*)0x7fff001fed2e = 0x10;
    *(uint8_t*)0x7fff001fed2d = 0x1;
    *(uint8_t*)0x7fff001fed2c = 0x2c;
    *(uint8_t*)0x7fff001fed2b = 0xcd;
    *(uint8_t*)0x7fff001fed2a = 0x9c;
    *(uint8_t*)0x7fff001fed29 = 0xe7;
    *(uint64_t*)0x7fff001fed28 = v8868;

    // 0x140a867fb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9119;

    // 0x140a8686e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9242;

    // 0x140a868b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v7186;

    // 0x140a86931: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xb3;
    *(uint8_t*)0x7fff001feda6 = 0x53;
    *(uint8_t*)0x7fff001feda5 = 0x1b;
    *(uint8_t*)0x7fff001feda4 = 0xfa;
    *(uint8_t*)0x7fff001feda3 = 0x8d;
    *(uint8_t*)0x7fff001feda2 = 0xc8;
    *(uint8_t*)0x7fff001feda1 = 0x69;
    *(uint64_t*)0x7fff001feda0 = v9470;

    // 0x140a8693b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x41;
    *(uint8_t*)0x7fff001fedde = 0x41;
    *(uint8_t*)0x7fff001feddd = 0x62;
    *(uint8_t*)0x7fff001feddc = 0x89;
    *(uint8_t*)0x7fff001feddb = 0x8;
    *(uint8_t*)0x7fff001fedda = 0x99;
    *(uint8_t*)0x7fff001fedd9 = 0x21;
    *(uint64_t*)0x7fff001fedd8 = v9156;

    // 0x140a8694c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x91;
    *(uint8_t*)0x7fff001fed7e = 0xf1;
    *(uint8_t*)0x7fff001fed7d = 0x9;
    *(uint8_t*)0x7fff001fed7c = 0xae;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0x8f;
    *(uint8_t*)0x7fff001fed79 = 0xef;
    *(uint64_t*)0x7fff001fed78 = v9503;

    // 0x140a86953: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t626;
    *(uint8_t*)0x7fff001fee26 = t627;
    *(uint8_t*)0x7fff001fee25 = t628;
    *(uint8_t*)0x7fff001fee24 = t629;
    *(uint8_t*)0x7fff001fee23 = t630;
    *(uint8_t*)0x7fff001fee22 = t631;
    *(uint8_t*)0x7fff001fee21 = t632;
    *(uint64_t*)0x7fff001fee20 = t216;

    // 0x140a8695a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x96;
    *(uint8_t*)0x7fff001fed6e = 0x60;
    *(uint8_t*)0x7fff001fed6d = 0x3b;
    *(uint8_t*)0x7fff001fed6c = 0x2c;
    *(uint8_t*)0x7fff001fed6b = 0xd8;
    *(uint8_t*)0x7fff001fed6a = 0xec;
    *(uint8_t*)0x7fff001fed69 = 0x9d;
    *(uint64_t*)0x7fff001fed68 = v9539;

    // 0x140a869ae: cmp r12, rax
    *(bytes<0>*)<sym> = 0x637182d041b5aee3;

    // 0x140a869bf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9653;

    // 0x140a86aa8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9900;

    // 0x140a86ae9: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9959;

    // 0x140a86b04: cmp r13, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x140a86b7b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x70;
    *(uint8_t*)0x7fff001fee16 = 0xdc;
    *(uint8_t*)0x7fff001fee15 = 0xdb;
    *(uint8_t*)0x7fff001fee14 = 0x1b;
    *(uint8_t*)0x7fff001fee13 = 0xfa;
    *(uint8_t*)0x7fff001fee12 = 0x77;
    *(uint8_t*)0x7fff001fee11 = 0x1f;
    *(uint64_t*)0x7fff001fee10 = v10136;

    // 0x140a86bbd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10253;

    // 0x140a86c22: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10359;

    // 0x140a86c2a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v10383;

    // 0x140a86c32: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10402;

    // 0x140a86c36: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9866;

    // 0x140a86c48: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10020;

    // 0x140a86c4f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x6e;
    *(uint8_t*)0x7fff001fee2e = 0xe;
    *(uint8_t*)0x7fff001fee2d = 0xf6;
    *(uint8_t*)0x7fff001fee2c = 0x51;
    *(uint8_t*)0x7fff001fee2b = 0x5c;
    *(uint8_t*)0x7fff001fee2a = 0x70;
    *(uint8_t*)0x7fff001fee29 = 0x10;
    *(uint64_t*)0x7fff001fee28 = v10453;

    // 0x140a86c56: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x6e;
    *(uint8_t*)0x7fff001fee26 = 0xe;
    *(uint8_t*)0x7fff001fee25 = 0xf6;
    *(uint8_t*)0x7fff001fee24 = 0x51;
    *(uint8_t*)0x7fff001fee23 = 0x5c;
    *(uint8_t*)0x7fff001fee22 = 0x70;
    *(uint8_t*)0x7fff001fee21 = 0x10;
    *(uint64_t*)0x7fff001fee20 = v10472;

    // 0x140a86c63: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t634;

    // 0x140a86c6c: and ecx, r12d
    *(bytes<0>*)<sym> = t635;

    // 0x140a86c78: cmp ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x140a86c7e: add edx, esi
    *(bytes<0>*)<sym> = t637;

    // 0x140a86c91: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t638;

    // 0x140a86ca0: movzx eax, sil
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x140a86cda: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10664;

    // 0x140a86ce5: or eax, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x140a86ce7: lea r8d, [r15 + rcx]
    *(bytes<0>*)<sym> = t641;

    // 0x140a86d02: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t642;
    *(uint8_t*)0x7fff001fedee = t643;
    *(uint8_t*)0x7fff001feded = t644;
    *(uint8_t*)0x7fff001fedec = t645;
    *(uint8_t*)0x7fff001fedeb = t646;
    *(uint8_t*)0x7fff001fedea = t647;
    *(uint8_t*)0x7fff001fede9 = t648;
    *(uint64_t*)0x7fff001fede8 = v10724;

    // 0x140a86d10: and ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x140a86d32: lea edi, [rsi + r13]
    *(bytes<0>*)<sym> = t650;

    // 0x140a86d36: or esi, r13d
    *(bytes<0>*)<sym> = t650;

    // 0x140a86d3b: cmp edx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x140a86d43: cmp r8d, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x140a86d4a: add edi, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x140a86d4e: and ecx, r10d
    *(bytes<0>*)<sym> = t653;

    // 0x140a86d51: sub edi, esi
    *(bytes<0>*)<sym> = t654;

    // 0x140a86d53: sub edi, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x140a86d56: and r10d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x140a86d71: or r14d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140a86d76: cmp r9d, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x140a86d7c: add r13d, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x140a86d82: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t660;

    // 0x140a86d8d: and r9d, ebx
    *(bytes<0>*)<sym> = t661;

    // 0x140a86d90: or r9d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x140a86d95: cmp r10d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x140a86d9b: add esi, r11d
    *(bytes<0>*)<sym> = t664;

    // 0x140a86d9e: neg esi
    *(bytes<0>*)<sym> = t665;

    // 0x140a86da2: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t666;

    // 0x140a86dab: and ecx, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x140a86dae: or ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x140a86db0: add ecx, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x140a86db3: add edi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140a86db5: add edi, r9d
    *(bytes<0>*)<sym> = t670;

    // 0x140a86db8: sub edi, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x140a86ded: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86df7: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x140a86e20: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86e25: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a86e44: test edi, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x140a86e50: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x140a86e66: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x70;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0xfa;
    *(uint8_t*)0x7fff001fee42 = 0x77;
    *(uint8_t*)0x7fff001fee41 = 0x1f;
    *(uint64_t*)0x7fff001fee40 = v11358;

    // 0x140a86e6e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11371;

    // 0x140a86e77: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x6e;
    *(uint8_t*)0x7fff001fee76 = 0xe;
    *(uint8_t*)0x7fff001fee75 = 0xf6;
    *(uint8_t*)0x7fff001fee74 = 0x51;
    *(uint8_t*)0x7fff001fee73 = 0x5c;
    *(uint8_t*)0x7fff001fee72 = 0x70;
    *(uint8_t*)0x7fff001fee71 = 0x10;
    *(uint64_t*)0x7fff001fee70 = v11384;

    // 0x140a86e80: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11397;

    // 0x140a86e89: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11410;

    // 0x140a86e92: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t672;
    *(uint8_t*)0x7fff001feece = t673;
    *(uint8_t*)0x7fff001feecd = t674;
    *(uint8_t*)0x7fff001feecc = t675;
    *(uint8_t*)0x7fff001feecb = t676;
    *(uint8_t*)0x7fff001feeca = t677;
    *(uint8_t*)0x7fff001feec9 = t678;
    *(uint64_t*)0x7fff001feec8 = v11423;

    // 0x140a86eda: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v11515;

    // 0x140a86f27: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11593;

    // 0x140a86f63: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t686;
    *(uint8_t*)0x7fff001fef46 = t687;
    *(uint8_t*)0x7fff001fef45 = t688;
    *(uint8_t*)0x7fff001fef44 = t689;
    *(uint8_t*)0x7fff001fef43 = t690;
    *(uint8_t*)0x7fff001fef42 = t691;
    *(uint8_t*)0x7fff001fef41 = t692;
    *(uint64_t*)0x7fff001fef40 = v11650;

    // 0x140a86fac: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t693;
    *(uint8_t*)0x7fff001fef66 = t694;
    *(uint8_t*)0x7fff001fef65 = t695;
    *(uint8_t*)0x7fff001fef64 = t696;
    *(uint8_t*)0x7fff001fef63 = t697;
    *(uint8_t*)0x7fff001fef62 = t698;
    *(uint8_t*)0x7fff001fef61 = t699;
    *(uint64_t*)0x7fff001fef60 = v11730;

    // 0x140a86fd1: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v11773;

    // 0x140a8700e: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t700;
    *(uint8_t*)0x7fff001fef9e = t701;
    *(uint8_t*)0x7fff001fef9d = t702;
    *(uint8_t*)0x7fff001fef9c = t703;
    *(uint8_t*)0x7fff001fef9b = t704;
    *(uint8_t*)0x7fff001fef9a = t705;
    *(uint8_t*)0x7fff001fef99 = t706;
    *(uint64_t*)0x7fff001fef98 = v11835;

    // 0x140a8702b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11870;

    // 0x140a8704b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11899;

    // 0x140419127: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x14041912c;

    // 0x140419134: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x140419138;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v12025;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t707;
    *(uint8_t*)0x7fff001fefee = t708;
    *(uint8_t*)0x7fff001fefed = t709;
    *(uint8_t*)0x7fff001fefec = t710;
    *(uint8_t*)0x7fff001fefeb = t711;
    *(uint8_t*)0x7fff001fefea = t712;
    *(uint8_t*)0x7fff001fefe9 = t713;
    *(uint64_t*)0x7fff001fefe8 = v12033;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t714;
    *(uint8_t*)0x7fff001fefe6 = t715;
    *(uint8_t*)0x7fff001fefe5 = t716;
    *(uint8_t*)0x7fff001fefe4 = t717;
    *(uint8_t*)0x7fff001fefe3 = t718;
    *(uint8_t*)0x7fff001fefe2 = t719;
    *(uint8_t*)0x7fff001fefe1 = t720;
    *(uint64_t*)0x7fff001fefe0 = v12065;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x6e;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0xf6;
    *(uint8_t*)0x7fff001fefdc = 0x51;
    *(uint8_t*)0x7fff001fefdb = 0x5c;
    *(uint8_t*)0x7fff001fefda = 0x70;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v12063;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0xe;
    *(uint8_t*)0x7fff001fefa5 = 0xf6;
    *(uint8_t*)0x7fff001fefa4 = 0x51;
    *(uint8_t*)0x7fff001fefa3 = 0x5c;
    *(uint8_t*)0x7fff001fefa2 = 0x70;
    *(uint8_t*)0x7fff001fefa1 = 0x10;
    *(uint64_t*)0x7fff001fefa0 = v12147;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12184;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x16;
    *(uint8_t*)0x7fff001fef96 = 0xe1;
    *(uint8_t*)0x7fff001fef95 = 0x72;
    *(uint8_t*)0x7fff001fef94 = 0x3a;
    *(uint8_t*)0x7fff001fef93 = 0xc;
    *(uint8_t*)0x7fff001fef92 = 0x47;
    *(uint8_t*)0x7fff001fef91 = 0x6b;
    *(uint64_t*)0x7fff001fef90 = v12197;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
