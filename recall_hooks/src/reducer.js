const reducer=(state,action)=>{

    switch(action.type){
        case "INCREMENT":
            return {count:state.count+1}
        case "DECREMNET":
            return {count:state.count-1}
        default:
            return state
            
    }


}

export default reducer