import logo from './logo.svg';
import './App.css';
import { useEffect, useState,useContext,useReducer } from 'react';
import { themeContext } from './index.js';
import reducer from "./reducer.js"

function App() {
  const [user,setUser]=useState([])
  const [filteredUsers,setFilteredUsers]=useState([])
  const context=useContext(themeContext)
  const [state,dispatch]=useReducer(reducer,{count:0})


  useEffect(()=>{
    fetchData()
  },[])

  const fetchData=async()=>{
    try{

      const response=await fetch("https://dummyjson.com/users?limit=100")
      const result=await response.json()
      setUser(result.users)
      setFilteredUsers(result.users)
    }
    catch(err){
       console.log(err)
    }
  }

  const debounceSearch=(fn,delay)=>{
        let timer;
        return (...args)=>{
          clearTimeout(timer)
          timer=setTimeout(()=>{
              fn(...args)
          },delay)
        }
  }

  const search=(value)=>{
     const filteredUsers=user.filter((data)=>data.firstName.toLowerCase().includes(value.toLowerCase()) || data.lastName.toLowerCase().includes(value.toLowerCase()))
     setFilteredUsers(filteredUsers)
  }

  const debounce=debounceSearch(search,500)


  return (
    <div>
     <input onChange={(e)=>debounce(e.target.value)}/>
     {filteredUsers.map((data)=>{
      return(
        <>
         <div>{data.firstName} - {data.lastName}</div>
         <div>theme: {context.theme}</div>
        </>
      )
     })}
     <button onClick={()=>dispatch({type:"INCREMENT"})}>Increment</button>
     <div>{state.count}</div>
     <button onClick={()=>dispatch({type:"DECREMNET"})}>Decrement</button>
    </div>
  );
}

export default App;
