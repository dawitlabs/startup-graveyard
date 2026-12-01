export const records=[
{name:"Quibi",sector:"Media",year:2020,initial:"Q",description:"A mobile-first short-form streaming service.",question:"What happens when a new format struggles to find an audience?",source:"https://en.wikipedia.org/wiki/Quibi"},
{name:"Juicero",sector:"Hardware",year:2017,initial:"J",description:"A connected juice press and subscription service.",question:"How much value does connected hardware actually add?",source:"https://en.wikipedia.org/wiki/Juicero"},
{name:"Webvan",sector:"Commerce",year:2001,initial:"W",description:"An early online grocery delivery business.",question:"When does expansion outpace operational readiness?",source:"https://en.wikipedia.org/wiki/Webvan"},
{name:"Pets.com",sector:"Commerce",year:2000,initial:"P",description:"An early online pet supplies retailer.",question:"Can customer acquisition economics support growth?",source:"https://en.wikipedia.org/wiki/Pets.com"}];

export const slug = (name:string) => name.toLowerCase().replace(/[^a-z0-9]+/g,'-');
