# Devirtualized pseudocode — chain driver_1404527ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404527ec` |
| seed | `0x1d99c0f267dc6190` |
| insns_emulated | `4000` |
| expected_insns | `7205` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142003838` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3584 |
| raw mem_writes | 2601 |
| stmts after lifting | 6184 |
| constant-only writes before fold | 4489 |
| constant-only writes after fold  | 4489 |
| byte-stores coalesced | 241 |
| stmts killed by DCE | 2916 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x1801ddd
   rcx = 0x4
   rdx = 0xa1c86b38f1ea3e59
   r12 = 0x47301ee7af4d3a21
   r13 = 0x86468866a002599
   rsp = 0x7fff001fe900
   rip = 0x142003842
```

## CSE common sub-expressions

```
    t1 = (v3622 * v3635)
    t2 = (v3652 + v3637)
    t3 = (v3686 + v2057)
    t4 = (v3711 + v2059)
    t5 = (v13640 * v4568)
    t6 = (v13693 >> 0x38)
    t7 = (v13702 >> 0x1c)
    t8 = zext<?>(v13711)
    t9 = zext<?>(v13716)
   t10 = zext<?>(v13724)
   t11 = zext<?>(v13727)
   t12 = zext<?>(v13735)
   t13 = zext<?>(v13751)
   t14 = zext<?>(v13762)
   t15 = concat(0x0, ((v13782 == 0) ? 0x1 : 0x0))
   t16 = zext<?>(v13786)
   t17 = concat(extract<63:8>(v13787), ((v13794 == 0) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v13794 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0)))
   t21 = concat(extract<63:8>(v13695), (extract<7:0>(v13695) + zext<?>(v13816)))
   t22 = (v13752 << 0x1c)
   t23 = (v13736 | v13830)
   t24 = zext<?>(v13845)
   t25 = (v13846 << 0x38)
   t26 = (v13837 & v12706)
   t27 = (v13855 | v13848)
   t28 = (v13871 ^ v13869)
   t29 = (v13873 * v13869)
   t30 = (v13884 >> 0x3c)
   t31 = (v13893 >> 0x20)
   t32 = (v13895 >> (zext<64>(extract<7:0>(v13886)) & 0x3f))
   t33 = (v13911 ^ v13909)
   t34 = (v13913 * v13909)
   t35 = (v13924 >> 0x3c)
   t36 = (v13933 >> 0x20)
   t37 = (v13935 >> (zext<64>(extract<7:0>(v13926)) & 0x3f))
   t38 = (v13951 ^ v13949)
   t39 = (v13953 * v13949)
   t40 = (v13964 >> 0x3c)
   t41 = (v13973 >> 0x20)
   t42 = (v13975 >> (zext<64>(extract<7:0>(v13966)) & 0x3f))
   t43 = (v13862 ^ v13989)
   t44 = (v13991 * v13989)
   t45 = (v14002 >> 0x3c)
   t46 = (v14011 >> 0x20)
   t47 = (v14013 >> (zext<64>(extract<7:0>(v14004)) & 0x3f))
   t48 = concat(0x3f0971, (0x1e + (extract<7:0>(v13695) + zext<?>(v13816))))
   t49 = concat(0x3f0971, ((0x1e + (extract<7:0>(v13695) + zext<?>(v13816))) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))))
   t50 = concat(0x3f0971, (((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb))
   t51 = concat(0x3f0971, ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))
   t52 = (v14054 + v4568)
   t53 = (v14088 >> 0x3f)
   t54 = zext<?>(v14103)
   t55 = concat(extract<63:8>(v14104), (extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)))
   t56 = concat(extract<63:8>(v14104), ((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)))
   t57 = (v13902 ^ v13880)
   t58 = (v13942 ^ v13920)
   t59 = (v14127 * v14134)
   t60 = (v14120 * v14140)
   t61 = (v14136 ^ v14142)
   t62 = (v14153 ^ v14146)
   t63 = (v13982 ^ v13960)
   t64 = (v14162 * v14169)
   t65 = (v14171 ^ v14142)
   t66 = (v14182 ^ v14175)
   t67 = (v14184 | v14155)
   t68 = (v14020 ^ v13998)
   t69 = (v14198 * v14205)
   t70 = (v14207 ^ v14142)
   t71 = (v14218 ^ v14211)
   t72 = (v14220 | v14191)
   t73 = concat(extract<63:8>(v14104), ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))))
   t74 = concat(extract<63:8>(v14191), ((v14232 == 0) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v14191), (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)))))
   t76 = concat(extract<63:8>(v14096), (extract<7:0>(v14096) & (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))))))
   t77 = concat(extract<63:8>(v14096), ((extract<7:0>(v14096) & (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))))) ^ (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))))))
   t78 = (v14261 * v4477)
   t79 = (v14263 & v14278)
   t80 = (v14289 ^ v14287)
   t81 = (v14293 * v14287)
   t82 = (v14304 >> 0x3c)
   t83 = (v14313 >> 0x20)
   t84 = (v14315 >> (zext<64>(extract<7:0>(v14306)) & 0x3f))
   t85 = (v14331 ^ v14329)
   t86 = (v14333 * v14329)
   t87 = (v14344 >> 0x3c)
   t88 = (v14353 >> 0x20)
   t89 = (v14355 >> (zext<64>(extract<7:0>(v14346)) & 0x3f))
   t90 = zext<?>(v14370)
   t91 = (v13382 | v14371)
   t92 = (v14391 * v14384)
   t93 = (v14393 + v13343)
   t94 = (v14322 ^ v14300)
   t95 = (v14405 * v14287)
   t96 = (v14362 ^ v14340)
   t97 = (v14418 * v14329)
   t98 = (v14437 - v14439)
   t99 = (v14449 - v14435)
  t100 = (v14425 ^ v14416)
  t101 = (v14468 ^ v14459)
  t102 = concat(extract<63:8>(v14459), ((v14475 == 1) ? 0x1 : 0x0))
  t103 = (v14501 ^ v14488)
  t104 = (v14509 * v14488)
  t105 = (v14520 >> 0x3c)
  t106 = (v14529 >> 0x20)
  t107 = (v14531 >> (zext<64>(extract<7:0>(v14522)) & 0x3f))
  t108 = (v14538 ^ v14516)
  t109 = (v14545 * v14488)
  t110 = (v14552 ^ v14466)
  t111 = (v14574 ^ v14556)
  t112 = concat(extract<63:8>(v14291), ((v14581 == 1) ? 0x1 : 0x0))
  t113 = (v14596 ^ v14594)
  t114 = (v14604 * v14594)
  t115 = (v14615 >> 0x3c)
  t116 = (v14624 >> 0x20)
  t117 = (v14626 >> (zext<64>(extract<7:0>(v14617)) & 0x3f))
  t118 = zext<?>(v14640)
  t119 = concat(extract<63:8>(v14641), (((v14581 == 1) ? 0x1 : 0x0) & ((v14475 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v14651)
  t121 = (v14633 ^ v14611)
  t122 = (v14654 * v14594)
  t123 = (v14661 ^ v14466)
  t124 = (v14672 ^ v14665)
  t125 = concat(0x0, ((v14679 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v14703)
  t127 = (v14384 | v14704)
  t128 = (v14722 * v14451)
  t129 = (v14729 + v14441)
  t130 = zext<?>(v14741)
  t131 = zext<?>(v14746)
  t132 = (v14758 >> 0x1c)
  t133 = concat(0x0, ((v14776 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v14784)
  t135 = (v14793 << 0x1c)
  t136 = (v14747 | v14795)
  t137 = (v14809 >> 0x38)
  t138 = concat(extract<63:8>(v14291), ((v14823 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((v14776 == 1) ? 0x1 : 0x0) & ((v14823 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, ((((v14776 == 1) ? 0x1 : 0x0) & ((v14823 == 1) ? 0x1 : 0x0)) + extract<7:0>(v14811)))
  t141 = zext<?>(v14955)
  t142 = (v14956 << 0x38)
  t143 = (v14802 & v14965)
  t144 = (v14967 | v14958)
  t145 = (v15003 - v14974)
  t146 = (v14974 - v15024)
  t147 = (v15368 ^ v15366)
  t148 = (v15370 * v15366)
  t149 = (v15381 >> 0x3c)
  t150 = (v15390 >> 0x20)
  t151 = (v15392 >> (zext<64>(extract<7:0>(v15383)) & 0x3f))
  t152 = (v15408 ^ v15406)
  t153 = (v15410 * v15406)
  t154 = (v15421 >> 0x3c)
  t155 = (v15430 >> 0x20)
  t156 = (v15432 >> (zext<64>(extract<7:0>(v15423)) & 0x3f))
  t157 = (v15446 | v14704)
  t158 = (v15448 | v14371)
  t159 = (v15455 | v13364)
  t160 = (v15462 | v15469)
  t161 = (v15476 * v15005)
  t162 = (v15483 + v15026)
  t163 = (v15399 ^ v15377)
  t164 = (v15525 * v15366)
  t165 = (v15439 ^ v15417)
  t166 = (v15536 * v15406)
  t167 = (v15532 ^ v15543)
  t168 = (v15571 ^ v15564)
  t169 = concat(0x0, ((v15585 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v15600)
  t171 = (v15612 ^ v15610)
  t172 = (v15614 * v15610)
  t173 = (v15625 >> 0x3c)
  t174 = (v15634 >> 0x20)
  t175 = (v15636 >> (zext<64>(extract<7:0>(v15627)) & 0x3f))
  t176 = (v15643 ^ v15621)
  t177 = (v15650 * v15610)
  t178 = (v15657 ^ v15543)
  t179 = (v15668 ^ v15661)
  t180 = concat(extract<63:8>(v15621), ((v15675 == 1) ? 0x1 : 0x0))
  t181 = (v14435 ^ v15688)
  t182 = (v15696 * v15688)
  t183 = (v15707 >> 0x3c)
  t184 = (v15716 >> 0x20)
  t185 = (v15718 >> (zext<64>(extract<7:0>(v15709)) & 0x3f))
  t186 = zext<?>(v15732)
  t187 = concat(extract<63:8>(v15733), (((v15675 == 1) ? 0x1 : 0x0) & ((v15585 == 1) ? 0x1 : 0x0)))
  t188 = zext<?>(v15743)
  t189 = (v15725 ^ v15703)
  t190 = (v15746 * v15688)
  t191 = (v15753 ^ v15543)
  t192 = (v15764 ^ v15757)
  t193 = concat(0x0, ((v15778 == 1) ? 0x1 : 0x0))
  t194 = (v15804 ^ v15800)
  t195 = (v15806 * v15800)
  t196 = (v15817 >> 0x3c)
  t197 = (v15826 >> 0x20)
  t198 = (v15828 >> (zext<64>(extract<7:0>(v15819)) & 0x3f))
  t199 = (v15844 ^ v15842)
  t200 = (v15846 * v15842)
  t201 = (v15857 >> 0x3c)
  t202 = (v15866 >> 0x20)
  t203 = (v15868 >> (zext<64>(extract<7:0>(v15859)) & 0x3f))
  t204 = zext<?>(v15904)
  t205 = zext<?>(v15912)
  t206 = (v15835 ^ v15813)
  t207 = (v15931 * v15800)
  t208 = (v15875 ^ v15853)
  t209 = (v15942 * v15842)
  t210 = (v15517 * v15913)
  t211 = (v15968 - v15953)
  t212 = (v15949 ^ v15938)
  t213 = (v15989 ^ v15982)
  t214 = (v16011 ^ v16009)
  t215 = (v16017 * v16009)
  t216 = (v16028 >> 0x3c)
  t217 = (v16037 >> 0x20)
  t218 = (v16039 >> (zext<64>(extract<7:0>(v16030)) & 0x3f))
  t219 = (v16046 ^ v16024)
  t220 = (v16053 * v16009)
  t221 = (v16060 ^ v15938)
  t222 = (v16071 ^ v16064)
  t223 = (v16093 ^ v16091)
  t224 = (v16099 * v16091)
  t225 = (v16110 >> 0x3c)
  t226 = (v16119 >> 0x20)
  t227 = (v16121 >> (zext<64>(extract<7:0>(v16112)) & 0x3f))
  t228 = (v16128 ^ v16106)
  t229 = (v16135 * v16091)
  t230 = (v16142 ^ v15938)
  t231 = (v16153 ^ v16146)
  t232 = (v15802 ^ v16177)
  t233 = (v16179 * v16177)
  t234 = (v16201 >> 0x3c)
  t235 = (v16186 >> 0x20)
  t236 = (v16210 >> (zext<64>(extract<7:0>(v16203)) & 0x3f))
  t237 = (v16365 ^ v16363)
  t238 = (v16367 * v16363)
  t239 = (v16378 >> 0x3c)
  t240 = (v16387 >> 0x20)
  t241 = (v16389 >> (zext<64>(extract<7:0>(v16380)) & 0x3f))
  t242 = (v16396 ^ v16374)
  t243 = (v16403 * v16363)
  t244 = (v16410 ^ v14466)
  t245 = concat(0x0, ((v16078 == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((v16078 == 1) ? 0x1 : 0x0) & ((v15996 == 1) ? 0x1 : 0x0)))
  t247 = concat(0x0, ((((v16078 == 1) ? 0x1 : 0x0) & ((v15996 == 1) ? 0x1 : 0x0)) & ((v16160 == 1) ? 0x1 : 0x0)))
  t248 = zext<?>(v16995)
  t249 = (v16217 ^ v16186)
  t250 = (v17016 * v17023)
  t251 = (v17025 ^ v15938)
  t252 = (v17029 - v17036)
  t253 = (v17052 + v17044)
  t254 = (v17172 - v17086)
  t255 = (v17182 + v17174)
  t256 = (v17196 - v17086)
  t257 = (v17198 + v17157)
  t258 = (v17222 + v17214)
  t259 = (v17234 + v16423)
  t260 = (v17242 - v17274)
  t261 = (v17333 + v17325)
  t262 = (v17358 - v17274)
  t263 = (v17437 + v17449)
  t264 = (v17086 + v4425)
  t265 = (v17489 + v17530)
  t266 = (v17561 * v17568)
  t267 = (v17568 * v17574)
  t268 = (v17580 * v15913)
  t269 = (v17576 + v17582)
  t270 = (v17570 - v17582)
  t271 = (v17602 - v17582)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v3622)
  t357 = extract<55:48>(v3622)
  t358 = extract<47:40>(v3622)
  t359 = extract<39:32>(v3622)
  t360 = extract<31:24>(v3622)
  t361 = extract<23:16>(v3622)
  t362 = extract<15:8>(v3622)
  t363 = extract<63:56>(v3637)
  t364 = extract<55:48>(v3637)
  t365 = extract<47:40>(v3637)
  t366 = extract<39:32>(v3637)
  t367 = extract<31:24>(v3637)
  t368 = extract<23:16>(v3637)
  t369 = extract<15:8>(v3637)
  t370 = extract<63:56>(v3654)
  t371 = extract<55:48>(v3654)
  t372 = extract<47:40>(v3654)
  t373 = extract<39:32>(v3654)
  t374 = extract<31:24>(v3654)
  t375 = extract<23:16>(v3654)
  t376 = extract<15:8>(v3654)
  t377 = extract<63:56>(v3690)
  t378 = extract<55:48>(v3690)
  t379 = extract<47:40>(v3690)
  t380 = extract<39:32>(v3690)
  t381 = extract<31:24>(v3690)
  t382 = extract<23:16>(v3690)
  t383 = extract<15:8>(v3690)
  t384 = extract<63:56>(v3715)
  t385 = extract<55:48>(v3715)
  t386 = extract<47:40>(v3715)
  t387 = extract<39:32>(v3715)
  t388 = extract<31:24>(v3715)
  t389 = extract<23:16>(v3715)
  t390 = extract<15:8>(v3715)
  t391 = extract<63:56>(v4464)
  t392 = extract<55:48>(v4464)
  t393 = extract<47:40>(v4464)
  t394 = extract<39:32>(v4464)
  t395 = extract<31:24>(v4464)
  t396 = extract<23:16>(v4464)
  t397 = extract<15:8>(v4464)
  t398 = extract<63:56>(v4477)
  t399 = extract<55:48>(v4477)
  t400 = extract<47:40>(v4477)
  t401 = extract<39:32>(v4477)
  t402 = extract<31:24>(v4477)
  t403 = extract<23:16>(v4477)
  t404 = extract<15:8>(v4477)
  t405 = extract<63:56>(v4516)
  t406 = extract<55:48>(v4516)
  t407 = extract<47:40>(v4516)
  t408 = extract<39:32>(v4516)
  t409 = extract<31:24>(v4516)
  t410 = extract<23:16>(v4516)
  t411 = extract<15:8>(v4516)
  t412 = extract<63:56>(v4529)
  t413 = extract<55:48>(v4529)
  t414 = extract<47:40>(v4529)
  t415 = extract<39:32>(v4529)
  t416 = extract<31:24>(v4529)
  t417 = extract<23:16>(v4529)
  t418 = extract<15:8>(v4529)
  t419 = extract<63:56>(v4568)
  t420 = extract<55:48>(v4568)
  t421 = extract<47:40>(v4568)
  t422 = extract<39:32>(v4568)
  t423 = extract<31:24>(v4568)
  t424 = extract<23:16>(v4568)
  t425 = extract<15:8>(v4568)
  t426 = extract<63:56>(v4596)
  t427 = extract<55:48>(v4596)
  t428 = extract<47:40>(v4596)
  t429 = extract<39:32>(v4596)
  t430 = extract<31:24>(v4596)
  t431 = extract<23:16>(v4596)
  t432 = extract<15:8>(v4596)
  t433 = extract<31:0>(v13704)
  t434 = (v13711 & 0xfffffff)
  t435 = extract<31:0>(v13689)
  t436 = (extract<31:0>(v13689) & 0xfffffff)
  t437 = (v13724 & 0xfffffff)
  t438 = (v13735 - v13727)
  t439 = (extract<31:0>(v13704) + zext<?>(v13745))
  t440 = (v13751 & 0xfffffff)
  t441 = extract<31:0>((v13784 + v13752))
  t442 = (v13786 & 0xfffffff)
  t443 = (v13762 - v13716)
  t444 = (extract<7:0>(v13695) + zext<?>(v13816))
  t445 = zext<?>(v13844)
  t446 = extract<31:0>(v14096)
  t447 = extract<63:56>(v14263)
  t448 = extract<55:48>(v14263)
  t449 = extract<47:40>(v14263)
  t450 = extract<39:32>(v14263)
  t451 = extract<31:24>(v14263)
  t452 = extract<23:16>(v14263)
  t453 = extract<15:8>(v14263)
  t454 = ((extract<7:0>(v14096) & (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7))))) ^ (((v14232 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v14096) & ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)) ^ ((((extract<7:0>(v13695) + zext<?>(v13816)) + ((((v13782 == 0) ? 0x1 : 0x0) & ((v13794 == 1) ? 0x1 : 0x0)) | ((v13794 == 0) ? 0x1 : 0x0))) + 0xeb) >> 0x7)))))
  t455 = zext<?>(v14369)
  t456 = extract<63:56>(v14371)
  t457 = extract<55:48>(v14371)
  t458 = extract<47:40>(v14371)
  t459 = extract<39:32>(v14371)
  t460 = extract<31:24>(v14370)
  t461 = extract<23:16>(v14370)
  t462 = extract<15:8>(v14370)
  t463 = extract<63:56>(v14470)
  t464 = extract<55:48>(v14470)
  t465 = extract<47:40>(v14470)
  t466 = extract<39:32>(v14470)
  t467 = extract<31:24>(v14470)
  t468 = extract<23:16>(v14470)
  t469 = extract<15:8>(v14470)
  t470 = extract<63:56>(v14291)
  t471 = extract<55:48>(v14291)
  t472 = extract<47:40>(v14291)
  t473 = extract<39:32>(v14291)
  t474 = extract<31:24>(v14291)
  t475 = extract<23:16>(v14291)
  t476 = extract<15:8>(v14291)
  t477 = ((v14475 == 1) ? 0x1 : 0x0)
  t478 = extract<63:56>(v14466)
  t479 = extract<55:48>(v14466)
  t480 = extract<47:40>(v14466)
  t481 = extract<39:32>(v14466)
  t482 = extract<31:24>(v14466)
  t483 = extract<23:16>(v14466)
  t484 = extract<15:8>(v14466)
  t485 = extract<63:56>(v14576)
  t486 = extract<55:48>(v14576)
  t487 = extract<47:40>(v14576)
  t488 = extract<39:32>(v14576)
  t489 = extract<31:24>(v14576)
  t490 = extract<23:16>(v14576)
  t491 = extract<15:8>(v14576)
  t492 = ((v14581 == 1) ? 0x1 : 0x0)
  t493 = extract<31:0>(v14598)
  t494 = (((v14581 == 1) ? 0x1 : 0x0) & ((v14475 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v14650)
  t496 = extract<63:56>(v14674)
  t497 = extract<55:48>(v14674)
  t498 = extract<47:40>(v14674)
  t499 = extract<39:32>(v14674)
  t500 = extract<31:24>(v14674)
  t501 = extract<23:16>(v14674)
  t502 = extract<15:8>(v14674)
  t503 = ((v14679 == 1) ? 0x1 : 0x0)
  t504 = extract<31:0>(v14694)
  t505 = (v14651 & extract<31:0>(v14694))
  t506 = extract<63:56>(v14704)
  t507 = extract<55:48>(v14704)
  t508 = extract<47:40>(v14704)
  t509 = extract<39:32>(v14704)
  t510 = extract<31:24>(v14703)
  t511 = extract<23:16>(v14703)
  t512 = extract<15:8>(v14703)
  t513 = extract<31:0>((0x8 + v14435))
  t514 = (v14741 & 0xfffffff)
  t515 = (v14746 - 0x8)
  t516 = (extract<31:0>(v14760) + extract<31:0>(v14782))
  t517 = (v14784 & 0xfffffff)
  t518 = ((((v14776 == 1) ? 0x1 : 0x0) & ((v14823 == 1) ? 0x1 : 0x0)) + extract<7:0>(v14811))
  t519 = zext<?>(v14954)
  t520 = extract<63:56>(v15005)
  t521 = extract<55:48>(v15005)
  t522 = extract<47:40>(v15005)
  t523 = extract<39:32>(v15005)
  t524 = extract<31:24>(v15005)
  t525 = extract<23:16>(v15005)
  t526 = extract<15:8>(v15005)
  t527 = extract<63:56>(v15580)
  t528 = extract<55:48>(v15580)
  t529 = extract<47:40>(v15580)
  t530 = extract<39:32>(v15580)
  t531 = extract<31:24>(v15580)
  t532 = extract<23:16>(v15580)
  t533 = extract<15:8>(v15580)
  t534 = extract<31:0>(v15598)
  t535 = ((v15585 == 1) ? 0x1 : 0x0)
  t536 = extract<63:56>(v15670)
  t537 = extract<55:48>(v15670)
  t538 = extract<47:40>(v15670)
  t539 = extract<39:32>(v15670)
  t540 = extract<31:24>(v15670)
  t541 = extract<23:16>(v15670)
  t542 = extract<15:8>(v15670)
  t543 = ((v15675 == 1) ? 0x1 : 0x0)
  t544 = extract<31:0>(v15690)
  t545 = (((v15675 == 1) ? 0x1 : 0x0) & ((v15585 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v15742)
  t547 = extract<63:56>(v15773)
  t548 = extract<55:48>(v15773)
  t549 = extract<47:40>(v15773)
  t550 = extract<39:32>(v15773)
  t551 = extract<31:24>(v15773)
  t552 = extract<23:16>(v15773)
  t553 = extract<15:8>(v15773)
  t554 = ((v15778 == 1) ? 0x1 : 0x0)
  t555 = extract<31:0>(v15791)
  t556 = (v15743 & extract<31:0>(v15791))
  t557 = (v15904 | 0x1)
  t558 = extract<63:56>(v15913)
  t559 = extract<55:48>(v15913)
  t560 = extract<47:40>(v15913)
  t561 = extract<39:32>(v15913)
  t562 = extract<31:24>(v15912)
  t563 = extract<23:16>(v15912)
  t564 = extract<15:8>(v15912)
  t565 = extract<63:56>(v15953)
  t566 = extract<55:48>(v15953)
  t567 = extract<47:40>(v15953)
  t568 = extract<39:32>(v15953)
  t569 = extract<31:24>(v15953)
  t570 = extract<23:16>(v15953)
  t571 = extract<15:8>(v15953)
  t572 = extract<63:56>(v15991)
  t573 = extract<55:48>(v15991)
  t574 = extract<47:40>(v15991)
  t575 = extract<39:32>(v15991)
  t576 = extract<31:24>(v15991)
  t577 = extract<23:16>(v15991)
  t578 = extract<15:8>(v15991)
  t579 = ((v15996 == 1) ? 0x1 : 0x0)
  t580 = extract<63:56>(v16073)
  t581 = extract<55:48>(v16073)
  t582 = extract<47:40>(v16073)
  t583 = extract<39:32>(v16073)
  t584 = extract<31:24>(v16073)
  t585 = extract<23:16>(v16073)
  t586 = extract<15:8>(v16073)
  t587 = ((v16078 == 1) ? 0x1 : 0x0)
  t588 = extract<63:56>(v16155)
  t589 = extract<55:48>(v16155)
  t590 = extract<47:40>(v16155)
  t591 = extract<39:32>(v16155)
  t592 = extract<31:24>(v16155)
  t593 = extract<23:16>(v16155)
  t594 = extract<15:8>(v16155)
  t595 = ((v16160 == 1) ? 0x1 : 0x0)
  t596 = extract<63:56>(v16186)
  t597 = extract<55:48>(v16186)
  t598 = extract<47:40>(v16186)
  t599 = extract<39:32>(v16186)
  t600 = extract<31:24>(v16186)
  t601 = extract<23:16>(v16186)
  t602 = extract<15:8>(v16186)
  t603 = ((((v16078 == 1) ? 0x1 : 0x0) & ((v15996 == 1) ? 0x1 : 0x0)) & ((v16160 == 1) ? 0x1 : 0x0))
  t604 = zext<?>(v16994)
  t605 = extract<63:56>(v17242)
  t606 = extract<55:48>(v17242)
  t607 = extract<47:40>(v17242)
  t608 = extract<39:32>(v17242)
  t609 = extract<31:24>(v17242)
  t610 = extract<23:16>(v17242)
  t611 = extract<15:8>(v17242)
  t612 = extract<63:56>(v17540)
  t613 = extract<55:48>(v17540)
  t614 = extract<47:40>(v17540)
  t615 = extract<39:32>(v17540)
  t616 = extract<31:24>(v17540)
  t617 = extract<23:16>(v17540)
  t618 = extract<15:8>(v17540)
  t619 = extract<63:56>(v17760)
  t620 = extract<55:48>(v17760)
  t621 = extract<47:40>(v17760)
  t622 = extract<39:32>(v17760)
  t623 = extract<31:24>(v17760)
  t624 = extract<23:16>(v17760)
  t625 = extract<15:8>(v17760)
  t626 = extract<63:56>(v17779)
  t627 = extract<55:48>(v17779)
  t628 = extract<47:40>(v17779)
  t629 = extract<39:32>(v17779)
  t630 = extract<31:24>(v17779)
  t631 = extract<23:16>(v17779)
  t632 = extract<15:8>(v17779)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f6d8d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fffa4c: mov rbp, rsp
    rbp = v2770;

    // 0x141fffa4f: sub rsp, 0x530
    rsp = 0x7fff001fe900;

    // 0x141fffa56: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141fffa5e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141fffa66: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141fffa82: mov rcx, r11
    rcx = v2792;

    // 0x141fffa9d: mov r8, rdx
    r8 = v2794;

    // 0x141fffaa0: mov r10, rdx
    r10 = v2794;

    // 0x141fffab7: mov rdi, r8
    rdi = v2854;

    // 0x141fffaba: xor rdi, rsi
    rdi = v2861;

    // 0x141fffac1: mov rcx, rdi
    rcx = v2872;

    // 0x141fffac8: mov rdx, rdi
    rdx = v2872;

    // 0x141fffadf: mov r15, r8
    r15 = v2854;

    // 0x141fffae2: xor r8, rdi
    r8 = v2908;

    // 0x141fffae9: mov rcx, r8
    rcx = v2919;

    // 0x141fffaf0: mov rbx, r8
    rbx = v2919;

    // 0x141fffb22: mov r8, rsi
    r8 = v2997;

    // 0x141fffb36: mov rsi, r15
    rsi = v2910;

    // 0x141fffb39: mov r13, r15
    r13 = v2910;

    // 0x141fffb43: xor rsi, rdx
    rsi = v3012;

    // 0x141fffb4a: mov rcx, rsi
    rcx = v3036;

    // 0x141fffb51: mov rdi, rsi
    rdi = v3036;

    // 0x141fffb65: mov r15, rbx
    r15 = v2959;

    // 0x141fffb96: mov rsi, r13
    rsi = v3016;

    // 0x141fffb99: xor rsi, rdx
    rsi = v3122;

    // 0x141fffba0: mov rcx, rsi
    rcx = v3133;

    // 0x141fffba7: mov rdi, rsi
    rdi = v3133;

    // 0x141fffbee: imul rbx, rax
    rbx = v2829;

    // 0x141fffc2a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141fffc67: mov rdx, rcx
    rdx = v3350;

    // 0x141fffc8e: add rax, rcx
    rax = v3375;

    // 0x141fffc91: mov r15, rcx
    r15 = v3385;

    // 0x141fffc94: mov rcx, rdi
    rcx = v3275;

    // 0x141fffca2: mov r8, rdx
    r8 = v3416;

    // 0x141fffcb9: mov rdx, r13
    rdx = v3435;

    // 0x141fffcd0: mov r10, r15
    r10 = v3397;

    // 0x141fffcd3: xor r10, r9
    r10 = v3466;

    // 0x141fffcda: mov rcx, r10
    rcx = v3477;

    // 0x141fffce1: mov rax, r10
    rax = v3477;

    // 0x141fffd0d: mov r9, r15
    r9 = v3397;

    // 0x141fffd10: xor r9, rdx
    r9 = v3538;

    // 0x141fffd17: mov rcx, r9
    rcx = v3549;

    // 0x141fffd1e: mov r10, r9
    r10 = v3549;

    // 0x141fffd2f: mov r9, r14
    r9 = v3373;

    // 0x141fffd40: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141fffd56: imul rcx, rdx
    rcx = t1;

    // 0x141fffd5e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141fffd66: add rdx, rcx
    rdx = t2;

    // 0x141fffd85: add rcx, qword ptr [r12 + 0x120]
    rcx = t3;

    // 0x141fffda2: add rcx, qword ptr [r12 + 0x158]
    rcx = t4;

    // 0x141fffdca: mov r11, r10
    r11 = v3585;

    // 0x141fffdf5: mov r9, r15
    r9 = v3397;

    // 0x141fffdf8: xor r9, rax
    r9 = v3809;

    // 0x141fffdff: mov rcx, r9
    rcx = v3831;

    // 0x141fffe06: mov r10, r9
    r10 = v3831;

    // 0x141fffe42: mov r9, r15
    r9 = v3397;

    // 0x141fffe45: xor r9, rdx
    r9 = v3909;

    // 0x141fffe4c: mov rcx, r9
    rcx = v3920;

    // 0x141fffe53: mov r10, r9
    r10 = v3920;

    // 0x141fffea3: mov rax, rcx
    rax = v4007;

    // 0x141fffea9: mov r15, rax
    r15 = v4024;

    // 0x141fffeba: add rdx, rcx
    rdx = v4033;

    // 0x141fffecc: mov rcx, r10
    rcx = v4020;

    // 0x141fffed3: add rcx, rdx
    rcx = v4037;

    // 0x141fffed6: mov rdx, r15
    rdx = v4029;

    // 0x141fffee4: mov rax, rcx
    rax = v4064;

    // 0x141fffee7: mov r10, rcx
    r10 = v4064;

    // 0x141ffff07: mov rcx, r10
    rcx = v4094;

    // 0x141ffff21: mov rcx, r10
    rcx = v4094;

    // 0x141ffff3b: mov rcx, r10
    rcx = v4094;

    // 0x141ffff4d: or rax, rcx
    rax = v4250;

    // 0x141ffff50: mov rcx, r10
    rcx = v4094;

    // 0x141ffff6f: or rax, rcx
    rax = v4284;

    // 0x141ffff72: mov rcx, r15
    rcx = v4029;

    // 0x141ffff91: mov r11, r10
    r11 = v4094;

    // 0x141ffff99: or rax, rcx
    rax = v4327;

    // 0x141ffff9c: mov r13, r11
    r13 = v4345;

    // 0x141ffffa3: or r11, rax
    r11 = v4352;

    // 0x141ffffb0: mov r9, r11
    r9 = v4368;

    // 0x141ffffb3: xor r9, rdx
    r9 = v4375;

    // 0x141ffffba: mov rcx, r9
    rcx = v4386;

    // 0x141ffffc1: mov rax, r9
    rax = v4386;

    // 0x141ffffd5: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141fffff5: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142000001: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x142000025: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142000034: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142000061: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142000084: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142000093: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3320;

    // 0x1420000ac: mov rdi, r11
    rdi = v4368;

    // 0x1420000af: xor rdi, rdx
    rdi = v4633;

    // 0x1420000b6: mov rcx, rdi
    rcx = v4644;

    // 0x1420000bd: mov r9, rdi
    r9 = v4644;

    // 0x1420000ce: mov rdx, r9
    rdx = v4680;

    // 0x1420000d1: mov rcx, r10
    rcx = v4094;

    // 0x1420000d8: mov r9, rcx
    r9 = v4688;

    // 0x1420000e2: mov rcx, r15
    rcx = v4029;

    // 0x142000102: mov r14, rdx
    r14 = v4684;

    // 0x142000130: mov rdx, r11
    rdx = v4368;

    // 0x142000133: xor rdx, rax
    rdx = v4785;

    // 0x14200013a: mov rcx, rdx
    rcx = v4807;

    // 0x142000141: mov rdi, rdx
    rdi = v4807;

    // 0x142000155: mov r13, r14
    r13 = v4755;

    // 0x142000184: xor r11, rax
    r11 = v4895;

    // 0x14200018b: mov rcx, r11
    rcx = v4904;

    // 0x142000192: mov rdi, r11
    rdi = v4904;

    // 0x1420001ba: mov rax, qword ptr [rbp - 0x60]
    rax = v3401;

    // 0x1420001be: movdqu xmm0, xmmword ptr [rax + r13]
    zmm0 = 0x0;

    // 0x1420001ca: mov rcx, r15
    rcx = v4029;

    // 0x1420001df: mov rax, r10
    rax = v4094;

    // 0x142000221: mov r11, rsi
    r11 = v5101;

    // 0x142000224: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x142000240: mov rax, rcx
    rax = v5140;

    // 0x142000243: mov rsi, rcx
    rsi = v5140;

    // 0x142000251: or r11, rax
    r11 = v5157;

    // 0x1420002ad: or r11, rdi
    r11 = v5295;

    // 0x14200030e: or r11, rcx
    r11 = v5461;

    // 0x142000323: mov rcx, rax
    rcx = v5510;

    // 0x14200033e: or r11, rcx
    r11 = v5525;

    // 0x142000392: or r11, rdi
    r11 = v5661;

    // 0x1420003f3: or r11, rcx
    r11 = v5827;

    // 0x1420003f6: mov rax, qword ptr [rbp - 0x48]
    rax = v3734;

    // 0x142000405: mov rsi, r15
    rsi = v4029;

    // 0x142000415: mov rcx, rax
    rcx = v5886;

    // 0x142000429: or r11, rcx
    r11 = v5890;

    // 0x142000488: or r11, r14
    r11 = v6051;

    // 0x1420004e2: or r11, rcx
    r11 = v6200;

    // 0x1420004ec: mov r9, rax
    r9 = v6223;

    // 0x1420004f2: mov r13, qword ptr [rbp - 0x70]
    r13 = v4581;

    // 0x142000503: mov rcx, rsi
    rcx = v6257;

    // 0x142000517: or r11, rcx
    r11 = v6261;

    // 0x14200056d: or r11, rdx
    r11 = v6400;

    // 0x1420005d4: or r11, rax
    r11 = v6574;

    // 0x1420005e1: mov rax, r11
    rax = v6590;

    // 0x1420005e4: xor rax, rdx
    rax = v6597;

    // 0x1420005eb: mov rcx, rax
    rcx = v6608;

    // 0x1420005f2: mov rdi, rax
    rdi = v6608;

    // 0x142000609: mov r8, r11
    r8 = v6590;

    // 0x14200060c: xor r8, rax
    r8 = v6644;

    // 0x142000613: mov rcx, r8
    rcx = v6655;

    // 0x14200061a: mov rsi, r8
    rsi = v6655;

    // 0x142000632: mov r8, rsi
    r8 = v6695;

    // 0x142000659: mov rdx, r11
    rdx = v6590;

    // 0x142000663: xor rdx, rax
    rdx = v6736;

    // 0x14200066a: mov rcx, rdx
    rcx = v6758;

    // 0x142000671: mov rdi, rdx
    rdi = v6758;

    // 0x1420006b6: mov rdx, r11
    rdx = v6590;

    // 0x1420006b9: xor rdx, rax
    rdx = v6853;

    // 0x1420006c0: mov rcx, rdx
    rcx = v6864;

    // 0x1420006c7: mov rdi, rdx
    rdi = v6864;

    // 0x142000702: mov rax, r10
    rax = v5121;

    // 0x142000710: mov rax, r9
    rax = v6227;

    // 0x142000717: mov rsi, r13
    rsi = v6236;

    // 0x14200071a: mov rcx, r13
    rcx = v6236;

    // 0x142000723: mov rdx, rax
    rdx = v6992;

    // 0x142000732: mov rax, r10
    rax = v5121;

    // 0x142000735: mov r12, r10
    r12 = v5121;

    // 0x142000740: mov rdi, r9
    rdi = v6227;

    // 0x142000743: mov r13, r9
    r13 = v6227;

    // 0x14200074a: mov rax, rsi
    rax = v6981;

    // 0x14200074d: mov r15, rsi
    r15 = v6981;

    // 0x142000785: mov rsi, r10
    rsi = v5121;

    // 0x142000793: mov rsi, r9
    rsi = v6227;

    // 0x14200079a: mov r10, r15
    r10 = v7063;

    // 0x1420007e0: mov rax, r12
    rax = v7030;

    // 0x1420007e7: mov r11, qword ptr [rbp - 8]
    r11 = v4594;

    // 0x1420007eb: mov rdx, r11
    rdx = v7339;

    // 0x142000801: mov r10, rax
    r10 = v7377;

    // 0x14200080b: mov rdi, r12
    rdi = v7030;

    // 0x142000812: mov rax, r11
    rax = v7339;

    // 0x142000870: mov rdx, r12
    rdx = v7030;

    // 0x142000877: mov r10, r11
    r10 = v7339;

    // 0x1420008c7: mov r11, r15
    r11 = v7063;

    // 0x1420008ca: mov rax, r15
    rax = v7063;

    // 0x1420008d1: mov rdx, r13
    rdx = v7052;

    // 0x1420008e1: mov rsi, rcx
    rsi = v7727;

    // 0x1420008fc: mov rax, r12
    rax = v7030;

    // 0x14200090c: mov rax, r15
    rax = v7063;

    // 0x142000918: mov rdi, r12
    rdi = v7030;

    // 0x142000926: mov rdi, r13
    rdi = v7052;

    // 0x142000969: mov rdx, r15
    rdx = v7063;

    // 0x142000970: mov rsi, r12
    rsi = v7030;

    // 0x14200097e: mov r10, r13
    r10 = v7052;

    // 0x1420009cb: mov r8, qword ptr [rbp - 0x78]
    r8 = v5865;

    // 0x1420009d7: mov rsi, rcx
    rsi = v8120;

    // 0x142000a06: mov r15, r8
    r15 = v8110;

    // 0x142000a97: mov rax, r13
    rax = v7052;

    // 0x142000a9e: mov r14, r11
    r14 = v7697;

    // 0x142000aab: mov rax, rcx
    rax = v8471;

    // 0x142000aae: mov rdx, rcx
    rdx = v8471;

    // 0x142000abc: or r9, rax
    r9 = v8488;

    // 0x142000abf: mov rax, r13
    rax = v7052;

    // 0x142000ac2: mov rdi, r13
    rdi = v7052;

    // 0x142000ac9: mov r13, r12
    r13 = v7030;

    // 0x142000ad4: mov rax, r12
    rax = v7030;

    // 0x142000ae9: mov rbx, qword ptr [rbp - 8]
    rbx = v4594;

    // 0x142000aed: mov r8, rbx
    r8 = v8566;

    // 0x142000af5: mov rax, r12
    rax = v7030;

    // 0x142000b3e: or r9, rdx
    r9 = v8666;

    // 0x142000b4c: mov r12, rdi
    r12 = v8504;

    // 0x142000b53: mov rdx, r13
    rdx = v8513;

    // 0x142000b61: mov rdx, r11
    rdx = v7697;

    // 0x142000bb9: or r9, rax
    r9 = v8856;

    // 0x142000bbc: mov rsi, rdi
    rsi = v8504;

    // 0x142000bc4: mov rbx, r11
    rbx = v7697;

    // 0x142000bd6: mov rax, rcx
    rax = v8911;

    // 0x142000bd9: mov rdi, rcx
    rdi = v8911;

    // 0x142000bf4: or r9, rax
    r9 = v8928;

    // 0x142000bff: mov r11, rsi
    r11 = v8879;

    // 0x142000c4a: or r9, rdx
    r9 = v9064;

    // 0x142000cb1: or r9, rax
    r9 = v9227;

    // 0x142000cb4: mov rax, r11
    rax = v8968;

    // 0x142000cbb: mov r12, rbx
    r12 = v8890;

    // 0x142000cbe: mov r8, rbx
    r8 = v8890;

    // 0x142000ccd: mov rax, rcx
    rax = v9280;

    // 0x142000cd0: mov rsi, rcx
    rsi = v9280;

    // 0x142000ceb: or r9, rax
    r9 = v9297;

    // 0x142000cf4: mov rcx, r11
    rcx = v8968;

    // 0x142000d09: mov rax, rbx
    rax = v8890;

    // 0x142000d4b: or r9, rsi
    r9 = v9444;

    // 0x142000d53: mov rsi, r11
    rsi = v8968;

    // 0x142000d5a: mov r10, r12
    r10 = v9259;

    // 0x142000da4: or r9, rax
    r9 = v9595;

    // 0x142000daa: mov r11, qword ptr [rbp - 8]
    r11 = v4594;

    // 0x142000db4: mov rax, rcx
    rax = v9630;

    // 0x142000db7: mov rsi, rcx
    rsi = v9630;

    // 0x142000dd2: or r9, rax
    r9 = v9647;

    // 0x142000e24: or r9, rdx
    r9 = v9776;

    // 0x142000e87: or r9, rax
    r9 = v9942;

    // 0x142000e94: mov rsi, r9
    rsi = v9958;

    // 0x142000e97: mov rdi, r9
    rdi = v9958;

    // 0x142000e9a: xor rsi, rdx
    rsi = v9965;

    // 0x142000ea1: mov rcx, rsi
    rcx = v9978;

    // 0x142000ea8: mov rax, rsi
    rax = v9978;

    // 0x142000ebf: mov r8, r9
    r8 = v9958;

    // 0x142000ec2: xor r8, rsi
    r8 = v10014;

    // 0x142000ec9: mov rcx, r8
    rcx = v10025;

    // 0x142000ed0: mov r9, r8
    r9 = v10025;

    // 0x142000f13: mov rdx, rdi
    rdx = v9969;

    // 0x142000f16: xor rdx, rax
    rdx = v10104;

    // 0x142000f1d: mov rcx, rdx
    rcx = v10126;

    // 0x142000f24: mov rsi, rdx
    rsi = v10126;

    // 0x142000f6d: mov rdx, rdi
    rdx = v9969;

    // 0x142000f70: xor rdx, rax
    rdx = v10221;

    // 0x142000f77: mov rcx, rdx
    rcx = v10232;

    // 0x142000f7e: mov rsi, rdx
    rsi = v10232;

    // 0x142000fba: mov r9, r12
    r9 = v9259;

    // 0x142000fc2: mov r11, qword ptr [rbp - 0x168]
    r11 = v8968;

    // 0x142001052: mov r8, qword ptr [rbp - 8]
    r8 = v4594;

    // 0x14200107a: mov rcx, r8
    rcx = v10584;

    // 0x14200107d: mov r9, r8
    r9 = v10584;

    // 0x14200108b: mov r15, r13
    r15 = v8513;

    // 0x1420010e2: mov rsi, r9
    rsi = v10653;

    // 0x14200113d: mov r10, qword ptr [rbp - 0x78]
    r10 = v5865;

    // 0x14200116a: mov rax, r10
    rax = v10956;

    // 0x14200116d: mov rdi, r10
    rdi = v10956;

    // 0x14200120f: mov rsi, rcx
    rsi = v11318;

    // 0x1420012cc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4581;

    // 0x1420012da: mov rax, rcx
    rax = v11671;

    // 0x1420012dd: mov rsi, rcx
    rsi = v11671;

    // 0x1420012eb: or r14, rax
    r14 = v11688;

    // 0x1420012f3: mov rcx, r11
    rcx = v10331;

    // 0x1420012fa: mov rax, rdi
    rax = v11652;

    // 0x14200133b: or r14, r10
    r14 = v11815;

    // 0x142001392: or r14, rax
    r14 = v11977;

    // 0x142001395: mov r10, qword ptr [rbp - 8]
    r10 = v4594;

    // 0x142001399: mov rax, r10
    rax = v11991;

    // 0x1420013a0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8533;

    // 0x1420013ad: mov rax, rcx
    rax = v12012;

    // 0x1420013b0: mov rdx, rcx
    rdx = v12012;

    // 0x1420013cb: or r14, rax
    r14 = v12029;

    // 0x1420013ce: mov rax, rsi
    rax = v12002;

    // 0x1420013d5: mov rcx, r10
    rcx = v11991;

    // 0x1420013de: mov rsi, rax
    rsi = v12062;

    // 0x142001401: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8579;

    // 0x14200141b: or r14, rsi
    r14 = v12160;

    // 0x142001421: mov rsi, r10
    rsi = v11991;

    // 0x142001475: or r14, rax
    r14 = v12317;

    // 0x142001478: mov rax, r10
    rax = v11991;

    // 0x142001481: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6954;

    // 0x14200148e: mov rax, rdx
    rax = v12352;

    // 0x142001491: mov rsi, rdx
    rsi = v12352;

    // 0x1420014ac: or r14, rax
    r14 = v12369;

    // 0x1420014b5: mov rax, r10
    rax = v11991;

    // 0x1420014e2: mov r8, qword ptr [rbp - 0x60]
    r8 = v7032;

    // 0x1420014ff: or r14, rdi
    r14 = v12507;

    // 0x142001507: mov rdi, r10
    rdi = v11991;

    // 0x142001552: or r14, rax
    r14 = v12649;

    // 0x142001555: mov rax, r10
    rax = v11991;

    // 0x14200155c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7776;

    // 0x142001569: mov rax, rcx
    rax = v12682;

    // 0x14200156c: mov rdx, rcx
    rdx = v12682;

    // 0x142001587: or r14, rax
    r14 = v12699;

    // 0x14200158a: mov rax, rsi
    rax = v12672;

    // 0x142001591: mov rcx, r10
    rcx = v11991;

    // 0x14200159a: mov rsi, rax
    rsi = v12732;

    // 0x1420015bd: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v7822;

    // 0x1420015d7: or r14, rsi
    r14 = v12830;

    // 0x1420015e1: mov rsi, rdi
    rsi = v12799;

    // 0x142001631: or r14, rax
    r14 = v12987;

    // 0x14200163e: mov rdx, r14
    rdx = v12994;

    // 0x142001641: xor rdx, rax
    rdx = v13001;

    // 0x142001648: mov rcx, rdx
    rcx = v13012;

    // 0x14200164f: mov r10, rdx
    r10 = v13012;

    // 0x142001663: mov rdi, r14
    rdi = v12994;

    // 0x142001666: xor rdi, rsi
    rdi = v13041;

    // 0x14200166d: mov rcx, rdi
    rcx = v13052;

    // 0x142001674: mov r8, rdi
    r8 = v13052;

    // 0x1420016b3: mov rdx, r14
    rdx = v12994;

    // 0x1420016b6: xor rdx, rax
    rdx = v13138;

    // 0x1420016bd: mov rcx, rdx
    rcx = v13149;

    // 0x1420016c4: mov rsi, rdx
    rsi = v13149;

    // 0x142001709: mov rsi, r14
    rsi = v12994;

    // 0x14200170c: xor rsi, rdx
    rsi = v13248;

    // 0x142001713: mov rcx, rsi
    rcx = v13259;

    // 0x14200171a: mov rdi, rsi
    rdi = v13259;

    // 0x142001771: or r12, qword ptr [rbp - 0x140]
    r12 = v13364;

    // 0x142001778: mov rax, r12
    rax = v13382;

    // 0x14200177b: imul rax, qword ptr [rbp - 0x50]
    rax = v3508;

    // 0x142001783: mov r10, qword ptr [rbp - 0x20]
    r10 = v3275;

    // 0x1420017a4: mov rsi, rax
    rsi = v13411;

    // 0x1420017ba: or rcx, rsi
    rcx = v13426;

    // 0x1420017d1: or rcx, rax
    rcx = v13522;

    // 0x1420017e1: imul rax, r12
    rax = v13538;

    // 0x1420017f2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2796;

    // 0x1420017fc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3439;

    // 0x142001821: imul rdx, r12
    rdx = v13589;

    // 0x142001828: mov r11, rdi
    r11 = v13619;

    // 0x142001862: imul rdx, qword ptr [rbp - 0x278]
    rdx = t5;

    // 0x14200186a: mov r15, rdx
    r15 = v13689;

    // 0x14200186d: shr r15, 0x38
    r15 = t6;

    // 0x142001871: mov rax, rdx
    rax = v13689;

    // 0x142001874: shr rax, 0x1c
    rax = t7;

    // 0x142001878: mov ecx, eax
    rcx = t8;

    // 0x14200187f: and ecx, esi
    rcx = t9;

    // 0x142001881: lea r8d, [rdi + rdx]
    r8 = t10;

    // 0x142001885: and edx, esi
    rdx = t11;

    // 0x142001887: and r8d, esi
    r8 = t12;

    // 0x14200188d: adc eax, 0
    rax = t13;

    // 0x142001890: mov edx, eax
    rdx = t13;

    // 0x142001892: and edx, esi
    rdx = t14;

    // 0x14200189a: setne r11b
    r11 = t15;

    // 0x14200189e: lea esi, [r11 + rax]
    rsi = t16;

    // 0x1420018a8: setne sil
    rsi = t17;

    // 0x1420018ac: sete dil
    rdi = t18;

    // 0x1420018b0: and r11b, dil
    r11 = t19;

    // 0x1420018b3: or r11b, sil
    r11 = t20;

    // 0x1420018b8: adc r15b, 0
    r15 = t21;

    // 0x1420018bc: shl rax, 0x1c
    rax = t22;

    // 0x1420018c0: or r8, rax
    r8 = t23;

    // 0x1420018c3: movzx eax, r15b
    rax = t24;

    // 0x1420018c7: shl rax, 0x38
    rax = t25;

    // 0x1420018cb: and r8, r9
    r8 = t26;

    // 0x1420018ce: or r8, rax
    r8 = t27;

    // 0x1420018db: mov r10, r8
    r10 = v13862;

    // 0x1420018de: xor r10, rax
    r10 = t28;

    // 0x1420018e1: imul r10, rax
    r10 = t29;

    // 0x1420018e5: mov rcx, r10
    rcx = v13880;

    // 0x1420018e8: shr rcx, 0x3c
    rcx = t30;

    // 0x1420018ec: mov r13, r10
    r13 = v13880;

    // 0x1420018ef: shr r13, 0x20
    r13 = t31;

    // 0x1420018f3: shr r13, cl
    r13 = t32;

    // 0x142001900: mov rdi, r8
    rdi = v13862;

    // 0x142001903: xor rdi, rax
    rdi = t33;

    // 0x142001906: imul rdi, rax
    rdi = t34;

    // 0x14200190a: mov rcx, rdi
    rcx = v13920;

    // 0x14200190d: shr rcx, 0x3c
    rcx = t35;

    // 0x142001911: mov rax, rdi
    rax = v13920;

    // 0x142001914: shr rax, 0x20
    rax = t36;

    // 0x142001918: shr rax, cl
    rax = t37;

    // 0x142001925: mov rsi, r8
    rsi = v13862;

    // 0x142001928: xor rsi, rcx
    rsi = t38;

    // 0x14200192b: imul rsi, rcx
    rsi = t39;

    // 0x14200192f: mov rcx, rsi
    rcx = v13960;

    // 0x142001932: shr rcx, 0x3c
    rcx = t40;

    // 0x142001936: mov rdx, rsi
    rdx = v13960;

    // 0x142001939: shr rdx, 0x20
    rdx = t41;

    // 0x14200193d: shr rdx, cl
    rdx = t42;

    // 0x14200194a: xor r8, rcx
    r8 = t43;

    // 0x14200194d: imul r8, rcx
    r8 = t44;

    // 0x142001951: mov rcx, r8
    rcx = v13998;

    // 0x142001954: shr rcx, 0x3c
    rcx = t45;

    // 0x142001958: mov r9, r8
    r9 = v13998;

    // 0x14200195b: shr r9, 0x20
    r9 = t46;

    // 0x14200195f: shr r9, cl
    r9 = t47;

    // 0x142001962: add bl, r15b
    rbx = t48;

    // 0x142001965: add bl, r11b
    rbx = t49;

    // 0x14200198d: add bl, 0xcd
    rbx = t50;

    // 0x142001990: shr bl, 7
    rbx = t51;

    // 0x142001993: add r11, qword ptr [rbp - 0x278]
    r11 = t52;

    // 0x14200199a: shr r11, 0x3f
    r11 = t53;

    // 0x14200199e: mov ecx, r11d
    rcx = t54;

    // 0x1420019a1: and cl, bl
    rcx = t55;

    // 0x1420019a3: xor cl, bl
    rcx = t56;

    // 0x1420019a5: xor r13, r10
    r13 = t57;

    // 0x1420019a8: xor rax, rdi
    rax = t58;

    // 0x1420019b5: imul rax, rdi
    rax = t59;

    // 0x1420019c3: imul r13, rdi
    r13 = t60;

    // 0x1420019c7: xor rax, r13
    rax = t61;

    // 0x1420019d4: xor rdi, rax
    rdi = t62;

    // 0x1420019d7: xor rdx, rsi
    rdx = t63;

    // 0x1420019e4: imul rdx, rax
    rdx = t64;

    // 0x1420019e8: xor rdx, r13
    rdx = t65;

    // 0x1420019f5: xor rax, rdx
    rax = t66;

    // 0x1420019f8: or rax, rdi
    rax = t67;

    // 0x1420019fb: xor r9, r8
    r9 = t68;

    // 0x142001a08: imul r9, rdx
    r9 = t69;

    // 0x142001a0c: xor r9, r13
    r9 = t70;

    // 0x142001a19: xor rdx, r9
    rdx = t71;

    // 0x142001a1c: or rdx, rax
    rdx = t72;

    // 0x142001a1f: not cl
    rcx = t73;

    // 0x142001a21: setne al
    rax = t74;

    // 0x142001a24: and al, cl
    rax = t75;

    // 0x142001a26: and r11b, al
    r11 = t76;

    // 0x142001a29: xor r11b, al
    r11 = t77;

    // 0x142001a3a: imul rcx, qword ptr [rbp - 0x1f0]
    rcx = t78;

    // 0x142001a4b: and rcx, rax
    rcx = t79;

    // 0x142001a58: mov rsi, rcx
    rsi = v14280;

    // 0x142001a5b: mov rbx, rcx
    rbx = v14280;

    // 0x142001a5e: xor rsi, rax
    rsi = t80;

    // 0x142001a61: imul rsi, rax
    rsi = t81;

    // 0x142001a65: mov rcx, rsi
    rcx = v14300;

    // 0x142001a68: shr rcx, 0x3c
    rcx = t82;

    // 0x142001a6c: mov rdx, rsi
    rdx = v14300;

    // 0x142001a6f: shr rdx, 0x20
    rdx = t83;

    // 0x142001a73: shr rdx, cl
    rdx = t84;

    // 0x142001a80: mov r8, rbx
    r8 = v14291;

    // 0x142001a83: xor r8, rdi
    r8 = t85;

    // 0x142001a86: imul r8, rdi
    r8 = t86;

    // 0x142001a8a: mov rcx, r8
    rcx = v14340;

    // 0x142001a8d: shr rcx, 0x3c
    rcx = t87;

    // 0x142001a91: mov r10, r8
    r10 = v14340;

    // 0x142001a94: shr r10, 0x20
    r10 = t88;

    // 0x142001a98: shr r10, cl
    r10 = t89;

    // 0x142001a9b: movzx ecx, r11b
    rcx = t90;

    // 0x142001aa3: or r12, rcx
    r12 = t91;

    // 0x142001aa6: mov r11, qword ptr [rbp - 0x50]
    r11 = v3508;

    // 0x142001aaa: imul r11, r12
    r11 = t92;

    // 0x142001aae: add r11, qword ptr [rbp - 0xc8]
    r11 = t93;

    // 0x142001ab5: xor rdx, rsi
    rdx = t94;

    // 0x142001ab8: imul rdx, rax
    rdx = t95;

    // 0x142001abc: mov rcx, rdx
    rcx = v14412;

    // 0x142001abf: xor r10, r8
    r10 = t96;

    // 0x142001ac2: imul r10, rdi
    r10 = t97;

    // 0x142001ac6: mov r15, qword ptr [rbp - 0x20]
    r15 = v3275;

    // 0x142001ace: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v4516;

    // 0x142001ad5: mov rax, r13
    rax = v14435;

    // 0x142001adf: sub rax, rdx
    rax = t98;

    // 0x142001ae9: sub r9, r13
    r9 = t99;

    // 0x142001aec: xor r10, rcx
    r10 = t100;

    // 0x142001aef: mov rdx, rcx
    rdx = v14416;

    // 0x142001afc: xor rcx, r10
    rcx = t101;

    // 0x142001b17: mov rdi, rbx
    rdi = v14291;

    // 0x142001b1a: sete r10b
    r10 = t102;

    // 0x142001b22: xor rdi, rsi
    rdi = t103;

    // 0x142001b25: imul rdi, rsi
    rdi = t104;

    // 0x142001b29: mov rcx, rdi
    rcx = v14516;

    // 0x142001b2c: shr rcx, 0x3c
    rcx = t105;

    // 0x142001b30: mov r8, rdi
    r8 = v14516;

    // 0x142001b33: shr r8, 0x20
    r8 = t106;

    // 0x142001b37: shr r8, cl
    r8 = t107;

    // 0x142001b3a: xor r8, rdi
    r8 = t108;

    // 0x142001b3d: imul r8, rsi
    r8 = t109;

    // 0x142001b41: xor r8, rdx
    r8 = t110;

    // 0x142001b55: xor rcx, r8
    rcx = t111;

    // 0x142001b69: mov rdi, rbx
    rdi = v14291;

    // 0x142001b6c: sete bl
    rbx = t112;

    // 0x142001b72: xor rdi, rsi
    rdi = t113;

    // 0x142001b75: imul rdi, rsi
    rdi = t114;

    // 0x142001b79: mov rcx, rdi
    rcx = v14611;

    // 0x142001b7c: shr rcx, 0x3c
    rcx = t115;

    // 0x142001b80: mov r8, rdi
    r8 = v14611;

    // 0x142001b83: shr r8, 0x20
    r8 = t116;

    // 0x142001b87: shr r8, cl
    r8 = t117;

    // 0x142001b8a: mov ecx, ebx
    rcx = t118;

    // 0x142001b8c: and cl, r10b
    rcx = t119;

    // 0x142001b8f: movzx ecx, cl
    rcx = t120;

    // 0x142001b92: xor r8, rdi
    r8 = t121;

    // 0x142001b95: imul r8, rsi
    r8 = t122;

    // 0x142001b99: xor r8, rdx
    r8 = t123;

    // 0x142001ba6: xor rsi, r8
    rsi = t124;

    // 0x142001bb5: sete sil
    rsi = t125;

    // 0x142001bbf: and ecx, esi
    rcx = t126;

    // 0x142001bc5: or r12, rcx
    r12 = t127;

    // 0x142001bc8: imul r12, r9
    r12 = t128;

    // 0x142001bcc: add r12, rax
    r12 = t129;

    // 0x142001bcf: lea r10d, [r13 + 8]
    r10 = t130;

    // 0x142001bd8: and r10d, eax
    r10 = t131;

    // 0x142001bdf: mov rcx, r13
    rcx = v14435;

    // 0x142001be2: shr rcx, 0x1c
    rcx = t132;

    // 0x142001bec: setb al
    rax = t133;

    // 0x142001bef: add ecx, eax
    rcx = t134;

    // 0x142001bf1: mov rsi, rcx
    rsi = v14785;

    // 0x142001bf4: shl rsi, 0x1c
    rsi = t135;

    // 0x142001bf8: or r10, rsi
    r10 = t136;

    // 0x142001bfb: mov rsi, r13
    rsi = v14435;

    // 0x142001bfe: shr rsi, 0x38
    rsi = t137;

    // 0x142001c0f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13665;

    // 0x142001c37: mov r8, rdi
    r8 = v14855;

    // 0x142001c3a: sete bl
    rbx = t138;

    // 0x142001c3d: xor r8, r12
    r8 = v14857;

    // 0x142001c44: mov rcx, r8
    rcx = v14870;

    // 0x142001c4b: mov rdx, r8
    rdx = v14870;

    // 0x142001c5f: mov r11, rdi
    r11 = v14855;

    // 0x142001c62: xor r11, r9
    r11 = v14899;

    // 0x142001c69: mov rcx, r11
    rcx = v14910;

    // 0x142001c70: mov r15, r11
    r15 = v14910;

    // 0x142001c7a: and al, bl
    rax = t139;

    // 0x142001c7c: add al, sil
    rax = t140;

    // 0x142001c7f: movzx eax, al
    rax = t141;

    // 0x142001c82: shl rax, 0x38
    rax = t142;

    // 0x142001c90: and r10, rcx
    r10 = t143;

    // 0x142001c93: or r10, rax
    r10 = t144;

    // 0x142001cab: sub rax, r10
    rax = t145;

    // 0x142001cbc: sub r10, rax
    r10 = t146;

    // 0x142001ce0: mov r9, rsi
    r9 = v15074;

    // 0x142001cf1: mov r8, rdi
    r8 = v14855;

    // 0x142001cf8: mov rsi, rdi
    rsi = v14855;

    // 0x142001cfb: xor rsi, rax
    rsi = v15089;

    // 0x142001d02: mov rcx, rsi
    rcx = v15113;

    // 0x142001d09: mov rdi, rsi
    rdi = v15113;

    // 0x142001d54: mov rdi, r8
    rdi = v15091;

    // 0x142001d57: xor rdi, rsi
    rdi = v15215;

    // 0x142001d5e: mov rcx, rdi
    rcx = v15226;

    // 0x142001d65: mov r8, rdi
    r8 = v15226;

    // 0x142001db1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2910;

    // 0x142001db8: xor rdx, rcx
    rdx = v15326;

    // 0x142001dbf: mov rcx, rdx
    rcx = v15337;

    // 0x142001dc6: mov rsi, rdx
    rsi = v15337;

    // 0x142001dda: mov r11, r13
    r11 = v14435;

    // 0x142001ddd: xor r11, r9
    r11 = t147;

    // 0x142001de0: imul r11, r9
    r11 = t148;

    // 0x142001de4: mov rcx, r11
    rcx = v15377;

    // 0x142001de7: shr rcx, 0x3c
    rcx = t149;

    // 0x142001deb: mov r8, r11
    r8 = v15377;

    // 0x142001dee: shr r8, 0x20
    r8 = t150;

    // 0x142001df2: shr r8, cl
    r8 = t151;

    // 0x142001dff: mov r15, r13
    r15 = v14435;

    // 0x142001e02: xor r15, rbx
    r15 = t152;

    // 0x142001e05: imul r15, rbx
    r15 = t153;

    // 0x142001e09: mov rcx, r15
    rcx = v15417;

    // 0x142001e0c: shr rcx, 0x3c
    rcx = t154;

    // 0x142001e10: mov rdi, r15
    rdi = v15417;

    // 0x142001e13: shr rdi, 0x20
    rdi = t155;

    // 0x142001e17: shr rdi, cl
    rdi = t156;

    // 0x142001e1a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3994;

    // 0x142001e21: or rcx, qword ptr [rbp - 0x50]
    rcx = t157;

    // 0x142001e25: or rcx, qword ptr [rbp - 0x58]
    rcx = t158;

    // 0x142001e29: or rcx, qword ptr [rbp - 0x48]
    rcx = t159;

    // 0x142001e30: or rcx, rax
    rcx = t160;

    // 0x142001e33: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t161;

    // 0x142001e3b: add rcx, r10
    rcx = t162;

    // 0x142001e63: xor r8, r11
    r8 = t163;

    // 0x142001e66: imul r8, r9
    r8 = t164;

    // 0x142001e6a: xor rdi, r15
    rdi = t165;

    // 0x142001e6d: imul rdi, rbx
    rdi = t166;

    // 0x142001e71: mov r15, qword ptr [rbp - 0x20]
    r15 = v3275;

    // 0x142001e80: xor r8, rdi
    r8 = t167;

    // 0x142001e8f: xor rax, r8
    rax = t168;

    // 0x142001e99: sete cl
    rcx = t169;

    // 0x142001e9c: mov ebx, ecx
    rbx = t170;

    // 0x142001eae: mov rsi, r13
    rsi = v14435;

    // 0x142001eb1: xor rsi, rax
    rsi = t171;

    // 0x142001eb4: imul rsi, rax
    rsi = t172;

    // 0x142001eb8: mov rcx, rsi
    rcx = v15621;

    // 0x142001ebb: shr rcx, 0x3c
    rcx = t173;

    // 0x142001ebf: mov r8, rsi
    r8 = v15621;

    // 0x142001ec2: shr r8, 0x20
    r8 = t174;

    // 0x142001ec6: shr r8, cl
    r8 = t175;

    // 0x142001ec9: xor r8, rsi
    r8 = t176;

    // 0x142001ecc: imul r8, rax
    r8 = t177;

    // 0x142001ed0: xor r8, rdi
    r8 = t178;

    // 0x142001edd: xor rax, r8
    rax = t179;

    // 0x142001ef1: sete sil
    rsi = t180;

    // 0x142001ef9: xor r13, r8
    r13 = t181;

    // 0x142001efc: imul r13, r8
    r13 = t182;

    // 0x142001f00: mov rcx, r13
    rcx = v15703;

    // 0x142001f03: shr rcx, 0x3c
    rcx = t183;

    // 0x142001f07: mov rax, r13
    rax = v15703;

    // 0x142001f0a: shr rax, 0x20
    rax = t184;

    // 0x142001f0e: shr rax, cl
    rax = t185;

    // 0x142001f11: mov ecx, esi
    rcx = t186;

    // 0x142001f13: and cl, bl
    rcx = t187;

    // 0x142001f15: movzx r10d, cl
    r10 = t188;

    // 0x142001f19: xor rax, r13
    rax = t189;

    // 0x142001f1c: imul rax, r8
    rax = t190;

    // 0x142001f20: xor rax, rdi
    rax = t191;

    // 0x142001f2f: xor rcx, rax
    rcx = t192;

    // 0x142001f39: sete dl
    rdx = t193;

    // 0x142001f4c: mov r13, qword ptr [rbp - 8]
    r13 = v14263;

    // 0x142001f50: mov rsi, r13
    rsi = v15802;

    // 0x142001f53: xor rsi, rax
    rsi = t194;

    // 0x142001f56: imul rsi, rax
    rsi = t195;

    // 0x142001f5a: mov rcx, rsi
    rcx = v15813;

    // 0x142001f5d: shr rcx, 0x3c
    rcx = t196;

    // 0x142001f61: mov r11, rsi
    r11 = v15813;

    // 0x142001f64: shr r11, 0x20
    r11 = t197;

    // 0x142001f68: shr r11, cl
    r11 = t198;

    // 0x142001f75: mov r8, r13
    r8 = v15802;

    // 0x142001f78: xor r8, rdi
    r8 = t199;

    // 0x142001f7b: imul r8, rdi
    r8 = t200;

    // 0x142001f7f: mov rcx, r8
    rcx = v15853;

    // 0x142001f82: shr rcx, 0x3c
    rcx = t201;

    // 0x142001f86: mov r9, r8
    r9 = v15853;

    // 0x142001f89: shr r9, 0x20
    r9 = t202;

    // 0x142001f8d: shr r9, cl
    r9 = t203;

    // 0x142001fa3: and r10d, edx
    r10 = t204;

    // 0x142001fa6: or r10d, dword ptr [rbp - 0x90]
    r10 = t205;

    // 0x142001fb1: xor r11, rsi
    r11 = t206;

    // 0x142001fb4: imul r11, rax
    r11 = t207;

    // 0x142001fb8: xor r9, r8
    r9 = t208;

    // 0x142001fbb: imul r9, rdi
    r9 = t209;

    // 0x142001fbf: imul r12, r10
    r12 = t210;

    // 0x142001fd4: sub rbx, r12
    rbx = t211;

    // 0x142001fdb: xor r9, r11
    r9 = t212;

    // 0x142001fe8: xor rax, r9
    rax = t213;

    // 0x142001ffc: mov rsi, r13
    rsi = v15802;

    // 0x142002003: xor rsi, rax
    rsi = t214;

    // 0x142002006: imul rsi, rax
    rsi = t215;

    // 0x14200200a: mov rcx, rsi
    rcx = v16024;

    // 0x14200200d: shr rcx, 0x3c
    rcx = t216;

    // 0x142002011: mov rdi, rsi
    rdi = v16024;

    // 0x142002014: shr rdi, 0x20
    rdi = t217;

    // 0x142002018: shr rdi, cl
    rdi = t218;

    // 0x14200201b: xor rdi, rsi
    rdi = t219;

    // 0x14200201e: imul rdi, rax
    rdi = t220;

    // 0x142002022: xor rdi, r11
    rdi = t221;

    // 0x14200202f: xor rax, rdi
    rax = t222;

    // 0x142002043: mov rsi, r13
    rsi = v15802;

    // 0x14200204a: xor rsi, rax
    rsi = t223;

    // 0x14200204d: imul rsi, rax
    rsi = t224;

    // 0x142002051: mov rcx, rsi
    rcx = v16106;

    // 0x142002054: shr rcx, 0x3c
    rcx = t225;

    // 0x142002058: mov rdi, rsi
    rdi = v16106;

    // 0x14200205b: shr rdi, 0x20
    rdi = t226;

    // 0x14200205f: shr rdi, cl
    rdi = t227;

    // 0x142002062: xor rdi, rsi
    rdi = t228;

    // 0x142002065: imul rdi, rax
    rdi = t229;

    // 0x142002069: xor rdi, r11
    rdi = t230;

    // 0x142002076: xor rax, rdi
    rax = t231;

    // 0x14200208e: xor r13, rcx
    r13 = t232;

    // 0x142002091: imul r13, rcx
    r13 = t233;

    // 0x142002099: mov rcx, r13
    rcx = v16186;

    // 0x14200209c: shr rcx, 0x3c
    rcx = t234;

    // 0x1420020a0: shr r13, 0x20
    r13 = t235;

    // 0x1420020a4: shr r13, cl
    r13 = t236;

    // 0x1420020b1: mov rsi, qword ptr [rbp - 0x368]
    rsi = v3397;

    // 0x1420020b8: xor rsi, rax
    rsi = v16224;

    // 0x1420020bf: mov rcx, rsi
    rcx = v16235;

    // 0x1420020c6: mov rdi, rsi
    rdi = v16235;

    // 0x1420020da: mov r12, qword ptr [rbp - 0x68]
    r12 = v14855;

    // 0x1420020de: xor r12, rcx
    r12 = v16264;

    // 0x1420020e9: mov rcx, r12
    rcx = v16275;

    // 0x14200210c: mov rax, rdi
    rax = v16324;

    // 0x14200210f: mov r9, qword ptr [rbp - 0x218]
    r9 = v14054;

    // 0x14200212d: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v14291;

    // 0x142002134: xor rsi, rax
    rsi = t237;

    // 0x142002137: imul rsi, rax
    rsi = t238;

    // 0x14200213b: mov rcx, rsi
    rcx = v16374;

    // 0x14200213e: shr rcx, 0x3c
    rcx = t239;

    // 0x142002142: mov r10, rsi
    r10 = v16374;

    // 0x142002145: shr r10, 0x20
    r10 = t240;

    // 0x142002149: shr r10, cl
    r10 = t241;

    // 0x14200214c: xor r10, rsi
    r10 = t242;

    // 0x14200214f: imul r10, rax
    r10 = t243;

    // 0x142002153: xor r10, qword ptr [rbp - 0x210]
    r10 = t244;

    // 0x14200216a: mov rax, qword ptr [rbp - 0x98]
    rax = v4368;

    // 0x142002171: xor rax, rcx
    rax = v16427;

    // 0x14200217f: mov rcx, rax
    rcx = v16438;

    // 0x14200219e: mov rdx, qword ptr [rbp - 0x268]
    rdx = v6590;

    // 0x1420021a5: xor rdx, r15
    rdx = v16487;

    // 0x1420021ac: mov rcx, rdx
    rcx = v16498;

    // 0x1420021b3: mov rax, rdx
    rax = v16498;

    // 0x1420021b6: mov r8, rdx
    r8 = v16498;

    // 0x1420021ca: mov rdi, qword ptr [rbp - 0x260]
    rdi = v9969;

    // 0x1420021d1: xor rdi, rsi
    rdi = v16529;

    // 0x1420021d8: mov rcx, rdi
    rcx = v16540;

    // 0x1420021df: mov rdx, rdi
    rdx = v16540;

    // 0x142002207: xor r14, rsi
    r14 = v16593;

    // 0x14200220e: mov rcx, r14
    rcx = v16602;

    // 0x142002215: mov rdi, r14
    rdi = v16602;

    // 0x14200224e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8120;

    // 0x142002290: mov r15, rcx
    r15 = v16773;

    // 0x142002293: mov rax, rcx
    rax = v16773;

    // 0x142002296: xor r15, rdx
    r15 = v16780;

    // 0x1420022a4: mov rcx, r15
    rcx = v16793;

    // 0x1420022bc: mov r8, rax
    r8 = v16784;

    // 0x1420022bf: xor r8, rcx
    r8 = v16831;

    // 0x1420022cd: mov rcx, r8
    rcx = v16842;

    // 0x1420022e5: mov rdi, rax
    rdi = v16784;

    // 0x1420022e8: xor rdi, rcx
    rdi = v16880;

    // 0x1420022f6: mov rcx, rdi
    rcx = v16891;

    // 0x14200230e: mov rdx, rax
    rdx = v16784;

    // 0x142002311: xor rdx, rcx
    rdx = v16929;

    // 0x14200231c: mov rcx, rdx
    rcx = v16940;

    // 0x14200232a: mov cl, byte ptr [rbp - 0xa]
    rcx = t245;

    // 0x14200232d: and cl, byte ptr [rbp - 0xb]
    rcx = t246;

    // 0x142002330: and cl, byte ptr [rbp - 9]
    rcx = t247;

    // 0x142002333: movzx esi, cl
    rsi = t248;

    // 0x14200234c: xor r13, qword ptr [rbp - 8]
    r13 = t249;

    // 0x14200235a: imul r13, rax
    r13 = t250;

    // 0x14200235e: xor r13, r11
    r13 = t251;

    // 0x142002361: add rbx, qword ptr [rbp - 0x90]
    rbx = v15953;

    // 0x142002368: sub r13, rbx
    r13 = t252;

    // 0x142002375: add rax, r13
    rax = t253;

    // 0x142002378: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3275;

    // 0x142002389: add rax, rbx
    rax = v17036;

    // 0x1420023c0: mov r13, r12
    r13 = v17150;

    // 0x1420023ca: mov r12, qword ptr [rbp - 0xf0]
    r12 = v16324;

    // 0x1420023d1: mov r11, r12
    r11 = v17170;

    // 0x1420023d4: sub r11, rax
    r11 = t254;

    // 0x1420023e1: add rcx, r11
    rcx = t255;

    // 0x1420023e8: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v16348;

    // 0x1420023ef: sub rbx, rax
    rbx = t256;

    // 0x1420023f2: add rbx, r13
    rbx = t257;

    // 0x1420023f5: sub rbx, rcx
    rbx = v17206;

    // 0x142002402: add r14, rbx
    r14 = t258;

    // 0x142002412: add rbx, r10
    rbx = t259;

    // 0x142002420: mov r13, qword ptr [rbp - 0x50]
    r13 = v14704;

    // 0x142002427: lea r10, [rax + rcx]
    r10 = v17086;

    // 0x14200242b: sub rbx, r10
    rbx = t260;

    // 0x14200242e: sub rbx, r14
    rbx = v17276;

    // 0x142002435: mov r12, r13
    r12 = v17267;

    // 0x14200243c: add rcx, r14
    rcx = v17261;

    // 0x14200243f: sub r11, rcx
    r11 = v17174;

    // 0x142002442: sub r11, rbx
    r11 = v17317;

    // 0x14200244f: add r13, r11
    r13 = t261;

    // 0x142002452: mov r11, qword ptr [rbp - 0x138]
    r11 = v16469;

    // 0x14200247c: sub r11, r10
    r11 = t262;

    // 0x14200247f: sub r11, r14
    r11 = v17376;

    // 0x142002493: mov r14, rsi
    r14 = v17405;

    // 0x14200249a: sub r11, rbx
    r11 = v17384;

    // 0x14200249d: sub r11, r13
    r11 = v17429;

    // 0x1420024aa: mov r10, qword ptr [rbp - 0x1d8]
    r10 = v16689;

    // 0x1420024b4: add r11, r10
    r11 = t263;

    // 0x1420024b7: add rax, qword ptr [rbp - 0x370]
    rax = t264;

    // 0x1420024be: add rax, rcx
    rax = v17465;

    // 0x1420024c1: add rax, rbx
    rax = v17473;

    // 0x1420024c4: add rax, r13
    rax = v17481;

    // 0x1420024ee: add rax, rcx
    rax = t265;

    // 0x1420024f1: add rax, r11
    rax = v17532;

    // 0x142002508: mov r11, qword ptr [rbp - 0x238]
    r11 = v3622;

    // 0x14200250f: imul rcx, r11
    rcx = t266;

    // 0x14200251d: imul r11, rbx
    r11 = t267;

    // 0x142002521: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3654;

    // 0x142002528: imul rax, qword ptr [rbp - 0x48]
    rax = t268;

    // 0x14200252d: add r11, rax
    r11 = t269;

    // 0x142002530: sub rcx, rax
    rcx = t270;

    // 0x142002533: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3637;

    // 0x142002537: sub rsi, rax
    rsi = t271;

    // 0x14200253a: mov rax, qword ptr [rbp - 0x110]
    rax = v17064;

    // 0x142002541: or rax, qword ptr [rbp - 0x118]
    rax = v15891;

    // 0x142002553: add r11, rcx
    r11 = v17586;

    // 0x142002556: sub rsi, rcx
    rsi = v17604;

    // 0x142002559: mov r10, qword ptr [rbp - 0x388]
    r10 = v14829;

    // 0x142002560: lea rcx, [rsi + r10]
    rcx = v17644;

    // 0x142002568: add r11, rcx
    r11 = v17636;

    // 0x14200256b: sub rsi, rcx
    rsi = v17644;

    // 0x14200257c: add rcx, rsi
    rcx = v17668;

    // 0x142002584: add r11, rcx
    r11 = v17660;

    // 0x142002587: sub rsi, rcx
    rsi = v17668;

    // 0x14200259c: add r10, rsi
    r10 = v17702;

    // 0x1420025a3: add r11, r10
    r11 = v17694;

    // 0x1420025a6: sub rsi, r10
    rsi = v17702;

    // 0x1420025a9: add rcx, rsi
    rcx = v17740;

    // 0x1420025b0: add r11, rcx
    r11 = v17732;

    // 0x1420025ba: sub rsi, rcx
    rsi = v17740;

    // 0x142002620: or rsi, rcx
    rsi = v17833;

    // 0x142002645: or rcx, rsi
    rcx = v17869;

    // 0x14200264c: mov rax, qword ptr [rbp - 0x3d8]
    rax = v6038;

    // 0x14200265c: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v6187;

    // 0x14200266a: mov rdx, qword ptr [rbp - 0x3a0]
    rdx = v8911;

    // 0x142002680: mov rax, qword ptr [rbp - 0x328]
    rax = v9051;

    // 0x142002693: mov rax, qword ptr [rbp - 0x320]
    rax = v9214;

    // 0x1420026b9: mov rsi, rdx
    rsi = v18037;

    // 0x1420026bc: xor rsi, rax
    rsi = v18044;

    // 0x1420026c3: mov rcx, rsi
    rcx = v18055;

    // 0x1420026ca: mov rdi, rsi
    rdi = v18055;

    // 0x1420026de: mov r11, rdx
    r11 = v18037;

    // 0x1420026e1: xor r11, r9
    r11 = v18084;

    // 0x1420026e8: mov rcx, r11
    rcx = v18095;

    // 0x1420026ef: mov r8, r11
    r8 = v18095;

    // 0x142002703: mov r10, rdx
    r10 = v18037;

    // 0x142002706: xor r10, rbx
    r10 = v18124;

    // 0x14200270d: mov rcx, r10
    rcx = v18135;

    // 0x142002714: mov r14, r10
    r14 = v18135;

    // 0x142002728: xor rdx, r15
    rdx = v18164;

    // 0x14200272f: mov rcx, rdx
    rcx = v18173;

    // 0x142002736: mov r12, rdx
    r12 = v18173;

    // 0x142002775: or rcx, rax
    rcx = v18233;

    // 0x14200278f: or rax, rcx
    rax = v18267;

    // 0x142002795: mov rcx, qword ptr [rbp - 0x228]
    rcx = v6387;

    // 0x1420027a5: mov rsi, qword ptr [rbp - 0x3d0]
    rsi = v6561;

    // 0x1420027b6: mov rdi, qword ptr [rbp - 0x390]
    rdi = v11318;

    // 0x1420027fd: mov r8, rdi
    r8 = v18429;

    // 0x142002800: xor r8, rdx
    r8 = v18436;

    // 0x142002807: mov rcx, r8
    rcx = v18447;

    // 0x14200280e: mov rsi, r8
    rsi = v18447;

    // 0x142002822: mov rbx, rdi
    rbx = v18429;

    // 0x142002825: xor rbx, r9
    rbx = v18476;

    // 0x14200282c: mov rcx, rbx
    rcx = v18487;

    // 0x142002833: mov r11, rbx
    r11 = v18487;

    // 0x142002847: mov r15, rdi
    r15 = v18429;

    // 0x14200284a: xor r15, r14
    r15 = v18516;

    // 0x142002851: mov rcx, r15
    rcx = v18527;

    // 0x142002858: mov r10, r15
    r10 = v18527;

    // 0x14200285f: shr r10, cl
    r10 = v18542;

    // 0x14200286c: xor rdi, r12
    rdi = v18556;

    // 0x142002873: mov rcx, rdi
    rcx = v18565;

    // 0x14200287a: mov r13, rdi
    r13 = v18565;

    // 0x1420028be: or rdx, rcx
    rdx = v18641;

    // 0x1420028d8: or rcx, rdx
    rcx = v18675;

    // 0x142002902: mov rdx, qword ptr [rbp - 0x398]
    rdx = v11671;

    // 0x142002918: mov rax, qword ptr [rbp - 0x318]
    rax = v11802;

    // 0x14200292b: mov rax, qword ptr [rbp - 0x310]
    rax = v11964;

    // 0x14200294f: mov rsi, rdx
    rsi = v18853;

    // 0x142002952: xor rsi, rax
    rsi = v18860;

    // 0x142002959: mov rcx, rsi
    rcx = v18871;

    // 0x142002960: mov rdi, rsi
    rdi = v18871;

    // 0x142002974: mov r11, rdx
    r11 = v18853;

    // 0x142002977: xor r11, r9
    r11 = v18900;

    // 0x14200297e: mov rcx, r11
    rcx = v18911;

    // 0x142002985: mov r8, r11
    r8 = v18911;

    // 0x142002999: mov r10, rdx
    r10 = v18853;

    // 0x14200299c: xor r10, rbx
    r10 = v18940;

    // 0x1420029a3: mov rcx, r10
    rcx = v18951;

    // 0x1420029aa: mov r14, r10
    r14 = v18951;

    // 0x1420029be: xor rdx, r15
    rdx = v18980;

    // 0x1420029c5: mov rcx, rdx
    rcx = v18989;

    // 0x1420029cc: mov r12, rdx
    r12 = v18989;

    // 0x142002a0b: or rcx, rax
    rcx = v19049;

    // 0x142002a25: or rax, rcx
    rax = v19083;

    // 0x142002a73: mov r8, rax
    r8 = v19195;

    // 0x142002a76: xor r8, rdi
    r8 = v19202;

    // 0x142002a7d: mov rcx, r8
    rcx = v19213;

    // 0x142002a84: mov r9, r8
    r9 = v19213;

    // 0x142002a98: mov r12, rax
    r12 = v19195;

    // 0x142002a9b: xor r12, r14
    r12 = v19242;

    // 0x142002aa2: mov rcx, r12
    rcx = v19253;

    // 0x142002aa9: mov rbx, r12
    rbx = v19253;

    // 0x142002abd: mov r15, rax
    r15 = v19195;

    // 0x142002ac0: xor r15, r11
    r15 = v19282;

    // 0x142002ac7: mov rcx, r15
    rcx = v19293;

    // 0x142002ace: mov r10, r15
    r10 = v19293;

    // 0x142002ae9: xor rax, rdx
    rax = v19336;

    // 0x142002af0: mov rcx, rax
    rcx = v19345;

    // 0x142002af7: mov r13, rax
    r13 = v19345;

    // 0x142002b36: or rdi, rcx
    rdi = v19405;

    // 0x142002b50: or rax, rdi
    rax = v19439;

    // 0x142002b56: mov rdx, qword ptr [rbp - 0x3e8]
    rdx = v7727;

    // 0x142002b9b: mov rax, rdx
    rax = v19551;

    // 0x142002b9e: xor rax, r13
    rax = v19558;

    // 0x142002ba5: mov rcx, rax
    rcx = v19569;

    // 0x142002bac: mov rdi, rax
    rdi = v19569;

    // 0x142002bc0: mov r14, rdx
    r14 = v19551;

    // 0x142002bc3: xor r14, r9
    r14 = v19598;

    // 0x142002bca: mov rcx, r14
    rcx = v19609;

    // 0x142002bd1: mov r8, r14
    r8 = v19609;

    // 0x142002be5: mov r15, rdx
    r15 = v19551;

    // 0x142002be8: xor r15, r11
    r15 = v19638;

    // 0x142002bef: mov rcx, r15
    rcx = v19649;

    // 0x142002bf6: mov r10, r15
    r10 = v19649;

    // 0x142002bfd: shr r10, cl
    r10 = v19664;

    // 0x142002c10: xor rdx, rsi
    rdx = v19692;

    // 0x142002c17: mov rcx, rdx
    rcx = v19701;

    // 0x142002c1e: mov r12, rdx
    r12 = v19701;

    // 0x142002c5d: or rcx, rax
    rcx = v19761;

    // 0x142002c77: or rax, rcx
    rax = v19795;

    // 0x142002c7e: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v9280;

    // 0x142002c88: mov rcx, qword ptr [rbp - 0x420]
    rcx = v4710;

    // 0x142002c98: mov rax, qword ptr [rbp - 0x188]
    rax = v9431;

    // 0x142002cab: mov rax, qword ptr [rbp - 0x180]
    rax = v9582;

    // 0x142002ccf: mov rsi, rcx
    rsi = v19919;

    // 0x142002cd2: mov r13, rcx
    r13 = v19919;

    // 0x142002cd5: xor rsi, rax
    rsi = v19926;

    // 0x142002cdc: mov rcx, rsi
    rcx = v19939;

    // 0x142002ce3: mov rdi, rsi
    rdi = v19939;

    // 0x142002cf7: mov r11, r13
    r11 = v19930;

    // 0x142002cfa: xor r11, r9
    r11 = v19968;

    // 0x142002d01: mov rcx, r11
    rcx = v19979;

    // 0x142002d08: mov r8, r11
    r8 = v19979;

    // 0x142002d0f: shr r8, cl
    r8 = v19994;

    // 0x142002d1c: mov r15, r13
    r15 = v19930;

    // 0x142002d1f: xor r15, r14
    r15 = v20008;

    // 0x142002d26: mov rcx, r15
    rcx = v20019;

    // 0x142002d2d: mov r10, r15
    r10 = v20019;

    // 0x142002d41: xor r13, r12
    r13 = v20048;

    // 0x142002d48: mov rcx, r13
    rcx = v20057;

    // 0x142002d4f: mov rdx, r13
    rdx = v20057;

    // 0x142002d99: or rcx, rax
    rcx = v20137;

    // 0x142002db3: or rax, rcx
    rax = v20171;

    // 0x142002db9: mov rcx, qword ptr [rbp - 0x408]
    rcx = v8471;

    // 0x142002dc3: mov rax, qword ptr [rbp - 0x200]
    rax = v4309;

    // 0x142002dcc: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8653;

    // 0x142002ddf: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v8843;

    // 0x142002e03: mov r8, rax
    r8 = v20285;

    // 0x142002e06: xor r8, rdi
    r8 = v20292;

    // 0x142002e0d: mov rcx, r8
    rcx = v20303;

    // 0x142002e14: mov rsi, r8
    rsi = v20303;

    // 0x142002e28: mov r11, rax
    r11 = v20285;

    // 0x142002e2b: xor r11, r9
    r11 = v20332;

    // 0x142002e32: mov rcx, r11
    rcx = v20343;

    // 0x142002e39: mov r14, r11
    r14 = v20343;

    // 0x142002e4d: mov r10, rax
    r10 = v20285;

    // 0x142002e50: xor r10, r15
    r10 = v20372;

    // 0x142002e57: mov rcx, r10
    rcx = v20383;

    // 0x142002e5e: mov r12, r10
    r12 = v20383;

    // 0x142002e72: xor rax, rdx
    rax = v20412;

    // 0x142002e79: mov rcx, rax
    rcx = v20421;

    // 0x142002e80: mov r13, rax
    r13 = v20421;

    // 0x142002ebf: or rdi, rcx
    rdi = v20481;

    // 0x142002edf: or rax, rdi
    rax = v20515;

    // 0x142002ee6: mov rax, qword ptr [rbp - 0x3c8]
    rax = v9630;

    // 0x142002ef0: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v4094;

    // 0x142002f02: mov rax, qword ptr [rbp - 0x198]
    rax = v9763;

    // 0x142002f17: mov rax, qword ptr [rbp - 0x190]
    rax = v9929;

    // 0x142002f3e: mov rdx, r9
    rdx = v20648;

    // 0x142002f41: xor rdx, rbx
    rdx = v20655;

    // 0x142002f48: mov rcx, rdx
    rcx = v20666;

    // 0x142002f4f: mov rdi, rdx
    rdi = v20666;

    // 0x142002f63: mov r12, r9
    r12 = v20648;

    // 0x142002f66: xor r12, r14
    r12 = v20695;

    // 0x142002f6d: mov rcx, r12
    rcx = v20706;

    // 0x142002f74: mov r11, r12
    r11 = v20706;

    // 0x142002f88: mov r15, r9
    r15 = v20648;

    // 0x142002f8b: xor r15, r8
    r15 = v20735;

    // 0x142002f92: mov rcx, r15
    rcx = v20746;

    // 0x142002f99: mov r13, r15
    r13 = v20746;

    // 0x142002fad: xor r9, r10
    r9 = v20775;

    // 0x142002fb4: mov rcx, r9
    rcx = v20784;

    // 0x142002fbb: mov rax, r9
    rax = v20784;

    // 0x142003006: or rdx, rcx
    rdx = v20865;

    // 0x142003022: or rcx, rdx
    rcx = v20899;

    // 0x142003029: mov rcx, qword ptr [rbp - 0x428]
    rcx = v5140;

    // 0x142003033: mov rax, qword ptr [rbp - 0x340]
    rax = v4266;

    // 0x142003043: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5282;

    // 0x142003056: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5448;

    // 0x14200307a: mov r9, rax
    r9 = v21028;

    // 0x14200307d: xor r9, rcx
    r9 = v21035;

    // 0x142003084: mov rcx, r9
    rcx = v21046;

    // 0x14200308b: mov rbx, r9
    rbx = v21046;

    // 0x14200309f: mov r13, rax
    r13 = v21028;

    // 0x1420030a2: xor r13, r12
    r13 = v21075;

    // 0x1420030a9: mov rcx, r13
    rcx = v21086;

    // 0x1420030b0: mov r14, r13
    r14 = v21086;

    // 0x1420030c4: mov rdx, rax
    rdx = v21028;

    // 0x1420030c7: xor rdx, r10
    rdx = v21115;

    // 0x1420030ce: mov rcx, rdx
    rcx = v21126;

    // 0x1420030d5: mov r15, rdx
    r15 = v21126;

    // 0x1420030ed: xor rax, r8
    rax = v21157;

    // 0x1420030f4: mov rcx, rax
    rcx = v21166;

    // 0x1420030fb: mov r11, rax
    r11 = v21166;

    // 0x14200314c: or rdx, rcx
    rdx = v21249;

    // 0x142003169: or rax, rdx
    rax = v21283;

    // 0x142003170: mov rcx, qword ptr [rbp - 0x248]
    rcx = v5510;

    // 0x14200317a: mov rax, qword ptr [rbp - 0x338]
    rax = v5006;

    // 0x14200318a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5648;

    // 0x14200319d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5814;

    // 0x1420031c1: mov r9, rax
    r9 = v21412;

    // 0x1420031c4: xor r9, r8
    r9 = v21419;

    // 0x1420031cb: mov rcx, r9
    rcx = v21430;

    // 0x1420031d2: mov rdi, r9
    rdi = v21430;

    // 0x1420031e6: mov rdx, rax
    rdx = v21412;

    // 0x1420031e9: xor rdx, rbx
    rdx = v21459;

    // 0x1420031f0: mov rcx, rdx
    rcx = v21470;

    // 0x1420031f7: mov r14, rdx
    r14 = v21470;

    // 0x14200320b: mov r10, rax
    r10 = v21412;

    // 0x14200320e: xor r10, r15
    r10 = v21499;

    // 0x142003215: mov rcx, r10
    rcx = v21510;

    // 0x14200321c: mov r12, r10
    r12 = v21510;

    // 0x142003230: xor rax, rsi
    rax = v21539;

    // 0x142003237: mov rcx, rax
    rcx = v21548;

    // 0x14200323e: mov r13, rax
    r13 = v21548;

    // 0x14200327d: or rdx, rcx
    rdx = v21608;

    // 0x14200329d: or rax, rdx
    rax = v21642;

    // 0x1420032a3: mov r8, qword ptr [rbp - 0x348]
    r8 = v4232;

    // 0x1420032e9: mov rdx, r8
    rdx = v21754;

    // 0x1420032ec: xor rdx, rax
    rdx = v21761;

    // 0x1420032f3: mov rcx, rdx
    rcx = v21772;

    // 0x1420032fa: mov r9, rdx
    r9 = v21772;

    // 0x14200330e: mov r13, r8
    r13 = v21754;

    // 0x142003311: xor r13, r12
    r13 = v21801;

    // 0x142003318: mov rcx, r13
    rcx = v21812;

    // 0x14200331f: mov r14, r13
    r14 = v21812;

    // 0x142003333: mov r15, r8
    r15 = v21754;

    // 0x142003336: xor r15, rdi
    r15 = v21841;

    // 0x14200333d: mov rcx, r15
    rcx = v21852;

    // 0x142003344: mov r10, r15
    r10 = v21852;

    // 0x142003358: xor r8, rsi
    r8 = v21881;

    // 0x14200335f: mov rcx, r8
    rcx = v21890;

    // 0x142003366: mov rax, r8
    rax = v21890;

    // 0x1420033b5: or rdx, rcx
    rdx = v21966;

    // 0x1420033d1: or rcx, rdx
    rcx = v22000;

    // 0x1420033d8: mov rax, qword ptr [rbp - 0x3a8]
    rax = v12352;

    // 0x1420033e2: mov r8, qword ptr [rbp - 0x350]
    r8 = v4189;

    // 0x1420033f4: mov rax, qword ptr [rbp - 0x178]
    rax = v12494;

    // 0x142003409: mov rax, qword ptr [rbp - 0x168]
    rax = v12627;

    // 0x142003430: mov rdx, r8
    rdx = v22129;

    // 0x142003433: xor rdx, rax
    rdx = v22136;

    // 0x14200343a: mov rcx, rdx
    rcx = v22147;

    // 0x142003441: mov r9, rdx
    r9 = v22147;

    // 0x142003455: mov r13, r8
    r13 = v22129;

    // 0x142003458: xor r13, r12
    r13 = v22176;

    // 0x14200345f: mov rcx, r13
    rcx = v22187;

    // 0x142003466: mov r14, r13
    r14 = v22187;

    // 0x14200347a: mov r15, r8
    r15 = v22129;

    // 0x14200347d: xor r15, rdi
    r15 = v22216;

    // 0x142003484: mov rcx, r15
    rcx = v22227;

    // 0x14200348b: mov r10, r15
    r10 = v22227;

    // 0x14200349f: xor r8, r11
    r8 = v22256;

    // 0x1420034a6: mov rcx, r8
    rcx = v22265;

    // 0x1420034ad: mov rax, r8
    rax = v22265;

    // 0x1420034fb: or rdx, rcx
    rdx = v22341;

    // 0x142003517: or rcx, rdx
    rcx = v22375;

    // 0x14200351d: mov rcx, qword ptr [rbp - 0x3b0]
    rcx = v12682;

    // 0x142003527: mov rax, qword ptr [rbp - 0x358]
    rax = v4146;

    // 0x142003537: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12817;

    // 0x14200354a: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12965;

    // 0x14200356e: mov rdi, rax
    rdi = v22504;

    // 0x142003571: xor rdi, rcx
    rdi = v22511;

    // 0x142003578: mov rcx, rdi
    rcx = v22522;

    // 0x14200357f: mov r8, rdi
    r8 = v22522;

    // 0x142003593: mov rdx, rax
    rdx = v22504;

    // 0x142003596: xor rdx, r14
    rdx = v22551;

    // 0x14200359d: mov rcx, rdx
    rcx = v22562;

    // 0x1420035a4: mov r9, rdx
    r9 = v22562;

    // 0x1420035b8: mov r12, rax
    r12 = v22504;

    // 0x1420035bb: xor r12, r15
    r12 = v22591;

    // 0x1420035c2: mov rcx, r12
    rcx = v22602;

    // 0x1420035c9: mov r10, r12
    r10 = v22602;

    // 0x1420035dd: xor rax, r11
    rax = v22631;

    // 0x1420035e4: mov rcx, rax
    rcx = v22640;

    // 0x1420035eb: mov r13, rax
    r13 = v22640;

    // 0x142003639: or rdx, rcx
    rdx = v22716;

    // 0x142003655: or rax, rdx
    rax = v22750;

    // 0x14200365c: mov rax, qword ptr [rbp - 0x130]
    rax = v4096;

    // 0x14200369b: mov r8, rax
    r8 = v22855;

    // 0x14200369e: xor r8, rcx
    r8 = v22862;

    // 0x1420036a5: mov rcx, r8
    rcx = v22873;

    // 0x1420036ac: mov r9, r8
    r9 = v22873;

    // 0x1420036c0: mov rdx, rax
    rdx = v22855;

    // 0x1420036c3: xor rdx, r12
    rdx = v22902;

    // 0x1420036ca: mov rcx, rdx
    rcx = v22913;

    // 0x1420036d1: mov r14, rdx
    r14 = v22913;

    // 0x1420036e5: mov r15, rax
    r15 = v22855;

    // 0x1420036e8: xor r15, rdi
    r15 = v22942;

    // 0x1420036ef: mov rcx, r15
    rcx = v22953;

    // 0x1420036f6: mov r10, r15
    r10 = v22953;

    // 0x14200370a: xor rax, r11
    rax = v22982;

    // 0x142003711: mov rcx, rax
    rcx = v22991;

    // 0x142003718: mov r13, rax
    r13 = v22991;

    // 0x142003769: or rdx, rcx
    rdx = v23074;

    // 0x142003773: xor r13, r14
    r13 = 0x86468866a002599;

    // 0x142003785: or rax, rdx
    rax = v23108;

    // 0x142003788: sete dil
    rdi = 0x1;

    // 0x14200378c: mov rsi, qword ptr [rbp - 0x418]
    rsi = v12012;

    // 0x1420037a3: mov rax, qword ptr [rbp - 0xe0]
    rax = v12147;

    // 0x1420037b6: mov rax, qword ptr [rbp - 0xd8]
    rax = v12295;

    // 0x1420037c7: and esi, eax
    rsi = 0x0;

    // 0x1420037c9: movabs r8, 0xecc8da7664d1a629
    r8 = 0xecc8da7664d1a629;

    // 0x1420037d3: mov r9, rsi
    r9 = v23227;

    // 0x1420037d6: xor r9, r8
    r9 = v23234;

    // 0x1420037d9: imul r9, r8
    r9 = 0x6007774cc2cb3291;

    // 0x1420037dd: mov rcx, r9
    rcx = v23245;

    // 0x1420037e4: mov rax, r9
    rax = v23245;

    // 0x1420037eb: shr rax, cl
    rax = 0x1801ddd;

    // 0x1420037ee: movabs rbx, 0x88d8b4676566dd5b
    rbx = 0x88d8b4676566dd5b;

    // 0x1420037f8: mov rdx, rsi
    rdx = v23227;

    // 0x1420037fb: xor rdx, rbx
    rdx = v23274;

    // 0x1420037fe: imul rdx, rbx
    rdx = 0xa1c86b38f1ea3e59;

    // 0x142003802: mov rcx, rdx
    rcx = v23285;

    // 0x142003809: mov r14, rdx
    r14 = v23285;

    // 0x142003810: shr r14, cl
    r14 = 0x28721a;

    // 0x142003813: movabs r15, 0x59b9ad645ab13491
    r15 = 0x59b9ad645ab13491;

    // 0x14200381d: mov r12, rsi
    r12 = v23227;

    // 0x142003820: xor r12, r15
    r12 = v23314;

    // 0x142003823: imul r12, r15
    r12 = 0x47301ee7af4d3a21;

    // 0x142003827: mov rcx, r12
    rcx = v23325;

    // 0x14200382a: shr rcx, 0x3c
    rcx = 0x4;

    // 0x14200382e: mov r10, r12
    r10 = v23325;

    // 0x142003835: shr r10, cl
    r10 = 0x47301ee;

    // 0x142003838: movabs r11, 0xd34e226511b73451
    r11 = 0xd34e226511b73451;

    // 0x1404527f4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1404527f9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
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
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x140452803: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f6d8e9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f6d8fa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x12;
    *(uint8_t*)0x7fff001fefde = 0xf6;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0x64;
    *(uint8_t*)0x7fff001fefdb = 0x3f;
    *(uint8_t*)0x7fff001fefda = 0x9;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fffa4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fffaa3: mov qword ptr [rbp - 0x4e0], rdx
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v2794;

    // 0x141fffb17: mov qword ptr [rbp - 0x4f8], rcx
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v2979;

    // 0x141fffb25: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2997;

    // 0x141fffb3c: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v2910;

    // 0x141fffb68: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v2959;

    // 0x141fffb7c: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v3098;

    // 0x141fffb86: mov byte ptr [rbp - 0xb0], bl
    *(uint8_t*)0x7fff001fed80 = 0x1;

    // 0x141fffbcd: mov qword ptr [rbp - 0x4d8], rdx
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v3191;

    // 0x141fffbdc: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x141fffbe7: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3222;

    // 0x141fffbfc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x580f78458e8b2117;

    // 0x141fffbff: setb byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x141fffc0f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x580f78458e8b2118;

    // 0x141fffc23: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x12;
    *(uint8_t*)0x7fff001fed7e = 0xf6;
    *(uint8_t*)0x7fff001fed7d = 0xdb;
    *(uint8_t*)0x7fff001fed7c = 0x64;
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v2796;

    // 0x141fffc32: mov qword ptr [rbp - 0x528], rcx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x1;
    *(uint8_t*)0x7fff001fe90b = 0x40;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x3d;
    *(uint64_t*)0x7fff001fe908 = v3297;

    // 0x141fffc49: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3320;

    // 0x141fffc6f: mov qword ptr [rbp - 0x4a0], rax
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x60;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x4;
    *(uint64_t*)0x7fff001fe990 = v3360;

    // 0x141fffc9b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3401;

    // 0x141fffcbf: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3439;

    // 0x141fffcf8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3508;

    // 0x141fffd38: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x141fffd45: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t356;
    *(uint8_t*)0x7fff001febfe = t357;
    *(uint8_t*)0x7fff001febfd = t358;
    *(uint8_t*)0x7fff001febfc = t359;
    *(uint8_t*)0x7fff001febfb = t360;
    *(uint8_t*)0x7fff001febfa = t361;
    *(uint8_t*)0x7fff001febf9 = t362;
    *(uint64_t*)0x7fff001febf8 = v3622;

    // 0x141fffd5a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3637;

    // 0x141fffd69: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t370;
    *(uint8_t*)0x7fff001fec6e = t371;
    *(uint8_t*)0x7fff001fec6d = t372;
    *(uint8_t*)0x7fff001fec6c = t373;
    *(uint8_t*)0x7fff001fec6b = t374;
    *(uint8_t*)0x7fff001fec6a = t375;
    *(uint8_t*)0x7fff001fec69 = t376;
    *(uint64_t*)0x7fff001fec68 = v3654;

    // 0x141fffd7a: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x7f;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x1f;
    *(uint8_t*)0x7fff001febc1 = 0xf0;
    *(uint64_t*)0x7fff001febc0 = v2792;

    // 0x141fffd8d: mov qword ptr [rbp - 0x508], rcx
    *(uint8_t*)0x7fff001fe92f = t377;
    *(uint8_t*)0x7fff001fe92e = t378;
    *(uint8_t*)0x7fff001fe92d = t379;
    *(uint8_t*)0x7fff001fe92c = t380;
    *(uint8_t*)0x7fff001fe92b = t381;
    *(uint8_t*)0x7fff001fe92a = t382;
    *(uint8_t*)0x7fff001fe929 = t383;
    *(uint64_t*)0x7fff001fe928 = v3690;

    // 0x141fffdaa: mov qword ptr [rbp - 0x510], rcx
    *(uint8_t*)0x7fff001fe927 = t384;
    *(uint8_t*)0x7fff001fe926 = t385;
    *(uint8_t*)0x7fff001fe925 = t386;
    *(uint8_t*)0x7fff001fe924 = t387;
    *(uint8_t*)0x7fff001fe923 = t388;
    *(uint8_t*)0x7fff001fe922 = t389;
    *(uint8_t*)0x7fff001fe921 = t390;
    *(uint64_t*)0x7fff001fe920 = v3715;

    // 0x141fffdb5: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3734;

    // 0x141fffdbc: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3749;

    // 0x141fffdc3: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3768;

    // 0x141fffddd: sete byte ptr [rbp - 0x108]
    *(uint8_t*)0x7fff001fed28 = 0x0;

    // 0x141fffdee: mov qword ptr [rbp - 0x368], r15
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3397;

    // 0x141fffe1a: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3787;

    // 0x141fffe2e: sete byte ptr [rbp - 0x100]
    *(uint8_t*)0x7fff001fed30 = 0x0;

    // 0x141fffe74: sete byte ptr [rbp - 0xf8]
    *(uint8_t*)0x7fff001fed38 = 0x0;

    // 0x141fffe83: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3994;

    // 0x141fffe92: mov qword ptr [rbp - 0x520], rcx
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v4007;

    // 0x141fffec5: mov qword ptr [rbp - 0x518], rax
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v4045;

    // 0x141fffedd: mov qword ptr [rbp - 0x4b0], rdx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v4074;

    // 0x141fffeee: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4096;

    // 0x141fffeff: mov dword ptr [rbp - 0x2a0], edx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x141ffff0e: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v4146;

    // 0x141ffff28: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v4189;

    // 0x141ffff42: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v4232;

    // 0x141ffff57: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v4266;

    // 0x141ffff79: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4309;

    // 0x141ffffd9: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0xc6;
    *(uint8_t*)0x7fff001feac6 = 0x72;
    *(uint8_t*)0x7fff001feac5 = 0x3c;
    *(uint8_t*)0x7fff001feac4 = 0xff;
    *(uint8_t*)0x7fff001feac3 = 0x35;
    *(uint8_t*)0x7fff001feac2 = 0x74;
    *(uint8_t*)0x7fff001feac1 = 0xf0;
    *(uint64_t*)0x7fff001feac0 = v4425;

    // 0x141ffffe5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4438;

    // 0x141ffffee: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4451;

    // 0x141fffffa: mov qword ptr [rbp - 0x498], rdi
    *(uint8_t*)0x7fff001fe99f = t391;
    *(uint8_t*)0x7fff001fe99e = t392;
    *(uint8_t*)0x7fff001fe99d = t393;
    *(uint8_t*)0x7fff001fe99c = t394;
    *(uint8_t*)0x7fff001fe99b = t395;
    *(uint8_t*)0x7fff001fe99a = t396;
    *(uint8_t*)0x7fff001fe999 = t397;
    *(uint64_t*)0x7fff001fe998 = v4464;

    // 0x142000006: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = t398;
    *(uint8_t*)0x7fff001fec46 = t399;
    *(uint8_t*)0x7fff001fec45 = t400;
    *(uint8_t*)0x7fff001fec44 = t401;
    *(uint8_t*)0x7fff001fec43 = t402;
    *(uint8_t*)0x7fff001fec42 = t403;
    *(uint8_t*)0x7fff001fec41 = t404;
    *(uint64_t*)0x7fff001fec40 = v4477;

    // 0x142000012: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4490;

    // 0x14200001e: mov qword ptr [rbp - 0x330], rdi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4503;

    // 0x14200002d: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t405;
    *(uint8_t*)0x7fff001fec56 = t406;
    *(uint8_t*)0x7fff001fec55 = t407;
    *(uint8_t*)0x7fff001fec54 = t408;
    *(uint8_t*)0x7fff001fec53 = t409;
    *(uint8_t*)0x7fff001fec52 = t410;
    *(uint8_t*)0x7fff001fec51 = t411;
    *(uint64_t*)0x7fff001fec50 = v4516;

    // 0x14200003c: mov qword ptr [rbp - 0x4c8], rdi
    *(uint8_t*)0x7fff001fe96f = t412;
    *(uint8_t*)0x7fff001fe96e = t413;
    *(uint8_t*)0x7fff001fe96d = t414;
    *(uint8_t*)0x7fff001fe96c = t415;
    *(uint8_t*)0x7fff001fe96b = t416;
    *(uint8_t*)0x7fff001fe96a = t417;
    *(uint8_t*)0x7fff001fe969 = t418;
    *(uint64_t*)0x7fff001fe968 = v4529;

    // 0x14200004b: mov qword ptr [rbp - 0x4d0], rdi
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v4542;

    // 0x14200005a: mov qword ptr [rbp - 0x4e8], rdi
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v4555;

    // 0x142000069: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = t419;
    *(uint8_t*)0x7fff001febbe = t420;
    *(uint8_t*)0x7fff001febbd = t421;
    *(uint8_t*)0x7fff001febbc = t422;
    *(uint8_t*)0x7fff001febbb = t423;
    *(uint8_t*)0x7fff001febba = t424;
    *(uint8_t*)0x7fff001febb9 = t425;
    *(uint64_t*)0x7fff001febb8 = v4568;

    // 0x142000078: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4581;

    // 0x14200008c: mov qword ptr [rbp - 0x500], rdi
    *(uint8_t*)0x7fff001fe937 = t426;
    *(uint8_t*)0x7fff001fe936 = t427;
    *(uint8_t*)0x7fff001fe935 = t428;
    *(uint8_t*)0x7fff001fe934 = t429;
    *(uint8_t*)0x7fff001fe933 = t430;
    *(uint8_t*)0x7fff001fe932 = t431;
    *(uint8_t*)0x7fff001fe931 = t432;
    *(uint64_t*)0x7fff001fe930 = v4596;

    // 0x142000097: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x13;
    *(uint8_t*)0x7fff001ff009 = 0xf9;
    *(uint64_t*)0x7fff001ff008 = v4609;

    // 0x1420000db: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v4688;

    // 0x1420000e9: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v4710;

    // 0x1420000f8: mov qword ptr [rbp - 0x4b8], r13
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v4730;

    // 0x142000111: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000119: mov dword ptr [rbp - 0x2e8], edx
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x1;
    *(uint32_t*)0x7fff001feb48 = 0x1;

    // 0x142000129: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4368;

    // 0x142000158: mov qword ptr [rbp - 0x1d0], r14
    *(uint64_t*)0x7fff001fec60 = v4755;

    // 0x14200016b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000174: mov dword ptr [rbp - 0x2e4], ecx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x1;
    *(uint32_t*)0x7fff001feb4c = 0x1;

    // 0x1420001b0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420001c7: mov byte ptr [rbp - 0x31], dl
    *(uint8_t*)0x7fff001fedff = 0x1;

    // 0x1420001d1: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v4975;

    // 0x1420001d8: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4094;

    // 0x1420001e6: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v5006;

    // 0x1420001fb: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x142000246: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v5140;

    // 0x142000275: mov byte ptr [rbp - 0x2d], al
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x142000278: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200027f: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000295: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5282;

    // 0x1420002c8: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420002cf: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420002db: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420002f6: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5448;

    // 0x142000326: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5510;

    // 0x14200034b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4594;

    // 0x14200035a: mov byte ptr [rbp - 0x2f], al
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x14200035d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000364: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200037a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5648;

    // 0x1420003ad: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420003b4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420003c0: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420003db: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5814;

    // 0x142000437: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14200043f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5865;

    // 0x14200044b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000453: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v5984;

    // 0x14200045a: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000470: mov qword ptr [rbp - 0x3d8], r14
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v6038;

    // 0x14200049c: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420004a2: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420004b0: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420004ca: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v6187;

    // 0x142000532: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200053d: mov qword ptr [rbp - 0x230], rsi
    *(uint64_t*)0x7fff001fec00 = v6335;

    // 0x142000544: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000555: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v6387;

    // 0x14200057e: mov qword ptr [rbp - 0x4c0], r12
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x7f;
    *(uint8_t*)0x7fff001fe974 = 0xff;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x1f;
    *(uint8_t*)0x7fff001fe971 = 0xee;
    *(uint64_t*)0x7fff001fe970 = v2673;

    // 0x14200058c: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200059a: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420005a5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420005bc: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v6561;

    // 0x142000641: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000649: mov dword ptr [rbp - 0x2dc], ecx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint32_t*)0x7fff001feb54 = 0x1;

    // 0x14200065c: mov qword ptr [rbp - 0x268], r11
    *(uint64_t*)0x7fff001febc8 = v6590;

    // 0x14200068b: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v6706;

    // 0x14200069e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420006a6: mov dword ptr [rbp - 0x2d0], ecx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x1;
    *(uint32_t*)0x7fff001feb60 = 0x1;

    // 0x1420006e5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420006f0: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint32_t*)0x7fff001feb5c = 0x1;

    // 0x142000709: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6954;

    // 0x142000726: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v6992;

    // 0x14200073c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7032;

    // 0x142000757: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200075d: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200076c: mov qword ptr [rbp - 0x400], rsi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v7116;

    // 0x14200078c: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v7170;

    // 0x1420007a4: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420007af: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420007b7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420007cf: mov qword ptr [rbp - 0x3f8], rsi
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v7288;

    // 0x142000804: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v7377;

    // 0x142000819: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000822: mov dword ptr [rbp - 0x2cc], esi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint32_t*)0x7fff001feb64 = 0x0;

    // 0x142000828: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200082e: mov qword ptr [rbp - 0x430], rsi
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v7446;

    // 0x14200084b: mov dword ptr [rbp - 0x2c8], r14d
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x14200085a: mov dword ptr [rbp - 0x250], r14d
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x14200087e: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000888: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000896: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420008ad: mov dword ptr [rbp - 0x2c4], ecx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x1420008b6: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1420008e4: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v7727;

    // 0x142000903: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7776;

    // 0x14200091f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7822;

    // 0x14200092d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000939: mov byte ptr [rbp - 0x2a], dl
    *(uint8_t*)0x7fff001fee06 = 0x0;

    // 0x14200093c: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000950: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142000977: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v7965;

    // 0x142000985: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000997: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200099c: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420009b2: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1420009da: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8120;

    // 0x142000a10: mov byte ptr [rbp - 0x30], sil
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x142000a14: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000a1a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000a30: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142000a56: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000a68: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000a6d: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000a83: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x142000ab1: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v8471;

    // 0x142000adb: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v8533;

    // 0x142000afc: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8579;

    // 0x142000b03: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000b0c: mov byte ptr [rbp - 0x2b], dl
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x142000b0f: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000b26: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8653;

    // 0x142000b5a: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v8722;

    // 0x142000b6b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000b74: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000b7e: test r8b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000ba1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8843;

    // 0x142000bdc: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v8911;

    // 0x142000c11: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000c1d: mov byte ptr [rbp - 0x23], al
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x142000c20: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000c32: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v9051;

    // 0x142000c63: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000c74: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000c80: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000c99: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v9214;

    // 0x142000cd3: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v9280;

    // 0x142000cf7: mov qword ptr [rbp - 0x168], r11
    *(uint64_t*)0x7fff001fecc8 = v8968;

    // 0x142000d15: mov byte ptr [rbp - 0x28], bl
    *(uint8_t*)0x7fff001fee08 = 0x0;

    // 0x142000d18: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000d1e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000d33: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9431;

    // 0x142000d61: cmp r14b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000d67: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000d72: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000d8c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9582;

    // 0x142000dba: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v9630;

    // 0x142000dea: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000df4: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x142000df7: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000e0c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9763;

    // 0x142000e3c: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000e46: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000e54: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000e6f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9929;

    // 0x142000ef4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000efc: mov dword ptr [rbp - 0x2c0], edx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x1;
    *(uint32_t*)0x7fff001feb70 = 0x1;

    // 0x142000f0c: mov qword ptr [rbp - 0x260], rdi
    *(uint64_t*)0x7fff001febd0 = v9969;

    // 0x142000f42: mov qword ptr [rbp - 0x220], r9
    *(uint64_t*)0x7fff001fec10 = v10065;

    // 0x142000f55: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000f5d: mov dword ptr [rbp - 0x2bc], ecx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x1;
    *(uint32_t*)0x7fff001feb74 = 0x1;

    // 0x142000f9c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000fa7: mov dword ptr [rbp - 0x2b8], eax
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x1;
    *(uint32_t*)0x7fff001feb78 = 0x1;

    // 0x142000fea: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142000ff1: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001021: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200102e: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001034: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001073: mov qword ptr [rbp - 0x3f0], rdi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v10633;

    // 0x142001092: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200109b: mov dword ptr [rbp - 0x2b0], eax
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1420010a1: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420010a7: mov qword ptr [rbp - 0x308], r10
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10711;

    // 0x1420010c1: mov dword ptr [rbp - 0x2ac], esi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x1420010cd: mov dword ptr [rbp - 0x298], esi
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x1420010ed: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420010fe: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001104: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001119: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x142001122: mov dword ptr [rbp - 0x294], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x142001174: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200117d: mov dword ptr [rbp - 0x288], esi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x142001183: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200119f: mov dword ptr [rbp - 0x284], esi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1420011bf: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420011c9: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420011d0: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420011ef: mov dword ptr [rbp - 0x280], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x142001212: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11318;

    // 0x142001240: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200124b: mov byte ptr [rbp - 0x2e], dl
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x14200124e: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001268: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142001283: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200128f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200129a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420012b2: mov dword ptr [rbp - 0x150], eax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1420012e0: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v11671;

    // 0x142001306: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x142001309: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200130f: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001330: mov qword ptr [rbp - 0x318], r10
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v11802;

    // 0x14200134d: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001355: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001360: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001387: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11964;

    // 0x1420013b3: mov qword ptr [rbp - 0x418], rcx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v12012;

    // 0x1420013dc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420013e7: mov byte ptr [rbp - 0x2c], dl
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x1420013ea: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001410: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12147;

    // 0x142001428: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200143a: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001442: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200145d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12295;

    // 0x142001494: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v12352;

    // 0x1420014c6: mov byte ptr [rbp - 0x26], bl
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x1420014c9: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420014ce: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420014f4: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12494;

    // 0x14200150e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001513: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200151e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200153a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12627;

    // 0x14200156f: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v12682;

    // 0x142001598: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420015a3: mov byte ptr [rbp - 0x27], dl
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x1420015a6: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420015cc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12817;

    // 0x1420015ee: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420015f4: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420015fe: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001619: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12965;

    // 0x14200169b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420016a3: mov dword ptr [rbp - 0x2b4], ecx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint32_t*)0x7fff001feb7c = 0x1;

    // 0x1420016d5: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v13088;

    // 0x1420016e6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420016f1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13219;

    // 0x142001727: mov dword ptr [rbp - 0x27c], ebx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x142001743: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001749: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x142001760: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x48;
    *(uint8_t*)0x7fff001fed6e = 0x80;
    *(uint8_t*)0x7fff001fed6d = 0x40;
    *(uint8_t*)0x7fff001fed6c = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v13343;

    // 0x14200176d: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v13364;

    // 0x1420017af: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x6;

    // 0x1420017c3: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14200184e: mov qword ptr [rbp - 0x490], rdi
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v13652;

    // 0x142001859: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v13665;

    // 0x142001878: mov ecx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x14200187f: and ecx, esi
    *(bytes<0>*)<sym> = t434;

    // 0x142001881: lea r8d, [rdi + rdx]
    *(bytes<0>*)<sym> = t435;

    // 0x142001885: and edx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x142001887: and r8d, esi
    *(bytes<0>*)<sym> = t437;

    // 0x14200188a: cmp r8d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x14200188d: adc eax, 0
    *(bytes<0>*)<sym> = t439;

    // 0x142001892: and edx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x142001897: test r8d, r8d
    *(bytes<0>*)<sym> = v13735;

    // 0x14200189e: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t441;

    // 0x1420018a2: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t442;

    // 0x1420018b6: cmp edx, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x1420018c3: movzx eax, r15b
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x142001986: mov qword ptr [rbp - 0x218], r11
    *(uint64_t*)0x7fff001fec18 = v14054;

    // 0x14200199e: mov ecx, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x142001a42: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t447;
    *(uint8_t*)0x7fff001fee2e = t448;
    *(uint8_t*)0x7fff001fee2d = t449;
    *(uint8_t*)0x7fff001fee2c = t450;
    *(uint8_t*)0x7fff001fee2b = t451;
    *(uint8_t*)0x7fff001fee2a = t452;
    *(uint8_t*)0x7fff001fee29 = t453;
    *(uint64_t*)0x7fff001fee28 = v14263;

    // 0x142001a9b: movzx ecx, r11b
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x142001a9f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t456;
    *(uint8_t*)0x7fff001fedde = t457;
    *(uint8_t*)0x7fff001feddd = t458;
    *(uint8_t*)0x7fff001feddc = t459;
    *(uint8_t*)0x7fff001feddb = t460;
    *(uint8_t*)0x7fff001fedda = t461;
    *(uint8_t*)0x7fff001fedd9 = t462;
    *(uint64_t*)0x7fff001fedd8 = v14371;

    // 0x142001aff: mov qword ptr [rbp - 0x488], rcx
    *(uint8_t*)0x7fff001fe9af = t463;
    *(uint8_t*)0x7fff001fe9ae = t464;
    *(uint8_t*)0x7fff001fe9ad = t465;
    *(uint8_t*)0x7fff001fe9ac = t466;
    *(uint8_t*)0x7fff001fe9ab = t467;
    *(uint8_t*)0x7fff001fe9aa = t468;
    *(uint8_t*)0x7fff001fe9a9 = t469;
    *(uint64_t*)0x7fff001fe9a8 = v14470;

    // 0x142001b10: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = t470;
    *(uint8_t*)0x7fff001fec4e = t471;
    *(uint8_t*)0x7fff001fec4d = t472;
    *(uint8_t*)0x7fff001fec4c = t473;
    *(uint8_t*)0x7fff001fec4b = t474;
    *(uint8_t*)0x7fff001fec4a = t475;
    *(uint8_t*)0x7fff001fec49 = t476;
    *(uint64_t*)0x7fff001fec48 = v14291;

    // 0x142001b1e: mov byte ptr [rbp - 0x24], r10b
    *(uint8_t*)0x7fff001fee0c = t477;
    *(uint8_t*)0x7fff001fee0c = t477;

    // 0x142001b44: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t478;
    *(uint8_t*)0x7fff001fec26 = t479;
    *(uint8_t*)0x7fff001fec25 = t480;
    *(uint8_t*)0x7fff001fec24 = t481;
    *(uint8_t*)0x7fff001fec23 = t482;
    *(uint8_t*)0x7fff001fec22 = t483;
    *(uint8_t*)0x7fff001fec21 = t484;
    *(uint64_t*)0x7fff001fec20 = v14466;

    // 0x142001b58: mov qword ptr [rbp - 0x480], rcx
    *(uint8_t*)0x7fff001fe9b7 = t485;
    *(uint8_t*)0x7fff001fe9b6 = t486;
    *(uint8_t*)0x7fff001fe9b5 = t487;
    *(uint8_t*)0x7fff001fe9b4 = t488;
    *(uint8_t*)0x7fff001fe9b3 = t489;
    *(uint8_t*)0x7fff001fe9b2 = t490;
    *(uint8_t*)0x7fff001fe9b1 = t491;
    *(uint64_t*)0x7fff001fe9b0 = v14576;

    // 0x142001b6f: mov byte ptr [rbp - 0x25], bl
    *(uint8_t*)0x7fff001fee0b = t492;
    *(uint8_t*)0x7fff001fee0b = t492;

    // 0x142001b8a: mov ecx, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x142001b8f: movzx ecx, cl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x142001ba9: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = t496;
    *(uint8_t*)0x7fff001fe9be = t497;
    *(uint8_t*)0x7fff001fe9bd = t498;
    *(uint8_t*)0x7fff001fe9bc = t499;
    *(uint8_t*)0x7fff001fe9bb = t500;
    *(uint8_t*)0x7fff001fe9ba = t501;
    *(uint8_t*)0x7fff001fe9b9 = t502;
    *(uint64_t*)0x7fff001fe9b8 = v14674;

    // 0x142001bb9: mov dword ptr [rbp - 0x2a4], esi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = t503;
    *(uint32_t*)0x7fff001feb8c = t504;

    // 0x142001bbf: and ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x142001bc1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v14704;

    // 0x142001bcf: lea r10d, [r13 + 8]
    *(bytes<0>*)<sym> = t513;

    // 0x142001bd8: and r10d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x142001be8: cmp r10d, 8
    *(bytes<0>*)<sym> = t515;

    // 0x142001bef: add ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x142001c02: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t517;

    // 0x142001c17: mov qword ptr [rbp - 0x388], rdi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v14829;

    // 0x142001c22: mov qword ptr [rbp - 0x470], rdi
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v14842;

    // 0x142001c7f: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x142001cae: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t520;
    *(uint8_t*)0x7fff001fed46 = t521;
    *(uint8_t*)0x7fff001fed45 = t522;
    *(uint8_t*)0x7fff001fed44 = t523;
    *(uint8_t*)0x7fff001fed43 = t524;
    *(uint8_t*)0x7fff001fed42 = t525;
    *(uint8_t*)0x7fff001fed41 = t526;
    *(uint64_t*)0x7fff001fed40 = v15005;

    // 0x142001cd0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001cd6: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x142001ce3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15074;

    // 0x142001cf4: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v14855;

    // 0x142001d1d: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x95;
    *(uint8_t*)0x7fff001feab6 = 0xc1;
    *(uint8_t*)0x7fff001feab5 = 0x84;
    *(uint8_t*)0x7fff001feab4 = 0xb8;
    *(uint8_t*)0x7fff001feab3 = 0x37;
    *(uint8_t*)0x7fff001feab2 = 0xbb;
    *(uint8_t*)0x7fff001feab1 = 0x2c;
    *(uint64_t*)0x7fff001feab0 = v14988;

    // 0x142001d32: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001d38: mov dword ptr [rbp - 0x2d8], ecx
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x142001d44: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x142001d8d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142001d94: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142001da1: mov dword ptr [rbp - 0x14c], edi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x142001e79: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v15549;

    // 0x142001e92: mov qword ptr [rbp - 0x460], rax
    *(uint8_t*)0x7fff001fe9d7 = t527;
    *(uint8_t*)0x7fff001fe9d6 = t528;
    *(uint8_t*)0x7fff001fe9d5 = t529;
    *(uint8_t*)0x7fff001fe9d4 = t530;
    *(uint8_t*)0x7fff001fe9d3 = t531;
    *(uint8_t*)0x7fff001fe9d2 = t532;
    *(uint8_t*)0x7fff001fe9d1 = t533;
    *(uint64_t*)0x7fff001fe9d0 = v15580;

    // 0x142001e9c: mov ebx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x142001e9e: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = t535;
    *(uint32_t*)0x7fff001feba0 = t534;

    // 0x142001ee0: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = t536;
    *(uint8_t*)0x7fff001fe9de = t537;
    *(uint8_t*)0x7fff001fe9dd = t538;
    *(uint8_t*)0x7fff001fe9dc = t539;
    *(uint8_t*)0x7fff001fe9db = t540;
    *(uint8_t*)0x7fff001fe9da = t541;
    *(uint8_t*)0x7fff001fe9d9 = t542;
    *(uint64_t*)0x7fff001fe9d8 = v15670;

    // 0x142001ef5: mov byte ptr [rbp - 0x21], sil
    *(uint8_t*)0x7fff001fee0f = t543;
    *(uint8_t*)0x7fff001fee0f = t543;

    // 0x142001f11: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x142001f15: movzx r10d, cl
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x142001f32: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = t547;
    *(uint8_t*)0x7fff001fe9e6 = t548;
    *(uint8_t*)0x7fff001fe9e5 = t549;
    *(uint8_t*)0x7fff001fe9e4 = t550;
    *(uint8_t*)0x7fff001fe9e3 = t551;
    *(uint8_t*)0x7fff001fe9e2 = t552;
    *(uint8_t*)0x7fff001fe9e1 = t553;
    *(uint64_t*)0x7fff001fe9e0 = v15773;

    // 0x142001f3c: mov dword ptr [rbp - 0x28c], edx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = t554;
    *(uint32_t*)0x7fff001feba4 = t555;

    // 0x142001f9c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15891;

    // 0x142001fa3: and r10d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x142001fa6: or r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t557;

    // 0x142001fad: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v15913;

    // 0x142001fc3: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t565;
    *(uint8_t*)0x7fff001feda6 = t566;
    *(uint8_t*)0x7fff001feda5 = t567;
    *(uint8_t*)0x7fff001feda4 = t568;
    *(uint8_t*)0x7fff001feda3 = t569;
    *(uint8_t*)0x7fff001feda2 = t570;
    *(uint8_t*)0x7fff001feda1 = t571;
    *(uint64_t*)0x7fff001feda0 = v15953;

    // 0x142001feb: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = t572;
    *(uint8_t*)0x7fff001fe9ee = t573;
    *(uint8_t*)0x7fff001fe9ed = t574;
    *(uint8_t*)0x7fff001fe9ec = t575;
    *(uint8_t*)0x7fff001fe9eb = t576;
    *(uint8_t*)0x7fff001fe9ea = t577;
    *(uint8_t*)0x7fff001fe9e9 = t578;
    *(uint64_t*)0x7fff001fe9e8 = v15991;

    // 0x142001fff: sete byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = t579;
    *(uint8_t*)0x7fff001fee25 = t579;

    // 0x142002032: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = t580;
    *(uint8_t*)0x7fff001fe9f6 = t581;
    *(uint8_t*)0x7fff001fe9f5 = t582;
    *(uint8_t*)0x7fff001fe9f4 = t583;
    *(uint8_t*)0x7fff001fe9f3 = t584;
    *(uint8_t*)0x7fff001fe9f2 = t585;
    *(uint8_t*)0x7fff001fe9f1 = t586;
    *(uint64_t*)0x7fff001fe9f0 = v16073;

    // 0x142002046: sete byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = t587;
    *(uint8_t*)0x7fff001fee26 = t587;

    // 0x142002079: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = t588;
    *(uint8_t*)0x7fff001fe9fe = t589;
    *(uint8_t*)0x7fff001fe9fd = t590;
    *(uint8_t*)0x7fff001fe9fc = t591;
    *(uint8_t*)0x7fff001fe9fb = t592;
    *(uint8_t*)0x7fff001fe9fa = t593;
    *(uint8_t*)0x7fff001fe9f9 = t594;
    *(uint64_t*)0x7fff001fe9f8 = v16155;

    // 0x142002080: sete byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = t595;
    *(uint8_t*)0x7fff001fee27 = t595;

    // 0x142002095: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t596;
    *(uint8_t*)0x7fff001fee2e = t597;
    *(uint8_t*)0x7fff001fee2d = t598;
    *(uint8_t*)0x7fff001fee2c = t599;
    *(uint8_t*)0x7fff001fee2b = t600;
    *(uint8_t*)0x7fff001fee2a = t601;
    *(uint8_t*)0x7fff001fee29 = t602;
    *(uint64_t*)0x7fff001fee28 = v16186;

    // 0x1420020e5: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v16275;

    // 0x142002105: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0x65;
    *(uint8_t*)0x7fff001fed45 = 0x76;
    *(uint8_t*)0x7fff001fed44 = 0x8b;
    *(uint8_t*)0x7fff001fed43 = 0x63;
    *(uint8_t*)0x7fff001fed42 = 0xa7;
    *(uint8_t*)0x7fff001fed41 = 0x42;
    *(uint64_t*)0x7fff001fed40 = v16324;

    // 0x14200211c: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xd1;
    *(uint8_t*)0x7fff001fec56 = 0x6c;
    *(uint8_t*)0x7fff001fec55 = 0x74;
    *(uint8_t*)0x7fff001fec54 = 0xe8;
    *(uint8_t*)0x7fff001fec53 = 0x40;
    *(uint8_t*)0x7fff001fec52 = 0x6a;
    *(uint8_t*)0x7fff001fec51 = 0xec;
    *(uint64_t*)0x7fff001fec50 = v16348;

    // 0x142002178: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v16438;

    // 0x14200218d: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v16469;

    // 0x142002247: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x48;
    *(uint8_t*)0x7fff001fec5e = 0x7f;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0x28;
    *(uint8_t*)0x7fff001fec5b = 0x7d;
    *(uint8_t*)0x7fff001fec5a = 0xce;
    *(uint8_t*)0x7fff001fec59 = 0xd2;
    *(uint64_t*)0x7fff001fec58 = v16689;

    // 0x14200229d: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x47;
    *(uint8_t*)0x7fff001fec1e = 0xc0;
    *(uint8_t*)0x7fff001fec1d = 0xc1;
    *(uint8_t*)0x7fff001fec1c = 0xb3;
    *(uint8_t*)0x7fff001fec1b = 0x53;
    *(uint8_t*)0x7fff001fec1a = 0x86;
    *(uint8_t*)0x7fff001fec19 = 0x65;
    *(uint64_t*)0x7fff001fec18 = v16793;

    // 0x1420022c6: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x5e;
    *(uint8_t*)0x7fff001fec26 = 0x4f;
    *(uint8_t*)0x7fff001fec25 = 0x69;
    *(uint8_t*)0x7fff001fec24 = 0xfa;
    *(uint8_t*)0x7fff001fec23 = 0x8f;
    *(uint8_t*)0x7fff001fec22 = 0xb9;
    *(uint8_t*)0x7fff001fec21 = 0xe9;
    *(uint64_t*)0x7fff001fec20 = v16842;

    // 0x1420022ef: mov qword ptr [rbp - 0x378], rdi
    *(uint8_t*)0x7fff001feabf = 0xa0;
    *(uint8_t*)0x7fff001feabe = 0xf8;
    *(uint8_t*)0x7fff001feabd = 0x35;
    *(uint8_t*)0x7fff001feabc = 0x93;
    *(uint8_t*)0x7fff001feabb = 0xd9;
    *(uint8_t*)0x7fff001feaba = 0xcc;
    *(uint8_t*)0x7fff001feab9 = 0x11;
    *(uint64_t*)0x7fff001feab8 = v16891;

    // 0x142002318: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xc1;
    *(uint8_t*)0x7fff001fee1e = 0xad;
    *(uint8_t*)0x7fff001fee1d = 0x9b;
    *(uint8_t*)0x7fff001fee1c = 0x79;
    *(uint64_t*)0x7fff001fee18 = v16940;

    // 0x142002333: movzx esi, cl
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x14200237e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17064;

    // 0x1420023a3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17119;

    // 0x1420023c3: mov qword ptr [rbp - 0x268], r12
    *(uint8_t*)0x7fff001febcf = 0x6c;
    *(uint8_t*)0x7fff001febce = 0x72;
    *(uint8_t*)0x7fff001febcd = 0x34;
    *(uint8_t*)0x7fff001febcc = 0xb7;
    *(uint8_t*)0x7fff001febcb = 0x96;
    *(uint8_t*)0x7fff001febca = 0x60;
    *(uint8_t*)0x7fff001febc9 = 0xb1;
    *(uint64_t*)0x7fff001febc8 = v17150;

    // 0x142002415: mov qword ptr [rbp - 0x260], rbx
    *(uint8_t*)0x7fff001febd7 = t605;
    *(uint8_t*)0x7fff001febd6 = t606;
    *(uint8_t*)0x7fff001febd5 = t607;
    *(uint8_t*)0x7fff001febd4 = t608;
    *(uint8_t*)0x7fff001febd3 = t609;
    *(uint8_t*)0x7fff001febd2 = t610;
    *(uint8_t*)0x7fff001febd1 = t611;
    *(uint64_t*)0x7fff001febd0 = v17242;

    // 0x142002438: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17267;

    // 0x142002475: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x94;
    *(uint8_t*)0x7fff001fecfe = 0xac;
    *(uint8_t*)0x7fff001fecfd = 0xc6;
    *(uint8_t*)0x7fff001fecfc = 0xad;
    *(uint8_t*)0x7fff001fecfb = 0xb7;
    *(uint8_t*)0x7fff001fecfa = 0xc;
    *(uint8_t*)0x7fff001fecf9 = 0x9;
    *(uint64_t*)0x7fff001fecf8 = v17358;

    // 0x142002482: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17094;

    // 0x142002496: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17405;

    // 0x1420024d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17508;

    // 0x1420024f4: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t612;
    *(uint8_t*)0x7fff001fec66 = t613;
    *(uint8_t*)0x7fff001fec65 = t614;
    *(uint8_t*)0x7fff001fec64 = t615;
    *(uint8_t*)0x7fff001fec63 = t616;
    *(uint8_t*)0x7fff001fec62 = t617;
    *(uint8_t*)0x7fff001fec61 = t618;
    *(uint64_t*)0x7fff001fec60 = v17540;

    // 0x142002548: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17614;

    // 0x1420025b3: mov qword ptr [rbp - 0x220], r11
    *(uint8_t*)0x7fff001fec17 = t619;
    *(uint8_t*)0x7fff001fec16 = t620;
    *(uint8_t*)0x7fff001fec15 = t621;
    *(uint8_t*)0x7fff001fec14 = t622;
    *(uint8_t*)0x7fff001fec13 = t623;
    *(uint8_t*)0x7fff001fec12 = t624;
    *(uint8_t*)0x7fff001fec11 = t625;
    *(uint64_t*)0x7fff001fec10 = v17760;

    // 0x1420025bd: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v17779;

    // 0x142002677: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17965;

    // 0x1420027c3: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v18359;

    // 0x14200290f: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v18781;

    // 0x14200310a: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x1;
    *(uint32_t*)0x7fff001fee28 = 0x1ff;

    // 0x142003727: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3e;
    *(uint32_t*)0x7fff001fee18 = 0x3e00;
```
