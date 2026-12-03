var _____WB$wombat$assign$function_____=function(name){return (globalThis._wb_wombat && globalThis._wb_wombat.local_init && globalThis._wb_wombat.local_init(name))||globalThis[name];};if(!globalThis.__WB_pmw){globalThis.__WB_pmw=function(obj){this.__WB_source=obj;return this;}}{
let window = _____WB$wombat$assign$function_____("window");
let self = _____WB$wombat$assign$function_____("self");
let document = _____WB$wombat$assign$function_____("document");
let location = _____WB$wombat$assign$function_____("location");
let top = _____WB$wombat$assign$function_____("top");
let parent = _____WB$wombat$assign$function_____("parent");
let frames = _____WB$wombat$assign$function_____("frames");
let opener = _____WB$wombat$assign$function_____("opener");
W.swf=function(a,b,c,d,e){
	if(a)this.n=a;this.u=b?b:this.n;this.w=c||1;this.h=d||1;
	if(e)this.varz=e;if(!W['swfob_'+this.n])W['swfob_'+this.n]=true;
	var iam="dge('swfob_"+this.n+"')",sj="if(typeof("+iam+")=='function')if("+iam+".GotoFrame){"+iam;
	this.frame=fzz(sj+".GotoFrame(a);"+iam+".Play();return true}return false");
	this.stop=fzz(sj+".StopPlay()}");return this
};
swf.prototype={
	H:0,varz:'',
	draw:function(nuu,varz,chain){
		var mw=this.w=='100%',mh=this.h=='100%',cls=(mw?'wide tac':'');if(chain&&varz==swf.varz)return false;var wh=' width="'+this.w+'" '+(typeof(this.h)=='number'||mh?'height="'+this.h+'"':'');
		if(varz)this.varz=varz;if(nuu)this.u=nuu;if(cls)cls=' class="'+cls+'"';else if(this.H&&!varz){return dr(this.H,'swf_'+this.n)||'<div'+cls+' id="swf_'+this.n+'">'+this.H+'</div>'
	}
	var h=[,],i=2;while(i--){var pm=i?fzz("'<param name=\"'+a+'\" value=\"'+b+'\">'",1):fzz("' '+a+'=\"'+b+'\"'",1);h[i]=i?'<object id="swfob_'+this.n+'"'+wh
+' CLASSID="clsid:D27CDB6E-AE6D-11cf-96B8-444553540000" codebase="https://web.archive.org/web/20130313044930/http://fpdownload.macromedia.com/pub/shockwave/cabs/flash/swflash.cab#version=6,0,65,0">'
+pm('Movie',this.u+'.swf?'+this.varz)
:'\n<embed src="'+this.u+'.swf?'+this.varz+'" name="swfNM_'+this.n+'" id="swfob_'+this.n+'"'+wh;h[i]+=pm('allowScriptAccess','always')+(parseInt(this.w,10)>1?pm('wmode','transparent')+pm('quality','high'):'')+(i?'':' type="application/x-shockwave-flash" pluginspage="https://web.archive.org/web/20130313044930/http://www.macromedia.com/go/getflashplayer"/>')}h=nav.IE?h[1]+'</object>':h[0];this.H=h;
	if(dge('swf_'+this.n))return dr(h,'swf_'+this.n);return '<div'+cls+' id="swf_'+this.n+'">'+h+'</div>'}
};
}

/*
     FILE ARCHIVED ON 04:49:30 Mar 13, 2013 AND RETRIEVED FROM THE
     INTERNET ARCHIVE ON 08:02:04 Aug 10, 2026.
     JAVASCRIPT APPENDED BY WAYBACK MACHINE, COPYRIGHT INTERNET ARCHIVE.

     ALL OTHER CONTENT MAY ALSO BE PROTECTED BY COPYRIGHT (17 U.S.C.
     SECTION 108(a)(3)).
*/
/*
playback timings (ms):
  capture_cache.get: 0.577
  captures_list: 0.911
  exclusion.robots: 0.108
  exclusion.robots.policy: 0.094
  esindex: 0.019
  cdx.remote: 6.608
  LoadShardBlock: 71.157 (3)
  PetaboxLoader3.datanode: 73.248 (4)
  load_resource: 61.086
  PetaboxLoader3.resolve: 43.693
*/