window.SS={
  current:function(anchor){
    var p=anchor.split("-"),a=new Date(+p[0],+p[1]-1,+p[2]),n=new Date(),m=new Date(n.getFullYear(),n.getMonth(),n.getDate());
    m.setDate(m.getDate()-((m.getDay()+6)%7));
    return (((Math.round((m-a)/604800000))%4)+4)%4;
  },
  pick:function(data){
    var p=parseInt(new URLSearchParams(location.search).get("w"),10);
    if(p>=1&&p<=data.weeks.length)return p-1;
    return SS.current(data.anchor);
  },
  nav:function(w){
    Array.prototype.forEach.call(document.querySelectorAll(".pg a"),function(a){
      var u=new URL(a.href);u.searchParams.set("w",w+1);a.href=u.href;
    });
  },
  tabs:function(el,count,cur,now){
    var h="";for(var i=0;i<count;i++){h+='<button data-w="'+i+'" class="'+(i===cur?"on":"")+'">Week '+(i+1)+(i===now?" (now)":"")+'</button>';}
    el.innerHTML=h;
  }
};
