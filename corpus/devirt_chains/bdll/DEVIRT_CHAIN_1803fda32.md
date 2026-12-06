# Devirtualized pseudocode — chain bdll_1803fda32

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fda32` |
| seed | `0x208a209612708aa2` |
| insns_emulated | `4000` |
| expected_insns | `1464` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db6819a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1409 |
| raw mem_writes | 6563 |
| stmts after lifting | 3246 |
| constant-only writes before fold | 1882 |
| constant-only writes after fold  | 1882 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1116 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db6819a3
```

## CSE common sub-expressions

```
    t1 = (v2828 & v2826)
    t2 = (v2837 + v2813)
    t3 = (v2839 & v2826)
    t4 = (v2813 >> 0x29)
    t5 = zext<?>(v2880)
    t6 = zext<?>(v2883)
    t7 = (v2884 << 0x29)
    t8 = (v2892 | v2858)
    t9 = (v2981 - v2906)
   t10 = (v3664 ^ v3662)
   t11 = (v3668 * v3662)
   t12 = (v3679 >> 0x3c)
   t13 = (v3688 >> 0x20)
   t14 = (v3690 >> (zext<64>(extract<7:0>(v3681)) & 0x3f))
   t15 = (v3697 ^ v3675)
   t16 = (v3711 * v3662)
   t17 = (v3724 ^ v3722)
   t18 = (v3728 * v3722)
   t19 = (v3739 >> 0x3c)
   t20 = (v3748 >> 0x20)
   t21 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t22 = (v3757 ^ v3735)
   t23 = (v3764 * v3722)
   t24 = (v3718 ^ v3775)
   t25 = concat(0x2b68efb6638972, ((v3840 == 1) ? 0x1 : 0x0))
   t26 = (v3846 ^ v3844)
   t27 = (v3859 * v3844)
   t28 = (v3870 >> 0x3c)
   t29 = (v3879 >> 0x20)
   t30 = (v3881 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
   t31 = (v3888 ^ v3866)
   t32 = (v3895 * v3844)
   t33 = (v3902 ^ v3830)
   t34 = concat(0x77371718ddb988, ((v3932 == 1) ? 0x1 : 0x0))
   t35 = (v3938 ^ v3936)
   t36 = (v3940 * v3936)
   t37 = (v3951 >> 0x3c)
   t38 = (v3960 >> 0x20)
   t39 = (v3962 >> (zext<64>(extract<7:0>(v3953)) & 0x3f))
   t40 = (v3969 ^ v3947)
   t41 = (v3976 * v3936)
   t42 = (v3983 ^ v3830)
   t43 = concat(0x6facd022f2e474, ((v4002 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4006)
   t45 = concat(extract<63:8>(v4007), (((v3932 == 1) ? 0x1 : 0x0) & ((v3840 == 1) ? 0x1 : 0x0)))
   t46 = concat(extract<63:8>(v4007), ((((v3932 == 1) ? 0x1 : 0x0) & ((v3840 == 1) ? 0x1 : 0x0)) & ((v4002 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v4024)
   t48 = concat(0x2b68efb6638972, (((v3840 == 1) ? 0x1 : 0x0) & ((v4002 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x2b68efb6638972, ((((v3840 == 1) ? 0x1 : 0x0) & ((v4002 == 1) ? 0x1 : 0x0)) & ((v3932 == 1) ? 0x1 : 0x0)))
   t50 = zext<?>(v4140)
   t51 = (v4612 + v4619)
   t52 = (v4631 - v4621)
   t53 = (v4641 + v4633)
   t54 = (v4673 + v4621)
   t55 = (v4619 + v4700)
   t56 = (v4704 & v4706)
   t57 = zext<?>(v4757)
   t58 = (v4758 << 0x29)
   t59 = (v4766 | v4708)
   t60 = (v4782 + v4702)
   t61 = (v4789 - v4773)
   t62 = (v4807 + v4799)
   t63 = (v4823 - v4773)
   t64 = (v4797 & v4853)
   t65 = (0x12c + v4851)
   t66 = (v4862 & v4853)
   t67 = (v4851 >> 0x25)
   t68 = zext<?>(v4888)
   t69 = zext<?>(v4891)
   t70 = (v4892 << 0x25)
   t71 = (v4902 | v4864)
   t72 = (v4955 - v4909)
   t73 = (v5012 - v5014)
   t74 = (v5004 + v5016)
   t75 = (v5032 & v4853)
   t76 = zext<?>(v5057)
   t77 = (v5058 << 0x25)
   t78 = (v5066 | v5034)
   t79 = (v5095 - v5073)
   t80 = (v5073 + v5113)
   t81 = (v5129 + v5107)
   t82 = (v6503 ^ v6499)
   t83 = (v6505 * v6499)
   t84 = (v6516 >> 0x3c)
   t85 = (v6525 >> 0x20)
   t86 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
   t87 = (v6534 ^ v6512)
   t88 = (v6560 * v6499)
   t89 = (v6573 ^ v6571)
   t90 = (v6575 * v6571)
   t91 = (v6586 >> 0x3c)
   t92 = (v6595 >> 0x20)
   t93 = (v6597 >> (zext<64>(extract<7:0>(v6588)) & 0x3f))
   t94 = (v6604 ^ v6582)
   t95 = (v6622 ^ v6620)
   t96 = (v6624 * v6620)
   t97 = (v6635 >> 0x3c)
   t98 = (v6644 >> 0x20)
   t99 = (v6646 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
  t100 = (v6618 * v6571)
  t101 = (v6653 ^ v6631)
  t102 = (v6664 * v6620)
  t103 = (v6671 ^ v6567)
  t104 = (v6684 ^ v6682)
  t105 = (v6686 * v6682)
  t106 = (v6697 >> 0x3c)
  t107 = (v6706 >> 0x20)
  t108 = (v6708 >> (zext<64>(extract<7:0>(v6699)) & 0x3f))
  t109 = (v6722 ^ v6675)
  t110 = (v6715 ^ v6693)
  t111 = (v6731 * v6682)
  t112 = (v6738 ^ v6567)
  t113 = (v6749 ^ v6742)
  t114 = (v6660 ^ v6567)
  t115 = (v6776 + v6758)
  t116 = (v6751 | v6724)
  t117 = concat(0x0, ((v6798 == 1) ? 0x1 : 0x0))
  t118 = (v6501 ^ v6802)
  t119 = (v6804 * v6802)
  t120 = (v6815 >> 0x3c)
  t121 = (v6824 >> 0x20)
  t122 = (v6826 >> (zext<64>(extract<7:0>(v6817)) & 0x3f))
  t123 = (v6833 ^ v6811)
  t124 = (v6840 * v6802)
  t125 = (v6847 ^ v6567)
  t126 = concat(0x0, ((v6866 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6872)
  t128 = (v6778 * v6873)
  t129 = (v6917 - v6891)
  t130 = (v6990 - v6931)
  t131 = (v7047 + v6997)
  t132 = (v7375 - v7373)
  t133 = (v7399 - v7391)
  t134 = (v7423 - v7415)
  t135 = (v7435 ^ v7433)
  t136 = (v7437 * v7433)
  t137 = (v7448 >> 0x3c)
  t138 = (v7457 >> 0x20)
  t139 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t140 = (v7466 ^ v7444)
  t141 = (v7473 * v7433)
  t142 = (v7480 ^ v3830)
  t143 = (v7484 - v6931)
  t144 = (v7546 + v7538)
  t145 = (v6931 + v4335)
  t146 = (v7596 + v7588)
  t147 = (v7785 - v7783)
  t148 = (v7810 - v7783)
  t149 = (v7830 + v7822)
  t150 = (v8493 * v6873)
  t151 = (v8499 * v8495)
  t152 = (v8505 * v8495)
  t153 = (v8501 + v8491)
  t154 = (v8507 - v8491)
  t155 = (v8519 + v8546)
  t156 = zext<?>(v8580)
  t157 = zext<?>(v8583)
  t158 = (v8591 >> 0x15)
  t159 = concat(0x0, (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v8635)
  t161 = (v8644 << 0x15)
  t162 = (v8654 | v8584)
  t163 = zext<?>(v8670)
  t164 = (v8678 >> 0x2a)
  t165 = concat(0x0, (((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((v8734 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v8738)
  t168 = zext<?>(v8741)
  t169 = zext<?>(v8749)
  t170 = zext<?>(v8757)
  t171 = zext<?>(v8778)
  t172 = (v8661 & v8786)
  t173 = (v8766 << 0x2a)
  t174 = (v8788 | v8795)
  t175 = (v8578 >> 0x3f)
  t176 = zext<?>(v8823)
  t177 = concat(0x0, (((~(v8833) & ~(v8837)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, ((((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0) | (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))))
  t180 = concat(0x0, ((v8979 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v8979 == 1) ? 0x1 : 0x0) & ((((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0) | (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))))
  t182 = concat(0x0, ((((v8979 == 1) ? 0x1 : 0x0) & ((((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0) | (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))) | (((~(v8833) & ~(v8837)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, (((((v8979 == 1) ? 0x1 : 0x0) & ((((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0) | (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))) | (((~(v8833) & ~(v8837)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8809)))
  t184 = zext<?>(v9005)
  t185 = (v9006 << 0x3f)
  t186 = ((extract<0:0>((v8802 >> 0x3f)) == 0) ? v8802 : (v8802 & (v8802 - 0x8000000000000000)))
  t187 = (v9016 + v9020)
  t188 = (v9028 + v9008)
  t189 = (v9044 * v3726)
  t190 = (v9046 + v9020)
  t191 = (v9167 - v9169)
  t192 = -(v9251)
  t193 = (v9343 - v9336)
  t194 = (v9353 + v9345)
  t195 = (v9392 + v9414)
  t196 = (v9714 + v9716)
  t197 = (v9720 - v9718)
  t198 = (v9742 - v9734)
  t199 = (v9752 - v9718)
  t200 = (v9762 + v9754)
  t201 = (v9754 + v4571)
  t202 = (v9832 - v9808)
  t203 = (v9894 + v9886)
  t204 = (v10032 + v10030)
  t205 = (v10058 + v10050)
  t206 = (v10165 * v10167)
  t207 = (v10173 * v10167)
  t208 = (v10179 + v10175)
  t209 = (v10201 + v10193)
  t210 = (v10223 + v10215)
  t211 = (v10245 + v10237)
  t212 = (v10267 + v10259)
  t213 = (v10289 + v10281)
  t214 = (v10169 + v10030)
  t215 = (v10311 + v8841)
  t216 = (v10359 + v10351)
  t217 = (v10595 * v10593)
  t218 = (v10601 >> 0x20)
  t219 = (v10610 >> 0x3c)
  t220 = (v10603 >> (zext<64>(extract<7:0>(v10612)) & 0x3f))
  t221 = (v10597 ^ v10619)
  t222 = (v10657 * v10593)
  t223 = (v10664 ^ v10431)
  t224 = (v10719 * v10668)
  t225 = (v10725 ^ v10721)
  t226 = zext<?>(v10747)
  t227 = (v10757 * v10668)
  t228 = (v10763 ^ v10759)
  t229 = (((~(v10812) & ~(v10816)) == 1) ? v10765 : v10808)
  t230 = (v10820 * v10668)
  t231 = (v10826 ^ v10431)
  t232 = (v10839 ^ v10822)
  t233 = (v10853 * v10668)
  t234 = (v10859 - v10855)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2054)
  t278 = extract<55:48>(v2054)
  t279 = extract<47:40>(v2054)
  t280 = extract<39:32>(v2054)
  t281 = extract<31:24>(v2054)
  t282 = extract<23:16>(v2054)
  t283 = extract<15:8>(v2054)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2247)
  t292 = extract<55:48>(v2247)
  t293 = extract<47:40>(v2247)
  t294 = extract<39:32>(v2247)
  t295 = extract<31:24>(v2247)
  t296 = extract<23:16>(v2247)
  t297 = extract<15:8>(v2247)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2053)
  t306 = extract<55:48>(v2053)
  t307 = extract<47:40>(v2053)
  t308 = extract<39:32>(v2053)
  t309 = extract<31:24>(v2053)
  t310 = extract<23:16>(v2053)
  t311 = extract<15:8>(v2053)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2813)
  t320 = extract<55:48>(v2813)
  t321 = extract<47:40>(v2813)
  t322 = extract<39:32>(v2813)
  t323 = extract<31:24>(v2813)
  t324 = extract<23:16>(v2813)
  t325 = extract<15:8>(v2813)
  t326 = extract<63:56>(v2839)
  t327 = extract<55:48>(v2839)
  t328 = extract<47:40>(v2839)
  t329 = extract<39:32>(v2839)
  t330 = extract<31:24>(v2839)
  t331 = extract<23:16>(v2839)
  t332 = extract<15:8>(v2839)
  t333 = (v2858 - v2830)
  t334 = extract<31:0>(v2865)
  t335 = (v2880 + zext<?>(v2874))
  t336 = extract<63:56>(v2899)
  t337 = extract<55:48>(v2899)
  t338 = extract<47:40>(v2899)
  t339 = extract<39:32>(v2899)
  t340 = extract<31:24>(v2899)
  t341 = extract<23:16>(v2899)
  t342 = extract<15:8>(v2899)
  t343 = (v3823 - v3832)
  t344 = extract<63:56>(v3726)
  t345 = extract<55:48>(v3726)
  t346 = extract<47:40>(v3726)
  t347 = extract<39:32>(v3726)
  t348 = extract<31:24>(v3726)
  t349 = extract<23:16>(v3726)
  t350 = extract<15:8>(v3726)
  t351 = extract<63:56>(v3830)
  t352 = extract<55:48>(v3830)
  t353 = extract<47:40>(v3830)
  t354 = extract<39:32>(v3830)
  t355 = extract<31:24>(v3830)
  t356 = extract<23:16>(v3830)
  t357 = extract<15:8>(v3830)
  t358 = (v3906 - v3924)
  t359 = (v3987 - v3994)
  t360 = extract<31:0>(v3934)
  t361 = ((((v3932 == 1) ? 0x1 : 0x0) & ((v3840 == 1) ? 0x1 : 0x0)) & ((v4002 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v4023)
  t363 = ((((v3840 == 1) ? 0x1 : 0x0) & ((v4002 == 1) ? 0x1 : 0x0)) & ((v3932 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v4139)
  t365 = extract<63:56>(v4161)
  t366 = extract<55:48>(v4161)
  t367 = extract<47:40>(v4161)
  t368 = extract<39:32>(v4161)
  t369 = extract<31:24>(v4161)
  t370 = extract<23:16>(v4161)
  t371 = extract<15:8>(v4161)
  t372 = extract<63:56>(v4348)
  t373 = extract<55:48>(v4348)
  t374 = extract<47:40>(v4348)
  t375 = extract<39:32>(v4348)
  t376 = extract<31:24>(v4348)
  t377 = extract<23:16>(v4348)
  t378 = extract<15:8>(v4348)
  t379 = extract<63:56>(v4387)
  t380 = extract<55:48>(v4387)
  t381 = extract<47:40>(v4387)
  t382 = extract<39:32>(v4387)
  t383 = extract<31:24>(v4387)
  t384 = extract<23:16>(v4387)
  t385 = extract<15:8>(v4387)
  t386 = extract<63:56>(v4452)
  t387 = extract<55:48>(v4452)
  t388 = extract<47:40>(v4452)
  t389 = extract<39:32>(v4452)
  t390 = extract<31:24>(v4452)
  t391 = extract<23:16>(v4452)
  t392 = extract<15:8>(v4452)
  t393 = extract<63:56>(v4465)
  t394 = extract<55:48>(v4465)
  t395 = extract<47:40>(v4465)
  t396 = extract<39:32>(v4465)
  t397 = extract<31:24>(v4465)
  t398 = extract<23:16>(v4465)
  t399 = extract<15:8>(v4465)
  t400 = extract<63:56>(v4478)
  t401 = extract<55:48>(v4478)
  t402 = extract<47:40>(v4478)
  t403 = extract<39:32>(v4478)
  t404 = extract<31:24>(v4478)
  t405 = extract<23:16>(v4478)
  t406 = extract<15:8>(v4478)
  t407 = extract<63:56>(v4491)
  t408 = extract<55:48>(v4491)
  t409 = extract<47:40>(v4491)
  t410 = extract<39:32>(v4491)
  t411 = extract<31:24>(v4491)
  t412 = extract<23:16>(v4491)
  t413 = extract<15:8>(v4491)
  t414 = extract<63:56>(v4530)
  t415 = extract<55:48>(v4530)
  t416 = extract<47:40>(v4530)
  t417 = extract<39:32>(v4530)
  t418 = extract<31:24>(v4530)
  t419 = extract<23:16>(v4530)
  t420 = extract<15:8>(v4530)
  t421 = extract<7:0>(v4348)
  t422 = extract<31:0>(v4348)
  t423 = (v4708 - v4700)
  t424 = (extract<31:0>(v2865) + zext<?>(v4751))
  t425 = (v4864 - v4855)
  t426 = extract<31:0>(v4873)
  t427 = (v4888 + zext<?>(v4882))
  t428 = (v5034 - v5047)
  t429 = (extract<31:0>(v4873) + zext<?>(v5051))
  t430 = extract<63:56>(v6758)
  t431 = extract<55:48>(v6758)
  t432 = extract<47:40>(v6758)
  t433 = extract<39:32>(v6758)
  t434 = extract<31:24>(v6758)
  t435 = extract<23:16>(v6758)
  t436 = extract<15:8>(v6758)
  t437 = (v6851 - v6858)
  t438 = (extract<31:0>(v6870) & extract<31:0>(v6800))
  t439 = extract<63:56>(v6873)
  t440 = extract<55:48>(v6873)
  t441 = extract<47:40>(v6873)
  t442 = extract<39:32>(v6873)
  t443 = extract<31:24>(v6872)
  t444 = extract<23:16>(v6872)
  t445 = extract<15:8>(v6872)
  t446 = extract<63:56>(v7484)
  t447 = extract<55:48>(v7484)
  t448 = extract<47:40>(v7484)
  t449 = extract<39:32>(v7484)
  t450 = extract<31:24>(v7484)
  t451 = extract<23:16>(v7484)
  t452 = extract<15:8>(v7484)
  t453 = extract<63:56>(v7610)
  t454 = extract<55:48>(v7610)
  t455 = extract<47:40>(v7610)
  t456 = extract<39:32>(v7610)
  t457 = extract<31:24>(v7610)
  t458 = extract<23:16>(v7610)
  t459 = extract<15:8>(v7610)
  t460 = extract<63:56>(v7902)
  t461 = extract<55:48>(v7902)
  t462 = extract<47:40>(v7902)
  t463 = extract<39:32>(v7902)
  t464 = extract<31:24>(v7902)
  t465 = extract<23:16>(v7902)
  t466 = extract<15:8>(v7902)
  t467 = extract<31:0>((v8578 + v8538))
  t468 = (v8580 & 0x1fffff)
  t469 = (0x100 - v8583)
  t470 = (extract<31:0>(v8593) + extract<31:0>(v8633))
  t471 = (v8635 & 0x1fffff)
  t472 = -(v8670)
  t473 = extract<31:0>(v8736)
  t474 = (v8738 & extract<31:0>(v8633))
  t475 = (v8741 | extract<31:0>(v8720))
  t476 = (v8749 + extract<31:0>(v8680))
  t477 = (v8757 & 0x1fffff)
  t478 = extract<31:0>(v8809)
  t479 = -(v8778)
  t480 = extract<63:56>(v8841)
  t481 = extract<55:48>(v8841)
  t482 = extract<47:40>(v8841)
  t483 = extract<39:32>(v8841)
  t484 = extract<31:24>(v8841)
  t485 = extract<23:16>(v8841)
  t486 = extract<15:8>(v8841)
  t487 = extract<63:56>(v8880)
  t488 = extract<55:48>(v8880)
  t489 = extract<47:40>(v8880)
  t490 = extract<39:32>(v8880)
  t491 = extract<31:24>(v8880)
  t492 = extract<23:16>(v8880)
  t493 = extract<15:8>(v8880)
  t494 = (((((v8979 == 1) ? 0x1 : 0x0) & ((((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0) | (((v8734 == 1) ? 0x1 : 0x0) & (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))) | (((~(v8833) & ~(v8837)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8809))
  t495 = zext<?>(v9004)
  t496 = extract<63:56>(v9135)
  t497 = extract<55:48>(v9135)
  t498 = extract<47:40>(v9135)
  t499 = extract<39:32>(v9135)
  t500 = extract<31:24>(v9135)
  t501 = extract<23:16>(v9135)
  t502 = extract<15:8>(v9135)
  t503 = extract<63:56>(v9154)
  t504 = extract<55:48>(v9154)
  t505 = extract<47:40>(v9154)
  t506 = extract<39:32>(v9154)
  t507 = extract<31:24>(v9154)
  t508 = extract<23:16>(v9154)
  t509 = extract<15:8>(v9154)
  t510 = extract<63:56>(v9224)
  t511 = extract<55:48>(v9224)
  t512 = extract<47:40>(v9224)
  t513 = extract<39:32>(v9224)
  t514 = extract<31:24>(v9224)
  t515 = extract<23:16>(v9224)
  t516 = extract<15:8>(v9224)
  t517 = extract<63:56>(v9315)
  t518 = extract<55:48>(v9315)
  t519 = extract<47:40>(v9315)
  t520 = extract<39:32>(v9315)
  t521 = extract<31:24>(v9315)
  t522 = extract<23:16>(v9315)
  t523 = extract<15:8>(v9315)
  t524 = extract<63:56>(v9418)
  t525 = extract<55:48>(v9418)
  t526 = extract<47:40>(v9418)
  t527 = extract<39:32>(v9418)
  t528 = extract<31:24>(v9418)
  t529 = extract<23:16>(v9418)
  t530 = extract<15:8>(v9418)
  t531 = extract<63:56>(v9910)
  t532 = extract<55:48>(v9910)
  t533 = extract<47:40>(v9910)
  t534 = extract<39:32>(v9910)
  t535 = extract<31:24>(v9910)
  t536 = extract<23:16>(v9910)
  t537 = extract<15:8>(v9910)
  t538 = extract<63:56>(v10425)
  t539 = extract<55:48>(v10425)
  t540 = extract<47:40>(v10425)
  t541 = extract<39:32>(v10425)
  t542 = extract<31:24>(v10425)
  t543 = extract<23:16>(v10425)
  t544 = extract<15:8>(v10425)
  t545 = extract<63:56>(v10429)
  t546 = extract<55:48>(v10429)
  t547 = extract<47:40>(v10429)
  t548 = extract<39:32>(v10429)
  t549 = extract<31:24>(v10429)
  t550 = extract<23:16>(v10429)
  t551 = extract<15:8>(v10429)
  t552 = extract<63:56>(v10449)
  t553 = extract<55:48>(v10449)
  t554 = extract<47:40>(v10449)
  t555 = extract<39:32>(v10449)
  t556 = extract<31:24>(v10449)
  t557 = extract<23:16>(v10449)
  t558 = extract<15:8>(v10449)
  t559 = extract<63:56>(v10445)
  t560 = extract<55:48>(v10445)
  t561 = extract<47:40>(v10445)
  t562 = extract<39:32>(v10445)
  t563 = extract<31:24>(v10445)
  t564 = extract<23:16>(v10445)
  t565 = extract<15:8>(v10445)
  t566 = extract<63:56>(v10403)
  t567 = extract<55:48>(v10403)
  t568 = extract<47:40>(v10403)
  t569 = extract<39:32>(v10403)
  t570 = extract<31:24>(v10403)
  t571 = extract<23:16>(v10403)
  t572 = extract<15:8>(v10403)
  t573 = extract<63:56>(v10459)
  t574 = extract<55:48>(v10459)
  t575 = extract<47:40>(v10459)
  t576 = extract<39:32>(v10459)
  t577 = extract<31:24>(v10459)
  t578 = extract<23:16>(v10459)
  t579 = extract<15:8>(v10459)
  t580 = extract<63:56>(v10437)
  t581 = extract<55:48>(v10437)
  t582 = extract<47:40>(v10437)
  t583 = extract<39:32>(v10437)
  t584 = extract<31:24>(v10437)
  t585 = extract<23:16>(v10437)
  t586 = extract<15:8>(v10437)
  t587 = extract<63:56>(v10585)
  t588 = extract<55:48>(v10585)
  t589 = extract<47:40>(v10585)
  t590 = extract<39:32>(v10585)
  t591 = extract<31:24>(v10585)
  t592 = extract<23:16>(v10585)
  t593 = extract<15:8>(v10585)
  t594 = extract<63:56>(v10587)
  t595 = extract<55:48>(v10587)
  t596 = extract<47:40>(v10587)
  t597 = extract<39:32>(v10587)
  t598 = extract<31:24>(v10587)
  t599 = extract<23:16>(v10587)
  t600 = extract<15:8>(v10587)
  t601 = extract<31:0>(v10727)
  t602 = -(v10774)
  t603 = extract<63:56>(v10431)
  t604 = extract<55:48>(v10431)
  t605 = extract<47:40>(v10431)
  t606 = extract<39:32>(v10431)
  t607 = extract<31:24>(v10431)
  t608 = extract<23:16>(v10431)
  t609 = extract<15:8>(v10431)
  t610 = extract<7:0>(v10855)
  t611 = (0x2 * extract<7:0>(v10855))
  t612 = (0x3 * extract<7:0>(v10855))
  t613 = (0x4 * extract<7:0>(v10855))
  t614 = (0x5 * extract<7:0>(v10855))
  t615 = (0x6 * extract<7:0>(v10855))
  t616 = (0x7 * extract<7:0>(v10855))
  t617 = (0x8 * extract<7:0>(v10855))
  t618 = (0x9 * extract<7:0>(v10855))
  t619 = (0xa * extract<7:0>(v10855))
  t620 = (0xb * extract<7:0>(v10855))
  t621 = (0xc * extract<7:0>(v10855))
  t622 = (0xd * extract<7:0>(v10855))
  t623 = (0xe * extract<7:0>(v10855))
  t624 = (0xf * extract<7:0>(v10855))
  t625 = (0x10 * extract<7:0>(v10855))
  t626 = (0x11 * extract<7:0>(v10855))
  t627 = (0x12 * extract<7:0>(v10855))
  t628 = (0x13 * extract<7:0>(v10855))
  t629 = (0x14 * extract<7:0>(v10855))
  t630 = (0x15 * extract<7:0>(v10855))
  t631 = (0x16 * extract<7:0>(v10855))
  t632 = (0x17 * extract<7:0>(v10855))
  t633 = (0x18 * extract<7:0>(v10855))
  t634 = (0x19 * extract<7:0>(v10855))
  t635 = (0x1a * extract<7:0>(v10855))
  t636 = (0x1b * extract<7:0>(v10855))
  t637 = (0x1c * extract<7:0>(v10855))
  t638 = (0x1d * extract<7:0>(v10855))
  t639 = (0x1e * extract<7:0>(v10855))
  t640 = (0x1f * extract<7:0>(v10855))
  t641 = (0x20 * extract<7:0>(v10855))
  t642 = (0x21 * extract<7:0>(v10855))
  t643 = (0x22 * extract<7:0>(v10855))
  t644 = (0x23 * extract<7:0>(v10855))
  t645 = (0x24 * extract<7:0>(v10855))
  t646 = (0x25 * extract<7:0>(v10855))
  t647 = (0x26 * extract<7:0>(v10855))
  t648 = (0x27 * extract<7:0>(v10855))
  t649 = (0x28 * extract<7:0>(v10855))
  t650 = (0x29 * extract<7:0>(v10855))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18126b777: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806d8e48: mov rbp, rsp
    rbp = v2791;

    // 0x1806d8e52: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1806d8e6b: mov rax, r8
    rax = v2813;

    // 0x1806d8e6e: and rax, rsi
    rax = t1;

    // 0x1806d8e76: add rcx, r8
    rcx = t2;

    // 0x1806d8e80: and rcx, rsi
    rcx = t3;

    // 0x1806d8e83: shr r8, 0x29
    r8 = t4;

    // 0x1806d8e8a: mov eax, r8d
    rax = t5;

    // 0x1806d8e8d: adc eax, 0
    rax = t6;

    // 0x1806d8e90: shl rax, 0x29
    rax = t7;

    // 0x1806d8e94: or rax, rcx
    rax = t8;

    // 0x1806d8e97: mov rsi, rax
    rsi = v2899;

    // 0x1806d8e9e: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2752;

    // 0x1806d8edc: sub rax, rsi
    rax = t9;

    // 0x1806d8f38: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1806d8f3d: mov rdx, rcx
    rdx = v3105;

    // 0x1806d8f44: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1806d8f4c: mov rax, rdi
    rax = v3116;

    // 0x1806d8f5d: mov rsi, rcx
    rsi = v3105;

    // 0x1806d8f63: mov r11, rdi
    r11 = v3116;

    // 0x1806d8f6c: mov rbx, rcx
    rbx = v3105;

    // 0x1806d8f6f: mov r14, rcx
    r14 = v3105;

    // 0x1806d8f76: sub rbx, rdi
    rbx = v3155;

    // 0x1806d8f79: mov r9, rdi
    r9 = v3116;

    // 0x1806d8f83: mov rcx, rbx
    rcx = v3170;

    // 0x1806d8fce: or rdx, rcx
    rdx = v3193;

    // 0x1806d8fd9: mov rsi, r9
    rsi = v3178;

    // 0x1806d8ff8: mov r9, r12
    r9 = v2673;

    // 0x1806d8ffb: mov r12, rdx
    r12 = v3309;

    // 0x1806d9005: mov rcx, r12
    rcx = v3382;

    // 0x1806d900c: mov r14, r12
    r14 = v3382;

    // 0x1806d902a: mov r15, rdx
    r15 = v3309;

    // 0x1806d9034: mov rcx, r15
    rcx = v3440;

    // 0x1806d903b: mov r12, r15
    r12 = v3440;

    // 0x1806d9066: mov rax, rdx
    rax = v3309;

    // 0x1806d9070: mov rcx, rax
    rcx = v3507;

    // 0x1806d9077: mov r12, rax
    r12 = v3507;

    // 0x1806d90a9: mov rcx, rdx
    rcx = v3572;

    // 0x1806d90b0: mov r12, rdx
    r12 = v3572;

    // 0x1806d90e1: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1806d90f2: mov r11, rcx
    r11 = v3660;

    // 0x1806d90f5: mov rbx, rcx
    rbx = v3660;

    // 0x1806d90f8: xor r11, rdx
    r11 = t10;

    // 0x1806d90fb: imul r11, rdx
    r11 = t11;

    // 0x1806d90ff: mov rcx, r11
    rcx = v3675;

    // 0x1806d9102: shr rcx, 0x3c
    rcx = t12;

    // 0x1806d9106: mov r14, r11
    r14 = v3675;

    // 0x1806d9109: shr r14, 0x20
    r14 = t13;

    // 0x1806d910d: shr r14, cl
    r14 = t14;

    // 0x1806d9113: xor r14, r11
    r14 = t15;

    // 0x1806d9116: imul r14, rdx
    r14 = t16;

    // 0x1806d9124: mov rsi, rbx
    rsi = v3666;

    // 0x1806d9127: mov r15, rbx
    r15 = v3666;

    // 0x1806d912a: xor rsi, rdx
    rsi = t17;

    // 0x1806d912d: imul rsi, rdx
    rsi = t18;

    // 0x1806d9131: mov rcx, rsi
    rcx = v3735;

    // 0x1806d9134: shr rcx, 0x3c
    rcx = t19;

    // 0x1806d9138: mov r11, rsi
    r11 = v3735;

    // 0x1806d913b: shr r11, 0x20
    r11 = t20;

    // 0x1806d913f: shr r11, cl
    r11 = t21;

    // 0x1806d9142: xor r11, rsi
    r11 = t22;

    // 0x1806d9145: imul r11, rdx
    r11 = t23;

    // 0x1806d9149: mov rcx, r11
    rcx = v3771;

    // 0x1806d914f: mov rax, qword ptr [rbp - 8]
    rax = v3087;

    // 0x1806d9169: xor r14, rcx
    r14 = t24;

    // 0x1806d916c: mov r12, rcx
    r12 = v3775;

    // 0x1806d917c: sete al
    rax = t25;

    // 0x1806d9189: mov rsi, r15
    rsi = v3726;

    // 0x1806d9193: xor rsi, rdx
    rsi = t26;

    // 0x1806d9196: imul rsi, rdx
    rsi = t27;

    // 0x1806d919a: mov rcx, rsi
    rcx = v3866;

    // 0x1806d919d: shr rcx, 0x3c
    rcx = t28;

    // 0x1806d91a1: mov r14, rsi
    r14 = v3866;

    // 0x1806d91a4: shr r14, 0x20
    r14 = t29;

    // 0x1806d91a8: shr r14, cl
    r14 = t30;

    // 0x1806d91ab: xor r14, rsi
    r14 = t31;

    // 0x1806d91ae: imul r14, rdx
    r14 = t32;

    // 0x1806d91b2: xor r14, r12
    r14 = t33;

    // 0x1806d91c6: sete dl
    rdx = t34;

    // 0x1806d91d3: mov r14, r15
    r14 = v3726;

    // 0x1806d91d6: xor r14, rsi
    r14 = t35;

    // 0x1806d91d9: imul r14, rsi
    r14 = t36;

    // 0x1806d91dd: mov rcx, r14
    rcx = v3947;

    // 0x1806d91e0: shr rcx, 0x3c
    rcx = t37;

    // 0x1806d91e4: mov r15, r14
    r15 = v3947;

    // 0x1806d91e7: shr r15, 0x20
    r15 = t38;

    // 0x1806d91eb: shr r15, cl
    r15 = t39;

    // 0x1806d91ee: xor r15, r14
    r15 = t40;

    // 0x1806d91f1: imul r15, rsi
    r15 = t41;

    // 0x1806d91f5: xor r15, r12
    r15 = t42;

    // 0x1806d9205: sete cl
    rcx = t43;

    // 0x1806d9208: mov esi, edx
    rsi = t44;

    // 0x1806d920a: and sil, al
    rsi = t45;

    // 0x1806d920d: and sil, cl
    rsi = t46;

    // 0x1806d9210: movzx esi, sil
    rsi = t47;

    // 0x1806d9229: mov r14, rsi
    r14 = v4027;

    // 0x1806d922c: or r14, r11
    r14 = v4045;

    // 0x1806d9243: mov rsi, r14
    rsi = v4060;

    // 0x1806d9246: mov r15, qword ptr [rbp - 0x10]
    r15 = v3053;

    // 0x1806d924a: or rsi, r15
    rsi = v4093;

    // 0x1806d924d: or rsi, r11
    rsi = v4095;

    // 0x1806d925a: imul r14, rsi
    r14 = v4109;

    // 0x1806d926b: and al, cl
    rax = t48;

    // 0x1806d926d: and al, dl
    rax = t49;

    // 0x1806d926f: movzx ecx, al
    rcx = t50;

    // 0x1806d9279: imul rsi, qword ptr [r9 + 0xb8]
    rsi = v2054;

    // 0x1806d9295: or rax, r15
    rax = v4093;

    // 0x1806d9298: or rax, rcx
    rax = v4196;

    // 0x1806d929b: or rax, r11
    rax = v4203;

    // 0x1806d92a8: imul rcx, rax
    rcx = v4217;

    // 0x1806d92b6: mul rdx
    rax = v4223;

    // 0x1806d92b9: add rdx, rcx
    rdx = v4219;

    // 0x1806d92c9: mov r14, rax
    r14 = v4240;

    // 0x1806d9309: add rcx, rax
    rcx = v4301;

    // 0x1806d930c: mov rsi, rcx
    rsi = v4303;

    // 0x1806d931d: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1806d9327: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x1806d933f: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x1806d9373: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x1806d937e: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x1806d938c: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x1806d939a: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x1806d93c4: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x1806d9418: mov rax, qword ptr [rbp - 0x30]
    rax = v2899;

    // 0x1806d941c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2991;

    // 0x1806d9430: mov r12, qword ptr [rbp - 0x100]
    r12 = v2813;

    // 0x1806d9437: add rax, r12
    rax = t51;

    // 0x1806d9441: mov rcx, r15
    rcx = v4629;

    // 0x1806d9444: sub rcx, rax
    rcx = t52;

    // 0x1806d9451: add rdx, rcx
    rdx = t53;

    // 0x1806d9454: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2938;

    // 0x1806d945b: mov r9, qword ptr [rbp - 0x20]
    r9 = v3023;

    // 0x1806d945f: or rcx, r9
    rcx = v4651;

    // 0x1806d9466: imul rdx, rcx
    rdx = v4643;

    // 0x1806d946a: add rdx, rax
    rdx = t54;

    // 0x1806d9487: mov rdx, r12
    rdx = v4619;

    // 0x1806d948a: lea rcx, [r12 + rax]
    rcx = t55;

    // 0x1806d9498: and rcx, r12
    rcx = t56;

    // 0x1806d94b3: adc r8d, 0
    r8 = t57;

    // 0x1806d94b7: shl r8, 0x29
    r8 = t58;

    // 0x1806d94bb: or r8, rcx
    r8 = t59;

    // 0x1806d94cb: add rax, rdx
    rax = t60;

    // 0x1806d94ce: mov rsi, rdx
    rsi = v4702;

    // 0x1806d94d1: sub rax, r8
    rax = t61;

    // 0x1806d94de: add rcx, rax
    rcx = t62;

    // 0x1806d94e1: mov r14, qword ptr [rbp - 0x28]
    r14 = v2968;

    // 0x1806d94e9: mov rax, r15
    rax = v4629;

    // 0x1806d94ec: mov r12, r15
    r12 = v4629;

    // 0x1806d94ef: sub rax, r8
    rax = t63;

    // 0x1806d94f2: lea rdx, [rcx + r8]
    rdx = v4773;

    // 0x1806d94f6: sub rax, rcx
    rax = v4827;

    // 0x1806d94fd: mov rbx, r9
    rbx = v4653;

    // 0x1806d9500: mov rcx, rsi
    rcx = v4797;

    // 0x1806d950d: and rsi, r15
    rsi = t64;

    // 0x1806d9510: lea r8, [rcx + 0x12c]
    r8 = t65;

    // 0x1806d9517: and r8, r15
    r8 = t66;

    // 0x1806d951a: mov r11, rcx
    r11 = v4851;

    // 0x1806d951d: shr rcx, 0x25
    rcx = t67;

    // 0x1806d9524: mov esi, ecx
    rsi = t68;

    // 0x1806d9526: adc esi, 0
    rsi = t69;

    // 0x1806d952d: shl rsi, 0x25
    rsi = t70;

    // 0x1806d9531: or rsi, r8
    rsi = t71;

    // 0x1806d954d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3053;

    // 0x1806d9551: or rdx, r13
    rdx = v4946;

    // 0x1806d9554: mov rax, r12
    rax = v4825;

    // 0x1806d9557: sub rax, rsi
    rax = t72;

    // 0x1806d955a: imul rax, rdx
    rax = v4957;

    // 0x1806d958a: mov rdx, r11
    rdx = v4871;

    // 0x1806d958d: mov r11, qword ptr [rbp - 8]
    r11 = v3786;

    // 0x1806d9591: sub rdx, r11
    rdx = t73;

    // 0x1806d9594: add rax, rdx
    rax = t74;

    // 0x1806d9597: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2839;

    // 0x1806d959e: and rdx, r15
    rdx = t75;

    // 0x1806d95a1: mov r8, r14
    r8 = v4817;

    // 0x1806d95b0: adc ecx, 0
    rcx = t76;

    // 0x1806d95b3: shl rcx, 0x25
    rcx = t77;

    // 0x1806d95b7: or rcx, rdx
    rcx = t78;

    // 0x1806d95cc: mov rdx, rdi
    rdx = v5093;

    // 0x1806d95cf: mov r14, rdi
    r14 = v5093;

    // 0x1806d95d2: sub rdx, rcx
    rdx = t79;

    // 0x1806d95d5: imul rdx, rsi
    rdx = v5099;

    // 0x1806d95e6: add rcx, rsi
    rcx = t80;

    // 0x1806d95e9: sub rcx, rax
    rcx = v5121;

    // 0x1806d95ec: add rcx, rdx
    rcx = t81;

    // 0x1806d95f6: sub rsi, rax
    rsi = v5149;

    // 0x1806d95f9: sub rsi, rcx
    rsi = v5157;

    // 0x1806d9600: add rax, r11
    rax = v5014;

    // 0x1806d9603: add rax, rcx
    rax = v5177;

    // 0x1806d9606: add rax, rsi
    rax = v5185;

    // 0x1806d9616: mov rdx, r9
    rdx = v4900;

    // 0x1806d964b: sub rdx, rsi
    rdx = v5265;

    // 0x1806d965b: add rsi, rcx
    rsi = v5203;

    // 0x1806d966f: add rcx, rdi
    rcx = v5301;

    // 0x1806d96aa: mov rax, qword ptr [rbp - 0xf8]
    rax = v4687;

    // 0x1806d96b3: mov r11, r9
    r11 = v4900;

    // 0x1806d96c7: mov rdx, rax
    rdx = v5394;

    // 0x1806d96ca: mov r8, rax
    r8 = v5394;

    // 0x1806d96d1: mov rax, r9
    rax = v4900;

    // 0x1806d9701: or r15, rcx
    r15 = v5427;

    // 0x1806d970d: mov rcx, r8
    rcx = v5436;

    // 0x1806d9710: mov r12, r8
    r12 = v5436;

    // 0x1806d9771: or r15, rcx
    r15 = v5708;

    // 0x1806d9774: mov rcx, r12
    rcx = v5551;

    // 0x1806d977b: mov r12, qword ptr [rbp - 0x18]
    r12 = v4900;

    // 0x1806d97cc: btr r15, 0x3f
    r15 = v5724;

    // 0x1806d97d1: or r15, rax
    r15 = v5890;

    // 0x1806d97de: mov rsi, r15
    rsi = v5900;

    // 0x1806d97e1: xor rsi, rdx
    rsi = v5907;

    // 0x1806d97e8: mov rcx, rsi
    rcx = v5918;

    // 0x1806d97ef: mov rax, rsi
    rax = v5918;

    // 0x1806d97f6: shr rax, cl
    rax = v5933;

    // 0x1806d9803: mov r8, r15
    r8 = v5900;

    // 0x1806d9806: xor r8, rdi
    r8 = v5947;

    // 0x1806d980d: mov rcx, r8
    rcx = v5958;

    // 0x1806d9814: mov r13, r8
    r13 = v5958;

    // 0x1806d9858: mov rdx, r15
    rdx = v5900;

    // 0x1806d985b: xor rdx, rax
    rdx = v6051;

    // 0x1806d9862: mov rcx, rdx
    rcx = v6062;

    // 0x1806d9869: mov rsi, rdx
    rsi = v6062;

    // 0x1806d98a4: mov rsi, r15
    rsi = v5900;

    // 0x1806d98a7: mov r14, r15
    r14 = v5900;

    // 0x1806d98b1: xor rsi, rax
    rsi = v6144;

    // 0x1806d98b8: mov rcx, rsi
    rcx = v6168;

    // 0x1806d98bf: mov rdi, rsi
    rdi = v6168;

    // 0x1806d98fe: mov r15, qword ptr [rbp - 0x10]
    r15 = v5354;

    // 0x1806d9902: mov r8, qword ptr [rbp - 0x48]
    r8 = v5375;

    // 0x1806d990a: imul rcx, rax
    rcx = v6272;

    // 0x1806d990e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3105;

    // 0x1806d9922: mov rsi, qword ptr [rbp - 8]
    rsi = v5336;

    // 0x1806d992c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4655;

    // 0x1806d9930: imul r8, rbx
    r8 = v6298;

    // 0x1806d9955: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2919;

    // 0x1806d9970: imul rsi, rax
    rsi = v6374;

    // 0x1806d9980: imul rdx, rbx
    rdx = v6388;

    // 0x1806d99b0: mov rsi, r15
    rsi = v6268;

    // 0x1806d99b6: imul rsi, rax
    rsi = v6449;

    // 0x1806d99c0: imul rdx, rbx
    rdx = v6469;

    // 0x1806d99ca: mov r11, rcx
    r11 = v6489;

    // 0x1806d99d7: mov r8, qword ptr [rbp - 0x50]
    r8 = v4348;

    // 0x1806d99db: mov rdi, r8
    rdi = v6501;

    // 0x1806d99de: xor rdi, rsi
    rdi = t82;

    // 0x1806d99e1: imul rdi, rsi
    rdi = t83;

    // 0x1806d99e5: mov rcx, rdi
    rcx = v6512;

    // 0x1806d99e8: shr rcx, 0x3c
    rcx = t84;

    // 0x1806d99ec: mov rax, rdi
    rax = v6512;

    // 0x1806d99ef: shr rax, 0x20
    rax = t85;

    // 0x1806d99f3: shr rax, cl
    rax = t86;

    // 0x1806d9a00: xor rax, rdi
    rax = t87;

    // 0x1806d9a03: imul rax, rsi
    rax = t88;

    // 0x1806d9a11: mov rsi, r8
    rsi = v6501;

    // 0x1806d9a14: xor rsi, rdx
    rsi = t89;

    // 0x1806d9a17: imul rsi, rdx
    rsi = t90;

    // 0x1806d9a1b: mov rcx, rsi
    rcx = v6582;

    // 0x1806d9a1e: shr rcx, 0x3c
    rcx = t91;

    // 0x1806d9a22: mov rdi, rsi
    rdi = v6582;

    // 0x1806d9a25: shr rdi, 0x20
    rdi = t92;

    // 0x1806d9a29: shr rdi, cl
    rdi = t93;

    // 0x1806d9a2c: xor rdi, rsi
    rdi = t94;

    // 0x1806d9a2f: mov rbx, rdi
    rbx = v6611;

    // 0x1806d9a3c: mov r11, r8
    r11 = v6501;

    // 0x1806d9a3f: xor r11, rdi
    r11 = t95;

    // 0x1806d9a42: imul r11, rdi
    r11 = t96;

    // 0x1806d9a46: mov rcx, r11
    rcx = v6631;

    // 0x1806d9a49: shr rcx, 0x3c
    rcx = t97;

    // 0x1806d9a4d: mov rsi, r11
    rsi = v6631;

    // 0x1806d9a50: shr rsi, 0x20
    rsi = t98;

    // 0x1806d9a54: shr rsi, cl
    rsi = t99;

    // 0x1806d9a57: imul rbx, rdx
    rbx = t100;

    // 0x1806d9a5b: xor rsi, r11
    rsi = t101;

    // 0x1806d9a5e: imul rsi, rdi
    rsi = t102;

    // 0x1806d9a62: xor rsi, rax
    rsi = t103;

    // 0x1806d9a6f: mov rdi, r8
    rdi = v6501;

    // 0x1806d9a72: xor rdi, rdx
    rdi = t104;

    // 0x1806d9a75: imul rdi, rdx
    rdi = t105;

    // 0x1806d9a79: mov rcx, rdi
    rcx = v6693;

    // 0x1806d9a7c: shr rcx, 0x3c
    rcx = t106;

    // 0x1806d9a80: mov r11, rdi
    r11 = v6693;

    // 0x1806d9a83: shr r11, 0x20
    r11 = t107;

    // 0x1806d9a87: shr r11, cl
    r11 = t108;

    // 0x1806d9a94: xor rcx, rsi
    rcx = t109;

    // 0x1806d9a97: xor r11, rdi
    r11 = t110;

    // 0x1806d9a9a: imul r11, rdx
    r11 = t111;

    // 0x1806d9a9e: xor r11, rax
    r11 = t112;

    // 0x1806d9aab: xor rdi, r11
    rdi = t113;

    // 0x1806d9aae: xor rbx, rax
    rbx = t114;

    // 0x1806d9abf: add rdx, rbx
    rdx = t115;

    // 0x1806d9ac4: or rdi, rcx
    rdi = t116;

    // 0x1806d9ac7: sete sil
    rsi = t117;

    // 0x1806d9ad5: xor r8, rdi
    r8 = t118;

    // 0x1806d9ad8: imul r8, rdi
    r8 = t119;

    // 0x1806d9adc: mov rcx, r8
    rcx = v6811;

    // 0x1806d9adf: shr rcx, 0x3c
    rcx = t120;

    // 0x1806d9ae3: mov r11, r8
    r11 = v6811;

    // 0x1806d9ae6: shr r11, 0x20
    r11 = t121;

    // 0x1806d9aea: shr r11, cl
    r11 = t122;

    // 0x1806d9aed: xor r11, r8
    r11 = t123;

    // 0x1806d9af0: imul r11, rdi
    r11 = t124;

    // 0x1806d9af4: xor r11, rax
    r11 = t125;

    // 0x1806d9b09: sete al
    rax = t126;

    // 0x1806d9b0c: and eax, esi
    rax = t127;

    // 0x1806d9b12: imul rdx, rax
    rdx = t128;

    // 0x1806d9b19: mov r12, qword ptr [rbp - 0x28]
    r12 = v2968;

    // 0x1806d9b2e: sub r8, rdx
    r8 = t129;

    // 0x1806d9b35: add r8, rdx
    r8 = v6891;

    // 0x1806d9b42: mov rdi, r14
    rdi = v6148;

    // 0x1806d9b45: xor rdi, rdx
    rdi = v6939;

    // 0x1806d9b4c: mov rcx, rdi
    rcx = v6950;

    // 0x1806d9b53: mov rsi, rdi
    rsi = v6950;

    // 0x1806d9b67: sub rsi, r8
    rsi = t130;

    // 0x1806d9b74: mov r13, qword ptr [rbp - 0x18]
    r13 = v4900;

    // 0x1806d9b78: mov rbx, r13
    rbx = v7007;

    // 0x1806d9b7b: xor rbx, r11
    rbx = v7005;

    // 0x1806d9b82: mov rcx, rbx
    rcx = v7018;

    // 0x1806d9b89: mov rdi, rbx
    rdi = v7018;

    // 0x1806d9b9d: add rdx, rsi
    rdx = t131;

    // 0x1806d9bb1: mov rbx, r13
    rbx = v7007;

    // 0x1806d9bb4: xor rbx, r11
    rbx = v7068;

    // 0x1806d9bbb: mov rcx, rbx
    rcx = v7079;

    // 0x1806d9bc2: mov rsi, rbx
    rsi = v7079;

    // 0x1806d9bed: mov rbx, r13
    rbx = v7007;

    // 0x1806d9bf0: xor rbx, rdi
    rbx = v7135;

    // 0x1806d9bf7: mov rcx, rbx
    rcx = v7146;

    // 0x1806d9bfe: mov r14, rbx
    r14 = v7146;

    // 0x1806d9c1c: mov rbx, r13
    rbx = v7007;

    // 0x1806d9c1f: xor rbx, rdi
    rbx = v7193;

    // 0x1806d9c26: mov rcx, rbx
    rcx = v7204;

    // 0x1806d9c2d: mov r15, rbx
    r15 = v7204;

    // 0x1806d9c90: mov rax, qword ptr [rbp - 0x20]
    rax = v3023;

    // 0x1806d9c99: mov r12, r10
    r12 = v6355;

    // 0x1806d9c9c: lea r9, [r8 + rdx]
    r9 = v6931;

    // 0x1806d9caa: sub rsi, r9
    rsi = t132;

    // 0x1806d9cb5: add r9, rsi
    r9 = v7373;

    // 0x1806d9cc2: sub r10, r9
    r10 = t133;

    // 0x1806d9cc5: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4282;

    // 0x1806d9cd0: add r9, r10
    r9 = v7391;

    // 0x1806d9cdd: sub r11, r9
    r11 = t134;

    // 0x1806d9cea: mov rax, qword ptr [rbp - 0xa8]
    rax = v3726;

    // 0x1806d9cf1: xor rax, r9
    rax = t135;

    // 0x1806d9cf4: imul rax, r9
    rax = t136;

    // 0x1806d9cf8: mov rcx, rax
    rcx = v7444;

    // 0x1806d9cfb: shr rcx, 0x3c
    rcx = t137;

    // 0x1806d9cff: mov rbx, rax
    rbx = v7444;

    // 0x1806d9d02: shr rbx, 0x20
    rbx = t138;

    // 0x1806d9d06: shr rbx, cl
    rbx = t139;

    // 0x1806d9d09: xor rbx, rax
    rbx = t140;

    // 0x1806d9d0c: imul rbx, r9
    rbx = t141;

    // 0x1806d9d10: xor rbx, qword ptr [rbp - 0x70]
    rbx = t142;

    // 0x1806d9d20: sub rbx, r8
    rbx = t143;

    // 0x1806d9d23: sub rbx, rdx
    rbx = v7506;

    // 0x1806d9d26: sub rbx, rsi
    rbx = v7514;

    // 0x1806d9d29: sub rbx, r10
    rbx = v7522;

    // 0x1806d9d2c: sub rbx, r11
    rbx = v7530;

    // 0x1806d9d39: add r9, rbx
    r9 = t144;

    // 0x1806d9d3c: add r8, qword ptr [rbp - 0x110]
    r8 = t145;

    // 0x1806d9d43: add r8, rdx
    r8 = v7556;

    // 0x1806d9d46: add r8, rsi
    r8 = v7564;

    // 0x1806d9d49: add r8, r10
    r8 = v7572;

    // 0x1806d9d4c: add r8, r11
    r8 = v7580;

    // 0x1806d9d59: add rax, r8
    rax = t146;

    // 0x1806d9d64: add rax, r9
    rax = v7598;

    // 0x1806d9d78: mov rax, qword ptr [rbp - 0x60]
    rax = v4374;

    // 0x1806d9d89: or rcx, rdx
    rcx = v7640;

    // 0x1806d9d8f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4361;

    // 0x1806d9d93: mov rsi, r9
    rsi = v7668;

    // 0x1806d9dab: mov r10, qword ptr [rbp - 0x78]
    r10 = v4143;

    // 0x1806d9daf: or r10, rdx
    r10 = v7693;

    // 0x1806d9db2: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4933;

    // 0x1806d9db9: or rdi, r10
    rdi = v7720;

    // 0x1806d9dbc: mul rdi
    rax = v7660;

    // 0x1806d9dbf: imul rsi, rdi
    rsi = v7672;

    // 0x1806d9dc3: or rdx, rsi
    rdx = v7734;

    // 0x1806d9dd4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4478;

    // 0x1806d9ddb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4387;

    // 0x1806d9de2: sub rsi, rdi
    rsi = t147;

    // 0x1806d9de5: mov rax, r13
    rax = v7349;

    // 0x1806d9de8: or rax, qword ptr [rbp - 8]
    rax = v6899;

    // 0x1806d9dff: sub rcx, rdi
    rcx = t148;

    // 0x1806d9e02: sub rcx, rax
    rcx = v7814;

    // 0x1806d9e0f: add rdx, rcx
    rdx = t149;

    // 0x1806d9e12: mov rcx, rsi
    rcx = v7787;

    // 0x1806d9e15: sub rcx, rax
    rcx = v7840;

    // 0x1806d9e18: add rax, rdi
    rax = v7783;

    // 0x1806d9e26: add rax, rdx
    rax = v7850;

    // 0x1806d9e29: sub rcx, rdx
    rcx = v7842;

    // 0x1806d9e2c: mov rsi, r15
    rsi = v7409;

    // 0x1806d9e2f: or rsi, qword ptr [rbp - 0x108]
    rsi = v4060;

    // 0x1806d9e3a: add rcx, rax
    rcx = v7873;

    // 0x1806d9e4e: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4413;

    // 0x1806d9e5d: mov r11, qword ptr [rbp - 0x80]
    r11 = v4400;

    // 0x1806d9e67: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3023;

    // 0x1806d9e6d: mov r15, qword ptr [rbp - 0x158]
    r15 = v5080;

    // 0x1806d9e77: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4178;

    // 0x1806d9e7e: or r9, qword ptr [rbp - 0xd0]
    r9 = v2938;

    // 0x1806d9e85: or r9, rax
    r9 = v7969;

    // 0x1806d9e88: or r9, r10
    r9 = v7976;

    // 0x1806d9e8b: or r9, r15
    r9 = v7983;

    // 0x1806d9e8e: or r9, r13
    r9 = v7990;

    // 0x1806d9e95: mov rax, r9
    rax = v7997;

    // 0x1806d9e98: mul rbx
    rax = v7927;

    // 0x1806d9e9b: mov r8, r11
    r8 = v7939;

    // 0x1806d9e9e: imul r8, r9
    r8 = v8022;

    // 0x1806d9ea2: mov r10, r9
    r10 = v7997;

    // 0x1806d9ea5: add rdx, r8
    rdx = v8024;

    // 0x1806d9ec0: mov r8, qword ptr [rbp - 0x148]
    r8 = v6340;

    // 0x1806d9ec7: mov rax, r8
    rax = v8078;

    // 0x1806d9ecd: mov rdi, rax
    rdi = v8082;

    // 0x1806d9ed0: mov rcx, rdx
    rcx = v8083;

    // 0x1806d9efc: mov rax, r8
    rax = v8078;

    // 0x1806d9f02: mov r8, rax
    r8 = v8115;

    // 0x1806d9f05: mov r15, rdx
    r15 = v8116;

    // 0x1806d9f0b: add r8, qword ptr [rbp - 0x90]
    r8 = v8120;

    // 0x1806d9f12: adc r15, qword ptr [rbp - 0x98]
    r15 = v8124;

    // 0x1806d9f20: mov rax, r10
    rax = v8028;

    // 0x1806d9f23: mul r8
    rax = v8132;

    // 0x1806d9f26: imul r15, r10
    r15 = v8140;

    // 0x1806d9f2a: add rdx, r15
    rdx = v8166;

    // 0x1806d9f4b: mov r10, qword ptr [rbp - 0x130]
    r10 = v5900;

    // 0x1806d9f52: mov rdi, r10
    rdi = v8218;

    // 0x1806d9f55: xor rdi, rdx
    rdi = v8216;

    // 0x1806d9f5c: mov rcx, rdi
    rcx = v8229;

    // 0x1806d9f63: mov r8, rdi
    r8 = v8229;

    // 0x1806d9f77: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6541;

    // 0x1806d9f8d: mov rax, r10
    rax = v8218;

    // 0x1806d9f90: xor rax, r9
    rax = v8264;

    // 0x1806d9f97: mov rcx, rax
    rcx = v8275;

    // 0x1806d9f9a: mov r10, rax
    r10 = v8275;

    // 0x1806d9fb9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4900;

    // 0x1806d9fbd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4452;

    // 0x1806d9fc4: sub r9, rcx
    r9 = v8335;

    // 0x1806d9fc7: mov rdx, r9
    rdx = v8337;

    // 0x1806d9fca: mov rbx, qword ptr [rbp - 8]
    rbx = v6899;

    // 0x1806d9fdf: add rcx, rdx
    rcx = v8349;

    // 0x1806d9fe2: sub rdi, rcx
    rdi = v8355;

    // 0x1806d9ff6: mov rdi, qword ptr [rbp - 0x160]
    rdi = v5236;

    // 0x1806d9ffd: sub rdi, rcx
    rdi = v8392;

    // 0x1806da000: sub rdi, r8
    rdi = v8394;

    // 0x1806da003: mov r10, rdi
    r10 = v8402;

    // 0x1806da013: add rcx, r8
    rcx = v8388;

    // 0x1806da016: add r8, rdx
    r8 = v8349;

    // 0x1806da019: mov rdx, r9
    rdx = v8337;

    // 0x1806da01c: sub rdx, r8
    rdx = v8438;

    // 0x1806da023: add rcx, rdi
    rcx = v8448;

    // 0x1806da026: sub rdx, rdi
    rdx = v8440;

    // 0x1806da02d: add rdx, rcx
    rdx = v8452;

    // 0x1806da037: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2899;

    // 0x1806da03b: mov rcx, rdx
    rcx = v8491;

    // 0x1806da03e: imul rcx, qword ptr [rbp - 0x10]
    rcx = t150;

    // 0x1806da04d: imul r13, rcx
    r13 = t151;

    // 0x1806da05b: imul r10, rcx
    r10 = t152;

    // 0x1806da05f: add r13, rdx
    r13 = t153;

    // 0x1806da062: sub r10, rdx
    r10 = t154;

    // 0x1806da07f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3726;

    // 0x1806da086: lea r11, [r10 + rax]
    r11 = t155;

    // 0x1806da08a: mov rax, r11
    rax = v8548;

    // 0x1806da09e: mov r9, qword ptr [rbp - 0x100]
    r9 = v2813;

    // 0x1806da0a5: lea edi, [r9 + rcx]
    rdi = t156;

    // 0x1806da0a9: and edi, eax
    rdi = t157;

    // 0x1806da0ab: mov r12, r9
    r12 = v8578;

    // 0x1806da0ae: shr r12, 0x15
    r12 = t158;

    // 0x1806da0b2: mov r14, rcx
    r14 = v8538;

    // 0x1806da0c3: seta r8b
    r8 = t159;

    // 0x1806da0c7: add r12d, r8d
    r12 = t160;

    // 0x1806da0ca: add r14d, r12d
    r14 = t160;

    // 0x1806da0cd: mov eax, r14d
    rax = t160;

    // 0x1806da0d0: shl r14, 0x15
    r14 = t161;

    // 0x1806da0d4: or r14, rdi
    r14 = t162;

    // 0x1806da0dc: and eax, edi
    rax = t163;

    // 0x1806da0de: mov rdx, r9
    rdx = v8578;

    // 0x1806da0e1: shr rdx, 0x2a
    rdx = t164;

    // 0x1806da0e5: mov r15, rcx
    r15 = v8538;

    // 0x1806da0f5: seta dil
    rdi = t165;

    // 0x1806da102: sete al
    rax = t166;

    // 0x1806da105: mov esi, eax
    rsi = t167;

    // 0x1806da107: and esi, r8d
    rsi = t168;

    // 0x1806da10a: or esi, edi
    rsi = t169;

    // 0x1806da10c: add esi, edx
    rsi = t170;

    // 0x1806da10e: add r15d, esi
    r15 = t170;

    // 0x1806da111: mov edx, r15d
    rdx = t170;

    // 0x1806da11a: and edx, r12d
    rdx = t171;

    // 0x1806da127: and r14, r12
    r14 = t172;

    // 0x1806da12a: shl r15, 0x2a
    r15 = t173;

    // 0x1806da12e: or r14, r15
    r14 = t174;

    // 0x1806da131: shr r9, 0x3f
    r9 = t175;

    // 0x1806da139: xor r9d, ecx
    r9 = t176;

    // 0x1806da13e: mov r12, qword ptr [rbp - 0x170]
    r12 = v3371;

    // 0x1806da145: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7610;

    // 0x1806da150: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7745;

    // 0x1806da159: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7764;

    // 0x1806da162: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7902;

    // 0x1806da16e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8038;

    // 0x1806da177: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8057;

    // 0x1806da180: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8178;

    // 0x1806da18c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8197;

    // 0x1806da198: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8472;

    // 0x1806da1a4: seta cl
    rcx = t177;

    // 0x1806da1a7: and al, r8b
    rax = t178;

    // 0x1806da1aa: or dil, al
    rdi = t179;

    // 0x1806da1b3: sete al
    rax = t180;

    // 0x1806da1b6: and al, dil
    rax = t181;

    // 0x1806da1b9: or al, cl
    rax = t182;

    // 0x1806da1bb: xor al, r9b
    rax = t183;

    // 0x1806da1be: movzx eax, al
    rax = t184;

    // 0x1806da1c1: shl rax, 0x3f
    rax = t185;

    // 0x1806da1c5: btr r14, 0x3f
    r14 = t186;

    // 0x1806da1ca: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8552;

    // 0x1806da1ce: sub r10, rdx
    r10 = v8519;

    // 0x1806da1d1: add r14, r10
    r14 = t187;

    // 0x1806da1d4: add r14, rax
    r14 = t188;

    // 0x1806da1e1: imul rax, qword ptr [rbp - 0xa8]
    rax = t189;

    // 0x1806da1e9: add rax, r10
    rax = t190;

    // 0x1806da1ec: mov r10, qword ptr [rbp - 0x28]
    r10 = v7349;

    // 0x1806da1f4: add rdx, r14
    rdx = v9060;

    // 0x1806da1f7: sub rax, r14
    rax = v9050;

    // 0x1806da1fa: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4282;

    // 0x1806da201: mov rcx, rbx
    rcx = v9080;

    // 0x1806da204: mov r8, qword ptr [rbp - 0x120]
    r8 = v7385;

    // 0x1806da20b: or rcx, r8
    rcx = v9084;

    // 0x1806da212: add r13, rdx
    r13 = v8511;

    // 0x1806da215: sub r11, rdx
    r11 = v8548;

    // 0x1806da218: add r13, rax
    r13 = v9097;

    // 0x1806da21b: sub r11, rax
    r11 = v9105;

    // 0x1806da21e: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4060;

    // 0x1806da229: add r11, r13
    r11 = v9113;

    // 0x1806da234: mov rax, qword ptr [rbp - 0x190]
    rax = v4161;

    // 0x1806da243: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4465;

    // 0x1806da24a: mov rdi, qword ptr [rbp - 0x178]
    rdi = v4530;

    // 0x1806da251: sub rdx, rdi
    rdx = t191;

    // 0x1806da254: mov r9, r8
    r9 = v9084;

    // 0x1806da257: or r9, qword ptr [rbp - 0xc0]
    r9 = v4045;

    // 0x1806da25e: or r9, qword ptr [rbp - 0xc8]
    r9 = v4027;

    // 0x1806da265: or r9, rbx
    r9 = v9080;

    // 0x1806da268: mov rax, r9
    rax = v9195;

    // 0x1806da26b: mov r15, qword ptr [rbp - 8]
    r15 = v6899;

    // 0x1806da26f: or rax, r15
    rax = v9204;

    // 0x1806da272: or rax, r10
    rax = v9058;

    // 0x1806da279: add rax, rdi
    rax = v9169;

    // 0x1806da28e: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4687;

    // 0x1806da299: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4478;

    // 0x1806da2a0: sub rax, rdx
    rax = t192;

    // 0x1806da2a7: sub rdi, rdx
    rdi = t192;

    // 0x1806da2aa: sub rdi, rax
    rdi = v9265;

    // 0x1806da2b1: mov rcx, r10
    rcx = v9058;

    // 0x1806da2b4: add rdi, rax
    rdi = v9261;

    // 0x1806da2b7: add rdx, rdi
    rdx = v9251;

    // 0x1806da2c1: add rdi, rdx
    rdi = v9295;

    // 0x1806da2dd: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4491;

    // 0x1806da2e4: sub rdi, rax
    rdi = t193;

    // 0x1806da2f1: add rdx, rdi
    rdx = t194;

    // 0x1806da2f4: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2938;

    // 0x1806da2fb: mov r10, qword ptr [rbp - 0x138]
    r10 = v7693;

    // 0x1806da302: or r10, r11
    r10 = v9363;

    // 0x1806da305: or r10, r8
    r10 = v9367;

    // 0x1806da308: mov r13, r8
    r13 = v9084;

    // 0x1806da30b: or r10, rsi
    r10 = v9374;

    // 0x1806da31b: or r10, rbx
    r10 = v9383;

    // 0x1806da31e: or r10, rcx
    r10 = v9400;

    // 0x1806da321: imul rdx, r10
    rdx = v9355;

    // 0x1806da325: add rsi, rdx
    rsi = t195;

    // 0x1806da332: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4517;

    // 0x1806da341: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4504;

    // 0x1806da34b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8028;

    // 0x1806da352: imul rax, rcx
    rax = v9444;

    // 0x1806da356: mov r14, rax
    r14 = v9454;

    // 0x1806da359: mov rax, rcx
    rax = v9452;

    // 0x1806da35c: mul rdx
    rax = v9432;

    // 0x1806da35f: add rdx, r14
    rdx = v9458;

    // 0x1806da380: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7286;

    // 0x1806da393: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7680;

    // 0x1806da3ae: or rsi, r9
    rsi = v9581;

    // 0x1806da3b1: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3116;

    // 0x1806da3b8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4900;

    // 0x1806da3bc: sub rax, rcx
    rax = v9595;

    // 0x1806da3c3: add rsi, rcx
    rsi = v9597;

    // 0x1806da3ce: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4240;

    // 0x1806da3d5: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4543;

    // 0x1806da3df: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v4263;

    // 0x1806da3ea: add rdx, rcx
    rdx = v9641;

    // 0x1806da3ed: add rdx, qword ptr [rbp - 0x1b0]
    rdx = v4715;

    // 0x1806da40e: imul rax, r10
    rax = v9683;

    // 0x1806da42f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4335;

    // 0x1806da436: mov rax, qword ptr [rbp - 0x58]
    rax = v6758;

    // 0x1806da43a: lea rdx, [rdi + rax]
    rdx = t196;

    // 0x1806da448: sub rcx, rdx
    rcx = t197;

    // 0x1806da44f: add rax, rcx
    rax = v9716;

    // 0x1806da45c: sub rsi, rax
    rsi = t198;

    // 0x1806da469: sub rax, rdx
    rax = t199;

    // 0x1806da46c: mov r8, qword ptr [rbp - 0x40]
    r8 = v7640;

    // 0x1806da470: add r8, rax
    r8 = t200;

    // 0x1806da473: add rax, qword ptr [rbp - 0x118]
    rax = t201;

    // 0x1806da47a: add rdx, rcx
    rdx = v9718;

    // 0x1806da47d: sub r8, rcx
    r8 = v9764;

    // 0x1806da480: sub rax, rcx
    rax = v9772;

    // 0x1806da487: add rdx, rsi
    rdx = v9780;

    // 0x1806da48a: sub r8, rsi
    r8 = v9788;

    // 0x1806da48d: sub rax, rsi
    rax = v9796;

    // 0x1806da49a: sub rcx, rdx
    rcx = t202;

    // 0x1806da49d: mov r9, rbx
    r9 = v9080;

    // 0x1806da4a4: sub r8, rcx
    r8 = v9816;

    // 0x1806da4a7: sub rax, rcx
    rax = v9824;

    // 0x1806da4aa: add rcx, rdx
    rcx = v9808;

    // 0x1806da4ad: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4045;

    // 0x1806da4b8: sub rax, r8
    rax = v9856;

    // 0x1806da4bb: add rcx, r8
    rcx = v9864;

    // 0x1806da4c8: add rdx, rcx
    rdx = t203;

    // 0x1806da4cb: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4027;

    // 0x1806da4d6: add rdx, rax
    rdx = v9896;

    // 0x1806da4ef: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v4303;

    // 0x1806da4fa: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4730;

    // 0x1806da501: sub rdx, rcx
    rdx = v9941;

    // 0x1806da504: add rcx, rax
    rcx = v9931;

    // 0x1806da511: add rax, rcx
    rax = v9959;

    // 0x1806da518: add rax, rdx
    rax = v9961;

    // 0x1806da523: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4586;

    // 0x1806da548: add rax, rcx
    rax = v10004;

    // 0x1806da54f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3105;

    // 0x1806da553: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7484;

    // 0x1806da557: add rdx, rbx
    rdx = t204;

    // 0x1806da55a: add rdx, rcx
    rdx = v10034;

    // 0x1806da55d: sub rdx, rax
    rdx = v10042;

    // 0x1806da56a: add rcx, rdx
    rcx = t205;

    // 0x1806da57b: add rdx, rdi
    rdx = v9714;

    // 0x1806da57e: add rdx, rax
    rdx = v10074;

    // 0x1806da592: add rax, rcx
    rax = v10092;

    // 0x1806da5a9: mov rcx, rdi
    rcx = v9714;

    // 0x1806da5ce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6873;

    // 0x1806da5d2: imul rax, rcx
    rax = t206;

    // 0x1806da5e0: imul rdx, rcx
    rdx = t207;

    // 0x1806da5ee: add rcx, rdx
    rcx = t208;

    // 0x1806da5f5: sub rdx, rcx
    rdx = v10175;

    // 0x1806da602: add rsi, rdx
    rsi = t209;

    // 0x1806da60a: sub rdx, rsi
    rdx = v10193;

    // 0x1806da617: add rdi, rdx
    rdi = t210;

    // 0x1806da61e: sub rdx, rdi
    rdx = v10215;

    // 0x1806da62b: add r8, rdx
    r8 = t211;

    // 0x1806da632: sub rdx, r8
    rdx = v10237;

    // 0x1806da63f: add r9, rdx
    r9 = t212;

    // 0x1806da646: sub rdx, r9
    rdx = v10259;

    // 0x1806da653: add r10, rdx
    r10 = t213;

    // 0x1806da65a: add rax, rbx
    rax = t214;

    // 0x1806da65d: add rax, rcx
    rax = v10303;

    // 0x1806da660: add rax, qword ptr [r12]
    rax = t215;

    // 0x1806da664: add rax, rsi
    rax = v10319;

    // 0x1806da667: add rax, rdi
    rax = v10327;

    // 0x1806da66a: add rax, r8
    rax = v10335;

    // 0x1806da66d: add rax, r9
    rax = v10343;

    // 0x1806da67a: add rcx, rax
    rcx = t216;

    // 0x1806da67d: add rcx, r10
    rcx = v10361;

    // 0x1806da687: pop rbp
    rbp = v2057;

    // 0x180395261: mov rsp, r12
    rsp = v8839;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8880;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8945;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9135;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9154;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9224;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9315;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9418;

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
    rax = v9611;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9699;

    // 0x180019c50: mov r15, r8
    r15 = v10409;

    // 0x180019c53: mov rbp, rdx
    rbp = v10419;

    // 0x180019c56: mov rsi, rcx
    rsi = v10417;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5313;

    // 0x180019c6b: mov rdi, r9
    rdi = v10431;

    // 0x180019c6e: imul rdi, rdx
    rdi = t217;

    // 0x180019c72: mov r8, rdi
    r8 = v10597;

    // 0x180019c75: shr r8, 0x20
    r8 = t218;

    // 0x180019c79: mov rcx, rdi
    rcx = v10597;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t219;

    // 0x180019c80: shr r8, cl
    r8 = t220;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10636;

    // 0x180019c97: sub rcx, r12
    rcx = v10638;

    // 0x180019ca3: xor rdi, r8
    rdi = t221;

    // 0x180019ca6: imul rdi, rdx
    rdi = t222;

    // 0x180019caa: xor rdi, r9
    rdi = t223;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10634;

    // 0x180019cb8: sub rcx, r13
    rcx = v10688;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v10591;

    // 0x180019cc4: sub rax, r13
    rax = v10636;

    // 0x180019cd1: imul rcx, rdi
    rcx = t224;

    // 0x180019cdf: xor r15, rcx
    r15 = t225;

    // 0x180019ce7: mov rbp, rax
    rbp = v10711;

    // 0x180019cea: mov ecx, r15d
    rcx = t226;

    // 0x180019cfa: imul rcx, rdi
    rcx = t227;

    // 0x180019d08: xor rdx, rcx
    rdx = t228;

    // 0x180019d0b: mov rcx, rdx
    rcx = v10765;

    // 0x180019d0e: xor rcx, rbp
    rcx = v10772;

    // 0x180019d11: add rbp, rax
    rbp = v10711;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v10709;

    // 0x180019d23: cmova rbp, rdx
    rbp = t229;

    // 0x180019d31: imul rax, rdi
    rax = t230;

    // 0x180019d44: xor rcx, r9
    rcx = t231;

    // 0x180019d47: xor rcx, rax
    rcx = t232;

    // 0x180019d54: imul rax, rdi
    rax = t233;

    // 0x180019d5f: sub r8, rax
    r8 = t234;

    // 0x180019d62: mov rdx, rbp
    rdx = v10818;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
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
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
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
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t256;
    *(uint8_t*)0x7fff001feebe = t257;
    *(uint8_t*)0x7fff001feebd = t258;
    *(uint8_t*)0x7fff001feebc = t259;
    *(uint8_t*)0x7fff001feebb = t260;
    *(uint8_t*)0x7fff001feeba = t261;
    *(uint8_t*)0x7fff001feeb9 = t262;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t263;
    *(uint8_t*)0x7fff001feec6 = t264;
    *(uint8_t*)0x7fff001feec5 = t265;
    *(uint8_t*)0x7fff001feec4 = t266;
    *(uint8_t*)0x7fff001feec3 = t267;
    *(uint8_t*)0x7fff001feec2 = t268;
    *(uint8_t*)0x7fff001feec1 = t269;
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
    *(uint8_t*)0x7fff001feee7 = t270;
    *(uint8_t*)0x7fff001feee6 = t271;
    *(uint8_t*)0x7fff001feee5 = t272;
    *(uint8_t*)0x7fff001feee4 = t273;
    *(uint8_t*)0x7fff001feee3 = t274;
    *(uint8_t*)0x7fff001feee2 = t275;
    *(uint8_t*)0x7fff001feee1 = t276;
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
    *(uint8_t*)0x7fff001feeff = t277;
    *(uint8_t*)0x7fff001feefe = t278;
    *(uint8_t*)0x7fff001feefd = t279;
    *(uint8_t*)0x7fff001feefc = t280;
    *(uint8_t*)0x7fff001feefb = t281;
    *(uint8_t*)0x7fff001feefa = t282;
    *(uint8_t*)0x7fff001feef9 = t283;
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
    *(uint8_t*)0x7fff001fef0f = t284;
    *(uint8_t*)0x7fff001fef0e = t285;
    *(uint8_t*)0x7fff001fef0d = t286;
    *(uint8_t*)0x7fff001fef0c = t287;
    *(uint8_t*)0x7fff001fef0b = t288;
    *(uint8_t*)0x7fff001fef0a = t289;
    *(uint8_t*)0x7fff001fef09 = t290;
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
    *(uint8_t*)0x7fff001fef37 = t291;
    *(uint8_t*)0x7fff001fef36 = t292;
    *(uint8_t*)0x7fff001fef35 = t293;
    *(uint8_t*)0x7fff001fef34 = t294;
    *(uint8_t*)0x7fff001fef33 = t295;
    *(uint8_t*)0x7fff001fef32 = t296;
    *(uint8_t*)0x7fff001fef31 = t297;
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
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t305;
    *(uint8_t*)0x7fff001fef7e = t306;
    *(uint8_t*)0x7fff001fef7d = t307;
    *(uint8_t*)0x7fff001fef7c = t308;
    *(uint8_t*)0x7fff001fef7b = t309;
    *(uint8_t*)0x7fff001fef7a = t310;
    *(uint8_t*)0x7fff001fef79 = t311;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t312;
    *(uint8_t*)0x7fff001fefbe = t313;
    *(uint8_t*)0x7fff001fefbd = t314;
    *(uint8_t*)0x7fff001fefbc = t315;
    *(uint8_t*)0x7fff001fefbb = t316;
    *(uint8_t*)0x7fff001fefba = t317;
    *(uint8_t*)0x7fff001fefb9 = t318;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fda49: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18126b788: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18126b793: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x396b959fb44f7afa713756d450c33dab;

    // 0x18126b7a9: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1806d8e47: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806d8e5a: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t319;
    *(uint8_t*)0x7fff001fed36 = t320;
    *(uint8_t*)0x7fff001fed35 = t321;
    *(uint8_t*)0x7fff001fed34 = t322;
    *(uint8_t*)0x7fff001fed33 = t323;
    *(uint8_t*)0x7fff001fed32 = t324;
    *(uint8_t*)0x7fff001fed31 = t325;
    *(uint64_t*)0x7fff001fed30 = v2813;

    // 0x1806d8e79: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t326;
    *(uint8_t*)0x7fff001fedae = t327;
    *(uint8_t*)0x7fff001fedad = t328;
    *(uint8_t*)0x7fff001fedac = t329;
    *(uint8_t*)0x7fff001fedab = t330;
    *(uint8_t*)0x7fff001fedaa = t331;
    *(uint8_t*)0x7fff001feda9 = t332;
    *(uint64_t*)0x7fff001feda8 = v2839;

    // 0x1806d8e87: cmp rcx, rax
    *(bytes<0>*)<sym> = t333;

    // 0x1806d8e8a: mov eax, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x1806d8e8d: adc eax, 0
    *(bytes<0>*)<sym> = t335;

    // 0x1806d8e9a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x1806d8eb2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xee519d1160e0aff9;

    // 0x1806d8eb8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2938;

    // 0x1806d8ecb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xee519d1160e0affa;

    // 0x1806d8ed1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2968;

    // 0x1806d8ee3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2991;

    // 0x1806d8ef3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb096672ac8b24f74;

    // 0x1806d8ef9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3023;

    // 0x1806d8f09: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb096672ac8b24f73;

    // 0x1806d8f0f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3053;

    // 0x1806d8f20: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaac9ced433547108;

    // 0x1806d8f34: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3087;

    // 0x1806d8f72: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v3105;

    // 0x1806d8f7c: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3116;

    // 0x1806d8f89: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d8f8f: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806d8fa3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x17fffb669;

    // 0x1806d915a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3786;

    // 0x1806d9179: cmp r14, rax
    *(bytes<0>*)<sym> = t343;

    // 0x1806d918c: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3726;

    // 0x1806d91b5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v3830;

    // 0x1806d91c3: cmp r14, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x1806d9202: cmp r15, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x1806d9208: mov esi, edx
    *(bytes<0>*)<sym> = t360;

    // 0x1806d9210: movzx esi, sil
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x1806d9217: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4027;

    // 0x1806d9222: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4045;

    // 0x1806d922f: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4060;

    // 0x1806d926f: movzx ecx, al
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x1806d9275: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4143;

    // 0x1806d9281: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t365;
    *(uint8_t*)0x7fff001feca6 = t366;
    *(uint8_t*)0x7fff001feca5 = t367;
    *(uint8_t*)0x7fff001feca4 = t368;
    *(uint8_t*)0x7fff001feca3 = t369;
    *(uint8_t*)0x7fff001feca2 = t370;
    *(uint8_t*)0x7fff001feca1 = t371;
    *(uint64_t*)0x7fff001feca0 = v4161;

    // 0x1806d928e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4178;

    // 0x1806d92cc: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4240;

    // 0x1806d92e0: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4263;

    // 0x1806d92ea: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4282;

    // 0x1806d930f: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0xea;
    *(uint8_t*)0x7fff001fec66 = 0x64;
    *(uint8_t*)0x7fff001fec65 = 0x85;
    *(uint8_t*)0x7fff001fec64 = 0xca;
    *(uint8_t*)0x7fff001fec63 = 0x34;
    *(uint8_t*)0x7fff001fec62 = 0xb2;
    *(uint8_t*)0x7fff001fec61 = 0xc6;
    *(uint64_t*)0x7fff001fec60 = v4303;

    // 0x1806d9316: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v3371;

    // 0x1806d9320: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xc;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0xd2;
    *(uint8_t*)0x7fff001fed24 = 0x35;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0x84;
    *(uint8_t*)0x7fff001fed21 = 0x14;
    *(uint64_t*)0x7fff001fed20 = v4335;

    // 0x1806d932b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t372;
    *(uint8_t*)0x7fff001fede6 = t373;
    *(uint8_t*)0x7fff001fede5 = t374;
    *(uint8_t*)0x7fff001fede4 = t375;
    *(uint8_t*)0x7fff001fede3 = t376;
    *(uint8_t*)0x7fff001fede2 = t377;
    *(uint8_t*)0x7fff001fede1 = t378;
    *(uint64_t*)0x7fff001fede0 = v4348;

    // 0x1806d9333: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4361;

    // 0x1806d933b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4374;

    // 0x1806d9343: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t379;
    *(uint8_t*)0x7fff001fed96 = t380;
    *(uint8_t*)0x7fff001fed95 = t381;
    *(uint8_t*)0x7fff001fed94 = t382;
    *(uint8_t*)0x7fff001fed93 = t383;
    *(uint8_t*)0x7fff001fed92 = t384;
    *(uint8_t*)0x7fff001fed91 = t385;
    *(uint64_t*)0x7fff001fed90 = v4387;

    // 0x1806d934e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4400;

    // 0x1806d9356: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4413;

    // 0x1806d9361: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4426;

    // 0x1806d936c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4439;

    // 0x1806d9377: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t386;
    *(uint8_t*)0x7fff001fed7e = t387;
    *(uint8_t*)0x7fff001fed7d = t388;
    *(uint8_t*)0x7fff001fed7c = t389;
    *(uint8_t*)0x7fff001fed7b = t390;
    *(uint8_t*)0x7fff001fed7a = t391;
    *(uint8_t*)0x7fff001fed79 = t392;
    *(uint64_t*)0x7fff001fed78 = v4452;

    // 0x1806d9385: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t393;
    *(uint8_t*)0x7fff001fecb6 = t394;
    *(uint8_t*)0x7fff001fecb5 = t395;
    *(uint8_t*)0x7fff001fecb4 = t396;
    *(uint8_t*)0x7fff001fecb3 = t397;
    *(uint8_t*)0x7fff001fecb2 = t398;
    *(uint8_t*)0x7fff001fecb1 = t399;
    *(uint64_t*)0x7fff001fecb0 = v4465;

    // 0x1806d9393: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t400;
    *(uint8_t*)0x7fff001fed46 = t401;
    *(uint8_t*)0x7fff001fed45 = t402;
    *(uint8_t*)0x7fff001fed44 = t403;
    *(uint8_t*)0x7fff001fed43 = t404;
    *(uint8_t*)0x7fff001fed42 = t405;
    *(uint8_t*)0x7fff001fed41 = t406;
    *(uint64_t*)0x7fff001fed40 = v4478;

    // 0x1806d93a1: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t407;
    *(uint8_t*)0x7fff001fecae = t408;
    *(uint8_t*)0x7fff001fecad = t409;
    *(uint8_t*)0x7fff001fecac = t410;
    *(uint8_t*)0x7fff001fecab = t411;
    *(uint8_t*)0x7fff001fecaa = t412;
    *(uint8_t*)0x7fff001feca9 = t413;
    *(uint64_t*)0x7fff001feca8 = v4491;

    // 0x1806d93af: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4504;

    // 0x1806d93bd: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4517;

    // 0x1806d93cb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t414;
    *(uint8_t*)0x7fff001fecbe = t415;
    *(uint8_t*)0x7fff001fecbd = t416;
    *(uint8_t*)0x7fff001fecbc = t417;
    *(uint8_t*)0x7fff001fecbb = t418;
    *(uint8_t*)0x7fff001fecba = t419;
    *(uint8_t*)0x7fff001fecb9 = t420;
    *(uint64_t*)0x7fff001fecb8 = v4530;

    // 0x1806d93d9: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4543;

    // 0x1806d93e7: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4556;

    // 0x1806d93fc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x71;
    *(uint8_t*)0x7fff001fed1e = 0x37;
    *(uint8_t*)0x7fff001fed1d = 0x56;
    *(uint8_t*)0x7fff001fed1c = 0xd4;
    *(uint8_t*)0x7fff001fed1b = 0x50;
    *(uint8_t*)0x7fff001fed1a = 0xc3;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4571;

    // 0x1806d9411: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4586;

    // 0x1806d9420: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x8b = t376;
    *(uint8_t*)0x8a = t377;
    *(uint8_t*)0x89 = t378;
    *(uint8_t*)0x88 = t421;
    *(uint32_t*)0x88 = t422;

    // 0x1806d9462: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4655;

    // 0x1806d947b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4687;

    // 0x1806d949f: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4715;

    // 0x1806d94a9: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x23;
    *(uint8_t*)0x7fff001fec5e = 0xd0;
    *(uint8_t*)0x7fff001fec5d = 0x1b;
    *(uint8_t*)0x7fff001fec5c = 0x69;
    *(uint8_t*)0x7fff001fec5b = 0xe9;
    *(uint8_t*)0x7fff001fec5a = 0x2;
    *(uint8_t*)0x7fff001fec59 = 0x41;
    *(uint64_t*)0x7fff001fec58 = v4730;

    // 0x1806d94b0: cmp rcx, rax
    *(bytes<0>*)<sym> = t423;

    // 0x1806d94b3: adc r8d, 0
    *(bytes<0>*)<sym> = t424;

    // 0x1806d9521: cmp r8, rsi
    *(bytes<0>*)<sym> = t425;

    // 0x1806d9524: mov esi, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x1806d9526: adc esi, 0
    *(bytes<0>*)<sym> = t427;

    // 0x1806d9540: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaac9ced433547107;

    // 0x1806d9546: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4933;

    // 0x1806d956d: mov dword ptr [rax + rsi], edx
    *(uint8_t*)0x7fff001fec33 = 0xda;
    *(uint8_t*)0x7fff001fec32 = 0x13;
    *(uint8_t*)0x7fff001fec31 = 0x2;
    *(uint8_t*)0x7fff001fec30 = 0x83;
    *(uint32_t*)0x7fff001fec30 = 0xda130283;

    // 0x1806d95ad: cmp rdx, rsi
    *(bytes<0>*)<sym> = t428;

    // 0x1806d95b0: adc ecx, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1806d95be: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5080;

    // 0x1806d963a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xc9;
    *(uint8_t*)0x7fff001fecd6 = 0xd6;
    *(uint8_t*)0x7fff001fecd5 = 0xd;
    *(uint8_t*)0x7fff001fecd4 = 0xa7;
    *(uint8_t*)0x7fff001fecd3 = 0x3f;
    *(uint8_t*)0x7fff001fecd2 = 0xc4;
    *(uint8_t*)0x7fff001fecd1 = 0x7a;
    *(uint64_t*)0x7fff001fecd0 = v5236;

    // 0x1806d9641: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x4f;
    *(uint8_t*)0x7fff001fed56 = 0x9e;
    *(uint8_t*)0x7fff001fed55 = 0x63;
    *(uint8_t*)0x7fff001fed54 = 0xa5;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0xfd;
    *(uint8_t*)0x7fff001fed51 = 0x6a;
    *(uint64_t*)0x7fff001fed50 = v2919;

    // 0x1806d967c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5313;

    // 0x1806d968d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5336;

    // 0x1806d9695: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5354;

    // 0x1806d96a6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xca;
    *(uint8_t*)0x7fff001fedee = 0x83;
    *(uint8_t*)0x7fff001feded = 0x38;
    *(uint8_t*)0x7fff001fedec = 0x6;
    *(uint64_t*)0x7fff001fede8 = v5375;

    // 0x1806d96d4: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4900;

    // 0x1806d96df: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d96e8: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d971d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d9736: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d9742: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d9794: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d97a6: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d97b4: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d983e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d9844: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1806d988b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d9891: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1806d98aa: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5900;

    // 0x1806d98e2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d98e8: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1806d98f6: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1806d9944: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xda;
    *(uint8_t*)0x7fff001fecea = 0x13;
    *(uint8_t*)0x7fff001fece9 = 0x2;
    *(uint64_t*)0x7fff001fece8 = v6340;

    // 0x1806d99f9: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xbe;
    *(uint8_t*)0x7fff001fecf6 = 0x56;
    *(uint8_t*)0x7fff001fecf5 = 0x2c;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xf5;
    *(uint8_t*)0x7fff001fecf1 = 0xe3;
    *(uint64_t*)0x7fff001fecf0 = v6541;

    // 0x1806d9ab1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t430;
    *(uint8_t*)0x7fff001fedde = t431;
    *(uint8_t*)0x7fff001feddd = t432;
    *(uint8_t*)0x7fff001feddc = t433;
    *(uint8_t*)0x7fff001feddb = t434;
    *(uint8_t*)0x7fff001fedda = t435;
    *(uint8_t*)0x7fff001fedd9 = t436;
    *(uint64_t*)0x7fff001fedd8 = v6758;

    // 0x1806d9b01: cmp r11, rax
    *(bytes<0>*)<sym> = t437;

    // 0x1806d9b0c: and eax, esi
    *(bytes<0>*)<sym> = t438;

    // 0x1806d9b0e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v6873;

    // 0x1806d9b20: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6899;

    // 0x1806d9c61: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xf208aef61ed5f251;

    // 0x1806d9c67: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7286;

    // 0x1806d9c76: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1806d9d14: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t446;
    *(uint8_t*)0x7fff001fedc6 = t447;
    *(uint8_t*)0x7fff001fedc5 = t448;
    *(uint8_t*)0x7fff001fedc4 = t449;
    *(uint8_t*)0x7fff001fedc3 = t450;
    *(uint8_t*)0x7fff001fedc2 = t451;
    *(uint8_t*)0x7fff001fedc1 = t452;
    *(uint64_t*)0x7fff001fedc0 = v7484;

    // 0x1806d9d67: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t453;
    *(uint8_t*)0x7fff001fed0e = t454;
    *(uint8_t*)0x7fff001fed0d = t455;
    *(uint8_t*)0x7fff001fed0c = t456;
    *(uint8_t*)0x7fff001fed0b = t457;
    *(uint8_t*)0x7fff001fed0a = t458;
    *(uint8_t*)0x7fff001fed09 = t459;
    *(uint64_t*)0x7fff001fed08 = v7610;

    // 0x1806d9d85: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0xc3;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v7640;

    // 0x1806d9d9d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7680;

    // 0x1806d9da4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7693;

    // 0x1806d9dc9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7745;

    // 0x1806d9dd0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7764;

    // 0x1806d9e1b: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7385;

    // 0x1806d9e3d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t460;
    *(uint8_t*)0x7fff001fed96 = t461;
    *(uint8_t*)0x7fff001fed95 = t462;
    *(uint8_t*)0x7fff001fed94 = t463;
    *(uint8_t*)0x7fff001fed93 = t464;
    *(uint8_t*)0x7fff001fed92 = t465;
    *(uint8_t*)0x7fff001fed91 = t466;
    *(uint64_t*)0x7fff001fed90 = v7902;

    // 0x1806d9e91: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7349;

    // 0x1806d9eab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8038;

    // 0x1806d9eb2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8057;

    // 0x1806d9f19: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8028;

    // 0x1806d9f30: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8178;

    // 0x1806d9f3a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8197;

    // 0x1806da030: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8472;

    // 0x1806da091: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8552;

    // 0x1806da0a5: lea edi, [r9 + rcx]
    *(bytes<0>*)<sym> = t467;

    // 0x1806da0a9: and edi, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1806da0c1: cmp edx, edi
    *(bytes<0>*)<sym> = t469;

    // 0x1806da0c7: add r12d, r8d
    *(bytes<0>*)<sym> = t470;

    // 0x1806da0dc: and eax, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1806da0f3: cmp esi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1806da0fb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t471;

    // 0x1806da105: mov esi, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1806da107: and esi, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x1806da10a: or esi, edi
    *(bytes<0>*)<sym> = t475;

    // 0x1806da10c: add esi, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1806da11a: and edx, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x1806da139: xor r9d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x1806da13c: cmp ebx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1806da14c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v8841;

    // 0x1806da154: mov qword ptr [r12 + 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v8854;

    // 0x1806da15d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8867;

    // 0x1806da169: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v8880;

    // 0x1806da172: mov qword ptr [r12 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8893;

    // 0x1806da17b: mov qword ptr [r12 + 0x60], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8906;

    // 0x1806da187: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8919;

    // 0x1806da193: mov qword ptr [r12 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8932;

    // 0x1806da19f: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8945;

    // 0x1806da1ad: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t477;

    // 0x1806da1be: movzx eax, al
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1806da22c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
    *(uint64_t*)0x7fff001feec0 = v9135;

    // 0x1806da23b: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
    *(uint64_t*)0x7fff001feef8 = v9154;

    // 0x1806da27c: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t510;
    *(uint8_t*)0x7fff001fef0e = t511;
    *(uint8_t*)0x7fff001fef0d = t512;
    *(uint8_t*)0x7fff001fef0c = t513;
    *(uint8_t*)0x7fff001fef0b = t514;
    *(uint8_t*)0x7fff001fef0a = t515;
    *(uint8_t*)0x7fff001fef09 = t516;
    *(uint64_t*)0x7fff001fef08 = v9224;

    // 0x1806da2c4: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v9315;

    // 0x1806da368: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v9418;

    // 0x1806da370: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9475;

    // 0x1806da378: mov qword ptr [r12 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v9483;

    // 0x1806da3c6: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v9611;

    // 0x1806da3f4: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9653;

    // 0x1806da3fc: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9634;

    // 0x1806da427: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9699;

    // 0x1806da4d9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v9910;

    // 0x1806da51b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9973;

    // 0x1806da595: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10104;

    // 0x1806da5bc: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v10146;

    // 0x180395264: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x180395269;

    // 0x180395271: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x180395276;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t538;
    *(uint8_t*)0x7fff001feff6 = t539;
    *(uint8_t*)0x7fff001feff5 = t540;
    *(uint8_t*)0x7fff001feff4 = t541;
    *(uint8_t*)0x7fff001feff3 = t542;
    *(uint8_t*)0x7fff001feff2 = t543;
    *(uint8_t*)0x7fff001feff1 = t544;
    *(uint64_t*)0x7fff001feff0 = v10425;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t545;
    *(uint8_t*)0x7fff001fefee = t546;
    *(uint8_t*)0x7fff001fefed = t547;
    *(uint8_t*)0x7fff001fefec = t548;
    *(uint8_t*)0x7fff001fefeb = t549;
    *(uint8_t*)0x7fff001fefea = t550;
    *(uint8_t*)0x7fff001fefe9 = t551;
    *(uint64_t*)0x7fff001fefe8 = v10429;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t552;
    *(uint8_t*)0x7fff001fefe6 = t553;
    *(uint8_t*)0x7fff001fefe5 = t554;
    *(uint8_t*)0x7fff001fefe4 = t555;
    *(uint8_t*)0x7fff001fefe3 = t556;
    *(uint8_t*)0x7fff001fefe2 = t557;
    *(uint8_t*)0x7fff001fefe1 = t558;
    *(uint64_t*)0x7fff001fefe0 = v10449;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10439;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t559;
    *(uint8_t*)0x7fff001fefd6 = t560;
    *(uint8_t*)0x7fff001fefd5 = t561;
    *(uint8_t*)0x7fff001fefd4 = t562;
    *(uint8_t*)0x7fff001fefd3 = t563;
    *(uint8_t*)0x7fff001fefd2 = t564;
    *(uint8_t*)0x7fff001fefd1 = t565;
    *(uint64_t*)0x7fff001fefd0 = v10445;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t566;
    *(uint8_t*)0x7fff001fefce = t567;
    *(uint8_t*)0x7fff001fefcd = t568;
    *(uint8_t*)0x7fff001fefcc = t569;
    *(uint8_t*)0x7fff001fefcb = t570;
    *(uint8_t*)0x7fff001fefca = t571;
    *(uint8_t*)0x7fff001fefc9 = t572;
    *(uint64_t*)0x7fff001fefc8 = v10403;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t573;
    *(uint8_t*)0x7fff001fefc6 = t574;
    *(uint8_t*)0x7fff001fefc5 = t575;
    *(uint8_t*)0x7fff001fefc4 = t576;
    *(uint8_t*)0x7fff001fefc3 = t577;
    *(uint8_t*)0x7fff001fefc2 = t578;
    *(uint8_t*)0x7fff001fefc1 = t579;
    *(uint64_t*)0x7fff001fefc0 = v10459;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t580;
    *(uint8_t*)0x7fff001fefbe = t581;
    *(uint8_t*)0x7fff001fefbd = t582;
    *(uint8_t*)0x7fff001fefbc = t583;
    *(uint8_t*)0x7fff001fefbb = t584;
    *(uint8_t*)0x7fff001fefba = t585;
    *(uint8_t*)0x7fff001fefb9 = t586;
    *(uint64_t*)0x7fff001fefb8 = v10437;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10591;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10591;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v10585;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10690;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t594;
    *(uint8_t*)0x7fff001fef86 = t595;
    *(uint8_t*)0x7fff001fef85 = t596;
    *(uint8_t*)0x7fff001fef84 = t597;
    *(uint8_t*)0x7fff001fef83 = t598;
    *(uint8_t*)0x7fff001fef82 = t599;
    *(uint8_t*)0x7fff001fef81 = t600;
    *(uint64_t*)0x7fff001fef80 = v10587;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t601;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10709;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t603;
    *(uint8_t*)0x7fff001fefa6 = t604;
    *(uint8_t*)0x7fff001fefa5 = t605;
    *(uint8_t*)0x7fff001fefa4 = t606;
    *(uint8_t*)0x7fff001fefa3 = t607;
    *(uint8_t*)0x7fff001fefa2 = t608;
    *(uint8_t*)0x7fff001fefa1 = t609;
    *(uint64_t*)0x7fff001fefa0 = v10431;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;
```
